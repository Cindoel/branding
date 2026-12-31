"""GPX (Zepp/Amazfit/Garmin) -> ride.json + ringkasan statistik.
Pakai:  python3 gpx_parse.py ride.gpx ride.json
JANGAN commit file GPX / ride.json ke repo (lokasi rumah & data kesehatan)."""
import sys, re, json
from datetime import datetime
import numpy as np


def hav(a1, o1, a2, o2):
    p1, p2 = np.radians(a1), np.radians(a2)
    dp, dl = p2 - p1, np.radians(o2 - o1)
    return 2 * 6371000 * np.arcsin(np.sqrt(np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2))


def main(src, out, n_out=3000):
    s = open(src, encoding="utf-8").read()
    pts = re.findall(r'<trkpt lat="([-\d.]+)" lon="([-\d.]+)">(.*?)</trkpt>', s, re.S)
    lat = np.array([float(p[0]) for p in pts]); lon = np.array([float(p[1]) for p in pts])
    get = lambda tag, body: (re.search(rf"<(?:\w+:)?{tag}>([^<]+)</", body) or [None, None])[1]
    t = np.array([datetime.fromisoformat(get("time", p[2]).replace("Z", "+00:00")).timestamp() for p in pts])
    ele = np.array([float(get("ele", p[2]) or 0) for p in pts])
    hr = np.array([int(get("hr", p[2]) or 0) for p in pts])
    d = np.r_[0, hav(lat[:-1], lon[:-1], lat[1:], lon[1:])]
    cum = np.cumsum(d)
    dt = np.r_[0, np.diff(t)]
    sp = np.divide(d, dt, out=np.zeros_like(d), where=dt > 0)
    moving = dt[(sp > 1.0) & (dt < 30)].sum()
    k = 15
    es = np.convolve(np.pad(ele, k // 2, mode="edge"), np.ones(k) / k, "valid")
    gain = np.clip(np.diff(es), 0, None).sum()
    idx = np.linspace(0, len(lat) - 1, min(n_out, len(lat))).astype(int)
    json.dump(dict(lat=lat[idx].tolist(), lon=lon[idx].tolist(), ele=es[idx].tolist(), cum=cum[idx].tolist(),
                   info=dict(dist_km=cum[-1] / 1000)), open(out, "w"))
    hh = lambda sec: f"{int(sec // 3600)}:{int(sec % 3600 // 60):02d}"
    print(f"titik       {len(pts)}")
    print(f"jarak       {cum[-1] / 1000:.2f} km")
    print(f"waktu total {hh(t[-1] - t[0])} jam   waktu gerak {hh(moving)} jam   rata2 gerak {cum[-1] / max(moving, 1) * 3.6:.1f} km/j")
    print(f"tanjakan    {gain:.0f} m   ketinggian {es.min():.0f}-{es.max():.0f} mdpl")
    if hr.max() > 0:
        print(f"HR avg {hr[hr > 0].mean():.0f}  HR max {hr.max()}")
    print(f"start-finish {hav(lat[0], lon[0], lat[-1], lon[-1]):.0f} m  (kalau dekat = rumah -> privacy zone 600 m)")
    # cek glitch barometer: lonjakan ketinggian > 150 m dalam 3 km
    j = np.abs(np.diff(es[idx])) ; big = np.where(j > 25)[0]
    if len(big):
        print("PERINGATAN: ketinggian loncat-loncat di sekitar km", sorted({round(cum[idx][i] / 1000) for i in big})[:10],
              "-> cek dulu, kalau gak masuk akal jangan tampilkan profil/tanjakan")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
