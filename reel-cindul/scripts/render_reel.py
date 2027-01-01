"""Renderer reel gaya Cindul (gravel / lari). Struktur yang dipakai di "Gravel 50 KM · Cimindi Banjir":

  [HOOK ~3 dtk: 1-2 potongan momen terkuat + teks cover Tebing-125]  -> flash putih
  [VIDEO UTAMA dari user, urutan & speed TIDAK diubah, overlay: caption, tape, kata besar, pita rute, kartu]
  [slide GPX opsional (privacy zone)]  [end card + CTA]

Pakai:
  python3 render_reel.py config.json board      -> board.jpg (kirim ke user dulu!)
  python3 render_reel.py config.json render     -> out.mp4 (video saja) + voice.wav + caps_out.json
  python3 audio_mix.py --voice voice.wav --music lagu.mp3 --caps caps_out.json --tail-from <detik> --out mix.wav
  ffmpeg -i out.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart final.mp4

Lihat config_contoh.json buat semua field. Waktu overlay = detik VIDEO UTAMA (bukan detik output).
"""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from reel_lib import (W, H, FPS, CX, COL_W, INK, CREAM, VOLT, RED, font, clamp, ease_out, pop, fade, paste, shadow,
                      alpha_mul, top_scrim, anton, tape, giant, caption_at, ribbon, follow_card, stat_card, hook_cover,
                      flash, end_card, GpxSlide)

COLORS = {"volt": VOLT, "red": RED, "cream": CREAM, "ink": INK}


def probe_dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout)


class Reel:
    def __init__(self, cfg):
        self.c = cfg
        self.base = cfg["base"]                       # base.mp4 1080x1920 30fps (lihat README: re-encode dulu)
        self.main = cfg.get("main_dur") or probe_dur(self.base)
        hk = cfg.get("hook", {})
        self.clips = [tuple(x) for x in hk.get("clips", [])]
        self.hook_texts = hk.get("texts", [])         # satu per klip: [label, baris1, baris2]
        self.HOOK = sum(b - a for a, b in self.clips)
        self.gpx = None
        g = cfg.get("gpx")
        if g:
            self.gpx = GpxSlide(json.load(open(g["ride_json"])), [tuple(s) for s in g["stats"]],
                                [tuple(m) for m in g.get("marks", [])], g.get("privacy_m", 600), g.get("show_elevation", True))
            self.GPXS = g.get("dur", 4.5)
        else:
            self.GPXS = 0
        self.END = cfg.get("end", {}).get("dur", 3.0)
        self.TOTAL = self.HOOK + self.main + self.GPXS + self.END
        self.caps = [tuple(x) for x in cfg.get("captions", [])]
        self.tapes = [(a, b, tape(t, COLORS[bg], COLORS[fg], sz, ang)) for a, b, t, bg, fg, sz, ang in cfg.get("tapes", [])]
        self.giants = [(a, b, giant(t, width=COL_W)) for a, b, t in cfg.get("giants", [])]
        r = cfg.get("route", {})
        self.stops, self.ribbons = r.get("stops", []), r.get("windows", [])
        self.follow = cfg.get("follow")              # {"start","end","handle","label"}
        self.cards = cfg.get("stat_cards", [])       # {"start","end","label","rows":[[v,u],..],"dark":false}
        self.scrim = top_scrim(0.5, 700)
        self.hook_scrim = top_scrim(0.7, 900)

    # --- waktu output -> detik di base.mp4
    def src_time(self, t):
        if t < self.HOOK:
            acc = 0
            for a, b in self.clips:
                if t < acc + (b - a):
                    return a + t - acc
                acc += b - a
        return t - self.HOOK

    def hook_frame(self, img, t):
        acc = 0
        for i, (a, b) in enumerate(self.clips):
            if t < acc + (b - a) or i == len(self.clips) - 1:
                break
            acc += b - a
        lbl, l1, l2 = self.hook_texts[i]
        k = t - acc
        hk = self.c.get("hook", {})
        base = hook_cover(img, lbl, l1, l2, hk.get("y", 300), 0.7, hk.get("max1", 230), hk.get("max2", 170))
        if i > 0 and k < 0.25:                    # klip ke-2: teks "slam" masuk
            plain = img.convert("RGBA"); plain.alpha_composite(self.hook_scrim)
            base = Image.blend(plain, base, clamp(k / 0.1))
        return base

    def main_frame(self, img, m):
        base = img.convert("RGBA")
        rb = next((r for r in self.ribbons if r[0] <= m <= r[1]), None)
        gi = next((g for g in self.giants if g[0] <= m <= g[1]), None)
        if rb or gi:
            base.alpha_composite(alpha_mul(self.scrim, max(fade(m, rb[0], rb[1], .25, .25) if rb else 0,
                                                            fade(m, gi[0], gi[1], .2, .2) if gi else 0)))
        if rb:
            a, b, f, p0, p1 = rb
            p = p0 + (p1 - p0) * ease_out(clamp((m - a - 0.2) / 1.2))
            paste(base, ribbon(self.stops, p, f), CX, 330, "mt", 1, fade(m, a, b))
        if gi:
            paste(base, gi[2], CX, 320, "mt", pop(m - gi[0]), fade(m, gi[0], gi[1], 0.06))
        fo = self.follow
        if fo and fo["start"] <= m <= fo["end"]:
            tap = fo["start"] + 1.5
            paste(base, follow_card(fo.get("handle", "@GRAVEL_CINDUL"), m >= tap, m >= tap + 0.5,
                                    fo.get("label", "FOLLOW BUAT GOWES BERIKUTNYA"), tuple(fo.get("platforms", ["TIKTOK", "INSTAGRAM"]))),
                  CX, 380, "mt", pop(m - tap) if tap <= m < tap + 0.22 else 1, fade(m, fo["start"], fo["end"]))
        for sc in self.cards:
            if sc["start"] <= m <= sc["end"]:
                card = stat_card(sc["label"], [tuple(r) for r in sc["rows"]], clamp((m - sc["start"] - 0.1) / 1.0), sc.get("dark", False))
                paste(base, card, CX, 360, "mt", 1, fade(m, sc["start"], sc["end"]))
        tp = next((tp for tp in self.tapes if tp[0] <= m <= tp[1]), None)
        if tp:
            paste(base, tp[2], CX, self.c.get("tape_y", 1390), "mm", pop(m - tp[0]), fade(m, tp[0], tp[1], 0.08))
        c = caption_at(self.caps, m)
        if c is not None:
            cy = self.c.get("caption_y_tape", 1250) if tp else self.c.get("caption_y", 1190)
            cy = next((w_[2] for w_ in self.c.get("caption_y_windows", []) if w_[0] <= m <= w_[1]), cy)
            paste(base, c, CX, cy, "mm")
        return base

    def frame(self, img, t):
        e = self.c.get("end", {})
        if t >= self.HOOK + self.main + self.GPXS:
            return end_card(t - self.HOOK - self.main - self.GPXS, e.get("label", "gravel ride"), e.get("line1", "SAMPAI KILOMETER"),
                            e.get("line2", "BERIKUTNYA."), e.get("handle", "@GRAVEL_CINDUL"), e.get("sub", "tiktok · instagram")).convert("RGB")
        if t >= self.HOOK + self.main:
            k = t - self.HOOK - self.main
            g = self.gpx.frame(ease_out(k / 3.0), clamp((k - 2.0) / 1.6))
            if k < 0.2:
                g = Image.blend(img.convert("RGBA"), g, k / 0.2)
            return g.convert("RGB")
        out = self.hook_frame(img, t) if t < self.HOOK else self.main_frame(img, t - self.HOOK)
        return flash(out, t, self.HOOK).convert("RGB") if self.HOOK else out.convert("RGB")

    # --- output
    def render(self, out):
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)

        def stream(ss, dur):
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", self.base, "-t", f"{dur:.3f}", "-f", "rawvideo",
                                  "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            while True:
                b = p.stdout.read(W * H * 3)
                if len(b) < W * H * 3:
                    break
                yield Image.frombytes("RGB", (W, H), b)
        segs = [(a, b - a) for a, b in self.clips] + [(0, self.main)]
        gens = [stream(a, d) for a, d in segs]
        bounds, acc = [], 0
        for _, d in segs:
            acc += int(round(d * FPS)); bounds.append(acc)
        gi, last = 0, None
        for i in range(int(round(self.TOTAL * FPS))):
            while gi < len(bounds) and i >= bounds[gi]:
                gi += 1
            if gi < len(bounds):
                last = next(gens[gi], last)
            enc.stdin.write(self.frame(last, i / FPS).tobytes())
            if i % 300 == 0:
                print(f"{i}/{int(self.TOTAL * FPS)}", flush=True)
        enc.stdin.close(); enc.wait()
        self.voice("voice.wav")
        json.dump([[a + self.HOOK, b + self.HOOK, t] for a, b, t in self.caps] + [[0, self.HOOK, "hook"]] if self.HOOK else
                  [[a, b, t] for a, b, t in self.caps], open("caps_out.json", "w"))
        print("TOTAL", round(self.TOTAL, 2), "| musik naik mulai --tail-from", round(self.HOOK + self.main, 2))

    def voice(self, out):
        """audio asli: potongan hook + video utama (fade 15 ms di sambungan), lalu hening buat GPX + end card"""
        parts, flt = [], []
        for i, (a, b) in enumerate(self.clips):
            flt.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b - a - 0.015}:d=0.015[h{i}]")
            parts.append(f"[h{i}]")
        flt.append(f"[0:a]atrim=0:{self.main},asetpts=PTS-STARTPTS,afade=t=out:st={self.main - 0.3}:d=0.3[m]")
        parts.append("[m]")
        flt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1,apad=whole_dur={self.TOTAL}[o]")
        src = self.c.get("audio_src", self.c.get("raw", self.base))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(flt), "-map", "[o]",
                        "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", out], check=True)

    def board(self, times, out, cols=6):
        tiles = []
        for t in times:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{self.src_time(min(t, self.HOOK + self.main - 0.05)):.3f}", "-i",
                            self.base, "-frames:v", "1", "-pix_fmt", "rgb24", "_b.png"], check=True)
            fr = self.frame(Image.open("_b.png").convert("RGB"), t)
            ImageDraw.Draw(fr).text((24, H - 70), f"{t:.2f}s", font=font("inter_b", 44), fill=(255, 0, 0))
            tiles.append(fr.resize((300, 533), Image.LANCZOS))
        rows = math.ceil(len(tiles) / cols)
        g = Image.new("RGB", (cols * 312 - 12, rows * 545 - 12), (24, 24, 24))
        for i, tl in enumerate(tiles):
            g.paste(tl, ((i % cols) * 312, (i // cols) * 545))
        g.save(out, quality=90)
        os.remove("_b.png")


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    r = Reel(cfg)
    if sys.argv[2] == "board":
        ts = cfg.get("board_times") or [0.0] + [r.HOOK + x for x in (0.5, r.main * 0.25, r.main * 0.5, r.main * 0.75)] + \
            ([r.HOOK + r.main + r.GPXS - 0.2] if r.GPXS else []) + [r.TOTAL - 0.3]
        r.board(ts, cfg.get("board_out", "board.jpg"), cfg.get("board_cols", 6))
        print("board ->", cfg.get("board_out", "board.jpg"), "| TOTAL", round(r.TOTAL, 2))
    else:
        r.render(cfg.get("out", "out.mp4"))
