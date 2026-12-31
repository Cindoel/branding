"""SFX ketikan mesin tik (sintetis, bukan sample): tiap ketukan 30 ms = klik noise + tick 1.7-2.3 kHz + thud 140 Hz.
Pakai: python3 sfx_typewriter.py out.wav total_detik t1 t2 t3 ...   (waktu ketukan dalam detik output)"""
import sys, subprocess
import numpy as np
SR = 48000


def key(rng):
    n = int(0.03 * SR); t = np.arange(n) / SR
    env = np.exp(-t * 180)
    s = rng.normal(0, 1, n) * np.exp(-t * 600) * 0.6
    s += np.sin(2 * np.pi * rng.uniform(1700, 2300) * t) * env * 0.5
    s += np.sin(2 * np.pi * 140 * t) * np.exp(-t * 90) * 0.7
    return s * rng.uniform(0.75, 1.0)


def main(out, total, times):
    rng = np.random.default_rng(7)
    y = np.zeros(int(total * SR) + SR, np.float32)
    for tt in times:
        k = key(rng); i = int(tt * SR); y[i:i + len(k)] += k[:len(y) - i]
    y = np.clip(y * 0.5, -1, 1)
    st = np.repeat(y[:, None], 2, 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", out],
                   input=st.tobytes(), check=True)


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3:]])
