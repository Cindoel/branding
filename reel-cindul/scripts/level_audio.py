"""Ratain level antar segmen ("jangan jomplang"): segmen ambient pelan diangkat (maks +20 dB), lalu gain halus.
Pakai: python3 level_audio.py in.wav out.wav [--target-db -18] [--win 0.4]
Output float32 -> lanjut gain + alimiter (lihat audio_mix.py). Jangan normalize peak global (bikin kekecilan)."""
import argparse, subprocess
import numpy as np
SR = 48000


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--target-db", type=float, default=-18); ap.add_argument("--win", type=float, default=0.4)
    ap.add_argument("--max-boost", type=float, default=20)
    a = ap.parse_args()
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.inp, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                                     capture_output=True).stdout, np.float32).reshape(-1, 2)
    p = (x ** 2).mean(1)
    k = int(a.win * SR)
    c = np.cumsum(np.r_[np.zeros(k), p]); rms = np.sqrt((c[k:] - c[:-k]) / k + 1e-12)
    rms = np.r_[rms[k // 2:], np.full(k // 2, rms[-1])]          # geser biar jendela di tengah
    db = 20 * np.log10(rms + 1e-9)
    gain_db = np.clip(a.target_db - db, -12, a.max_boost)
    gain_db[db < -60] = 0                                  # diam total jangan diangkat (noise)
    k2 = int(1.0 * SR); c2 = np.cumsum(np.r_[np.zeros(k2), gain_db]); gs = (c2[k2:] - c2[:-k2]) / k2
    gs = np.r_[gs[k2 // 2:], np.full(k2 // 2, gs[-1])]
    y = (x * (10 ** (gs / 20))[:, None]).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", a.out],
                   input=y.tobytes(), check=True)


if __name__ == "__main__":
    main()
