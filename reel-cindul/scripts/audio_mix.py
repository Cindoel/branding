"""Mix audio final gaya Cindul.
- Audio asli TANPA filter (cuma gain + limiter). Target kenceng ~ -10 LUFS, peak <= -0.8 dBFS.
- Backsound = lagu dari user (bukan bikinan AI), ducking otomatis tiap ada omongan (interval dari caption).
- Opsional SFX (mis. typewriter.wav) ditimpa.

Pakai:
  python3 audio_mix.py --voice voice.wav --music lagu.mp3 --caps caps.json --out mix.wav \
      [--voice-db 3] [--duck 0.13] [--gap 0.30] [--tail-from 100.0 --tail 0.55] [--sfx sfx.wav --sfx-gain 0.55]
caps.json = [[start, end, "teks"], ...] dalam detik OUTPUT. Total durasi = durasi voice.
"""
import argparse, json, os, subprocess
import numpy as np
SR = 48000


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def smooth(g, sec=0.25):
    k = max(1, int(sec * SR))
    c = np.cumsum(np.r_[np.zeros(k), g])
    return ((c[k:] - c[:-k]) / k).astype(np.float32)   # cumsum: jauh lebih cepat dari np.convolve


def lufs(f32):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f32, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float([l for l in r.splitlines() if "I:" in l][-1].split()[1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True); ap.add_argument("--music"); ap.add_argument("--caps")
    ap.add_argument("--out", required=True); ap.add_argument("--voice-db", type=float, default=3.0)
    ap.add_argument("--duck", type=float, default=0.13); ap.add_argument("--gap", type=float, default=0.30)
    ap.add_argument("--tail-from", type=float); ap.add_argument("--tail", type=float, default=0.55)
    ap.add_argument("--sfx"); ap.add_argument("--sfx-gain", type=float, default=0.55)
    ap.add_argument("--fade-out", type=float, default=2.0)
    ap.add_argument("--target-lufs", type=float, default=-10.0, help="kenceng: user suka -10 s/d -11")
    a = ap.parse_args()
    v = load(a.voice) * 10 ** (a.voice_db / 20)
    N = len(v)
    mix = v.copy()
    if a.music:
        sp = np.zeros(N, bool)
        for s, e, *_ in (json.load(open(a.caps)) if a.caps else []):
            sp[max(0, int((s - 0.15) * SR)):int((e + 0.25) * SR)] = True
        g = np.where(sp, a.duck, a.gap).astype(np.float32)
        if a.tail_from is not None:
            g[int(a.tail_from * SR):] = a.tail
        g = smooth(g)
        m = load(a.music)[:N]
        m = np.pad(m, ((0, N - len(m)), (0, 0)))
        fo = int(a.fade_out * SR)
        m[-fo:] *= np.linspace(1, 0, fo)[:, None]
        mix += m * g[:, None]
    if a.sfx:
        s = load(a.sfx)[:N]
        mix[:len(s)] += s * a.sfx_gain
    mix.astype(np.float32).tofile(a.out + ".f32")
    gain = a.target_lufs - lufs(a.out + ".f32")
    (mix * 10 ** (gain / 20)).astype(np.float32).tofile(a.out + ".f32")
    print(f"gain otomatis {gain:+.1f} dB -> target {a.target_lufs} LUFS")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", a.out + ".f32",
                    "-af", "alimiter=limit=0.89:attack=5:release=80:level=false", "-c:a", "pcm_s16le", a.out], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    print([l.strip() for l in r.splitlines() if "I:" in l or "Peak:" in l][-2:])
    os.remove(a.out + ".f32")


if __name__ == "__main__":
    main()
