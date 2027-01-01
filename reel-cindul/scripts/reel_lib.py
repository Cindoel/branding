"""Reel style Cindul — design system + komponen overlay (PIL).

Semua video 1080x1920, 30 fps. Frame dikomposit pakai PIL lalu di-pipe ke ffmpeg (lihat render_reel.py).
"""
import os, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

# ---------- kanvas & safe area ----------
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 300, 1530          # di atas 300 & di bawah 1530 ketutup UI IG/TikTok
COL_L, COL_R = 84, 948                      # kolom teks (kanan disisain buat tombol like/comment)
COL_W = COL_R - COL_L
CX = (COL_L + COL_R) // 2                   # 516, bukan 540 — tengah kolom aman

# ---------- palet Style C sporty ----------
INK = (14, 14, 14)          # #0E0E0E
CREAM = (243, 237, 225)     # #F3EDE1
VOLT = (214, 255, 58)       # #D6FF3A
RED = (232, 52, 78)         # #E8344E
GREY = (150, 146, 138)

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
FONTS = {
    "anton": "Anton-Regular.ttf",          # judul / kata besar / tape
    "inter_sb": "Inter-SemiBold.otf",       # caption, label kecil
    "inter_b": "Inter-Bold.otf",
    "inter_m": "Inter-Medium.otf",
    "brush": "CaveatBrush-Regular.ttf",     # quote handwriting (end card cerita)
    "caveat": "Caveat.ttf",
    "vibes": "GreatVibes-Regular.ttf",      # script (pakai hemat, user gak suka script yg "AI banget")
    "ruqaa": "ArefRuqaa-Bold.ttf",          # konten islami (latin + arab)
    "ruqaa_r": "ArefRuqaa-Regular.ttf",
}


@lru_cache(maxsize=256)
def font(name, size):
    path = name if os.path.exists(name) else os.path.join(FONT_DIR, FONTS[name])
    return ImageFont.truetype(path, int(size), layout_engine=ImageFont.Layout.RAQM)


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def pop(dt):
    """skala 'pop' buat teks masuk: 0.86 -> 1.04 -> 1.0"""
    if dt < 0:
        return 0.86
    if dt < 0.12:
        return 0.86 + 0.18 * ease_out(dt / 0.12)
    if dt < 0.22:
        return 1.04 - 0.04 * ease_out((dt - 0.12) / 0.1)
    return 1.0


def rise(dt, dist=36, dur=0.28):
    """offset slide-up buat teks masuk"""
    return dist * (1 - ease_out(dt / dur))


def fade(t, t0, t1, fin=0.15, fout=0.15):
    if t < t0 or t > t1:
        return 0.0
    return clamp((t - t0) / fin) * clamp((t1 - t) / fout)


# ---------- primitif ----------
def text_img(text, fname, size, fill, tracking=0, stroke=0, stroke_fill=None):
    f = font(fname, size)
    if tracking:
        widths = [f.getlength(c) for c in text]
        tw = int(sum(widths) + tracking * (len(text) - 1)) + 8
    else:
        tw = int(f.getlength(text)) + 8
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 2 * stroke, asc + desc + 8 + 2 * stroke), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fill = tuple(fill) + ((255,) if len(fill) == 3 else ())
    if tracking:
        x = 4 + stroke
        for c, w in zip(text, widths):
            d.text((x, 4 + stroke), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
            x += w + tracking
    else:
        d.text((4 + stroke, 4 + stroke), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    bb = im.getbbox()
    return im.crop((0, max(0, bb[1] - 2), im.width, bb[3] + 2)) if bb else im


def shadow(img, blur=12, offset=(0, 8), alpha=90, color=(0, 0, 0)):
    pad = blur * 3
    out = Image.new("RGBA", (img.width + 2 * pad + abs(offset[0]), img.height + 2 * pad + abs(offset[1])), (0, 0, 0, 0))
    a = img.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", img.size, color + (0,))
    sh.putalpha(a)
    out.alpha_composite(sh, (pad + max(offset[0], 0), pad + max(offset[1], 0)))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(img, (pad, pad))
    return out


def alpha_mul(img, a):
    if a >= 1:
        return img
    im = img.copy()
    im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    return im


def paste(base, img, x, y, anchor="lt", scale=1.0, alpha=1.0):
    """tempel img ke base. anchor: l/m/r + t/m/b (mis. 'mt' = tengah-atas)"""
    if img is None or alpha <= 0:
        return
    if scale != 1:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    img = alpha_mul(img, alpha)
    ax, ay = anchor[0], anchor[1]
    x = x - (img.width // 2 if ax == "m" else img.width if ax == "r" else 0)
    y = y - (img.height // 2 if ay == "m" else img.height if ay == "b" else 0)
    base.alpha_composite(img, (int(x), int(y))) if x >= 0 and y >= 0 and x + img.width <= base.width and y + img.height <= base.height \
        else _paste_clip(base, img, int(x), int(y))


def _paste_clip(base, img, x, y):
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    lay.paste(img, (x, y), img)
    base.alpha_composite(lay)


def grain(size, strength=7, seed=4):
    rng = np.random.default_rng(seed)
    return rng.normal(0, strength, (size[1], size[0], 1)).astype(np.float32)


def apply_grain(img, g):
    a = np.asarray(img.convert("RGB")).astype(np.float32) + g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def top_scrim(alpha=0.42, height=820):
    """gradasi gelap dari atas biar teks atas kebaca tanpa nutup muka"""
    g = np.linspace(alpha, 0, height) ** 1.4 / (alpha ** 0.4)
    g = np.clip(g, 0, alpha)
    a = (np.repeat(g[:, None], W, 1) * 255).astype(np.uint8)
    im = Image.new("RGBA", (W, height), (0, 0, 0, 255))
    im.putalpha(Image.fromarray(a))
    return im


def bottom_grad(height=900, alpha=210):
    im = Image.new("RGBA", (W, height))
    d = ImageDraw.Draw(im)
    for y in range(height):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(alpha * (y / height) ** 1.4)))
    return im


INK_SLATE = None


def ink_slate():
    """latar INK + grain buat end card / slide data"""
    global INK_SLATE
    if INK_SLATE is None:
        INK_SLATE = apply_grain(Image.new("RGB", (W, H), INK), grain((W, H), 7, 4)).convert("RGBA")
    return INK_SLATE.copy()


# ---------- komponen teks ----------
def anton(text, size=None, fill=CREAM, width=None, max_size=600):
    """Anton; kalau width dikasih, ukuran dicari otomatis biar pas kolom"""
    if width:
        size = max_size
        while font("anton", size).getlength(text) > width and size > 30:
            size -= 4
    return text_img(text, "anton", size, fill)


def micro(text, fill=CREAM, size=26):
    """label kecil caps letter-spaced (mis. 'GRAVEL RIDE · 50 KM')"""
    return text_img(text.upper(), "inter_sb", size, fill, tracking=3)


def tape(text, bg=VOLT, fg=INK, size=72, angle=-2):
    """tape/stiker momen: blok warna + Anton, miring tipis ±2-3°"""
    t = text_img(text, "anton", size, fg)
    im = Image.new("RGBA", (t.width + 52, t.height + 24), bg + (255,))
    im.alpha_composite(t, (26, 12))
    return shadow(im, blur=10, offset=(0, 8), alpha=100).rotate(angle, resample=Image.BICUBIC, expand=True)


def giant(text, fill=VOLT, size=300, width=None):
    """kata besar (KM 23, BANJIR!, PUNCAK!) — Anton volt, tanpa outline, bayangan lembut"""
    return shadow(anton(text, size, fill, width=width, max_size=size), blur=14, offset=(0, 6), alpha=170)


def check(d, x, y, s, color):
    d.line([(x + s * 0.15, y + s * 0.55), (x + s * 0.42, y + s * 0.8), (x + s * 0.88, y + s * 0.22)], fill=color,
           width=max(4, int(s / 7)), joint="curve")


# ---------- caption karaoke ----------
_CAPF = None
_cap_cache = {}


def caption_img(words, active):
    """kotak INK 88% + Inter SemiBold 42 cream; kata yang belum diucap redup"""
    global _CAPF
    _CAPF = _CAPF or font("inter_sb", 42)
    key = (tuple(words), active)
    if key in _cap_cache:
        return _cap_cache[key]
    f = _CAPF
    sp = f.getlength(" ")
    tw = sum(f.getlength(w) for w in words) + sp * (len(words) - 1)
    asc, desc = f.getmetrics()
    lay = Image.new("RGBA", (int(tw) + 8, asc + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x = 4
    for j, w in enumerate(words):
        d.text((x, 4), w, font=f, fill=CREAM + ((255 if j <= active else 110),))
        x += f.getlength(w) + sp
    pl = Image.new("RGBA", (lay.width + 40, lay.height + 16), INK + (225,))
    pl.alpha_composite(lay, (20, 8))
    _cap_cache[key] = pl
    return pl


def caption_at(caps, t):
    """caps = [(start, end, "teks frasa"), ...] -> image atau None. Highlight kata dibagi rata sepanjang frasa."""
    for i, (a, b, txt) in enumerate(caps):
        nxt = caps[i + 1][0] - 0.05 if i + 1 < len(caps) else 1e9
        if a - 0.05 <= t < min(b + 0.3, nxt):
            ws = txt.split()
            act = min(len(ws) - 1, int((t - a) / max(0.01, b - a - 0.2) * len(ws)))
            return caption_img(ws, act)
    return None


# ---------- pita rute ----------
def ribbon(stops, p, focus=None, title="RUTE HARI INI"):
    """tracker rute tipis: garis + titik, titik yang udah dilewati dicentang. p = progres 0..1"""
    w, h = COL_W, 210
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text((0, 0), title, font=font("inter_b", 24), fill=CREAM)
    y, n = 92, len(stops)
    xs = [30 + i * (w - 60) / (n - 1) for i in range(n)]
    d.line([(xs[0], y), (xs[-1], y)], fill=(243, 237, 225, 150), width=6)
    xp = xs[0] + (xs[-1] - xs[0]) * clamp(p)
    d.line([(xs[0], y), (xp, y)], fill=VOLT, width=10)
    for i, (x, name) in enumerate(zip(xs, stops)):
        reached = p >= i / (n - 1) - 1e-3
        r = 20 if focus == i else 15
        if reached:
            d.ellipse([x - r, y - r, x + r, y + r], fill=VOLT, outline=INK, width=4)
            if i > 0:
                check(d, x - 11, y - 11, 22, INK)
        else:
            d.ellipse([x - r, y - r, x + r, y + r], outline=CREAM, width=5)
        f = font("anton", 40 if focus == i else 34)
        tw = f.getlength(name)
        d.text((min(max(x - tw / 2, 0), w - tw), y + 36), name, font=f, fill=VOLT if focus == i else CREAM)
    d.ellipse([xp - 26, y - 26, xp + 26, y + 26], outline=VOLT, width=5)
    return shadow(lay, blur=8, offset=(0, 3), alpha=200)


# ---------- kartu ----------
def follow_card(handle="@GRAVEL_CINDUL", tap_tt=False, tap_ig=False, label="FOLLOW BUAT GOWES BERIKUTNYA",
                platforms=("TIKTOK", "INSTAGRAM")):
    """kartu follow cream: tombol Follow -> Following (animasi tap)"""
    allrows = {"TIKTOK": ("TIKTOK", tap_tt, (254, 44, 85), (230, 230, 230)),
               "INSTAGRAM": ("INSTAGRAM", tap_ig if "TIKTOK" in platforms else tap_tt, (0, 149, 246), (239, 239, 239))}
    rows = [allrows[p_] for p_ in platforms]
    w, h = COL_W, 176 + 62 * len(rows)
    im = Image.new("RGBA", (w, h), CREAM + (255,))
    d = ImageDraw.Draw(im)
    d.text((32, 26), label, font=font("inter_b", 24), fill=GREY)
    d.text((32, 58), handle, font=font("anton", 80), fill=INK)
    for i, (name, tap, c_on, c_off) in enumerate(rows):
        y = 172 + i * 62
        d.text((32, y + 8), name, font=font("inter_b", 30), fill=INK)
        bx0, by0, bx1, by1 = w - 230, y, w - 32, y + 52
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=12, fill=c_off if tap else c_on)
        d.text(((bx0 + bx1) / 2, (by0 + by1) / 2), "Following" if tap else "Follow", font=font("inter_b", 26),
               fill=INK if tap else (255, 255, 255), anchor="mm")
    return shadow(im, blur=16, offset=(0, 12), alpha=110)


def stat_card(label, rows, p=1.0, dark=False):
    """kartu data lurus (jam/makanan): label abu caps + baris Anton. rows=[(nilai, satuan), ...]; p = progres reveal"""
    w = COL_W
    h = 96 + 120 * len(rows)
    bg, fg = (INK, CREAM) if dark else (CREAM, INK)
    im = Image.new("RGBA", (w, h), bg + (255,))
    d = ImageDraw.Draw(im)
    d.text((32, 28), label.upper(), font=font("inter_b", 24), fill=GREY)
    for i, (v, u) in enumerate(rows):
        if p * len(rows) <= i:
            continue
        y = 76 + i * 120
        d.text((32, y), v, font=font("anton", 100), fill=fg)
        d.text((44 + font("anton", 100).getlength(v), y + 62), u, font=font("inter_b", 28), fill=GREY)
    return shadow(im, blur=16, offset=(0, 12), alpha=110)


# ---------- cover / hook (gaya Tebing 125) ----------
def hook_cover(img, label, line1, line2, y=300, scrim=0.7, max1=230, max2=170):
    """frame pertama = cover. Label micro di tengah, baris 1 Anton VOLT besar, baris 2 Anton cream di bawahnya"""
    base = img.convert("RGBA")
    base.alpha_composite(top_scrim(scrim, 900))
    sh = lambda im: shadow(im, blur=14, offset=(0, 6), alpha=170)
    a = sh(anton(line1, width=COL_W, fill=VOLT, max_size=max1))
    b = sh(anton(line2, width=COL_W, max_size=max2))
    paste(base, sh(micro(label, size=28)), CX, y, "mt")
    paste(base, a, CX, y + 45, "mt")
    paste(base, b, CX, y + 45 + a.height - 40, "mt")
    return base


def cover_stack(img, label, lines, y=560):
    """cover alternatif (Racun Sepeda / Kolong): 3 baris Anton rata kiri, baris terakhir VOLT, foto diredupin"""
    base = ImageEnhance.Brightness(img.convert("RGB")).enhance(0.62).convert("RGBA")
    base.alpha_composite(bottom_grad(), (0, H - 900))
    sh = lambda im: shadow(im, blur=14, offset=(0, 6), alpha=160)
    paste(base, text_img(label.upper(), "inter_sb", 28, CREAM, tracking=3), COL_L, y - 30, "lb")
    yy = y - 30
    for i, ln in enumerate(lines):
        last = i == len(lines) - 1
        im = anton(ln, width=COL_W + 40, fill=VOLT if last else CREAM, max_size=230)
        paste(base, sh(im), COL_L - 30, yy, "lt")
        yy += 240
    return base


def flash(img, t, cut_t, dur=0.12, amount=0.85):
    """flash putih di sekitar cut (hook -> video utama)"""
    d = abs(t - cut_t)
    if d > dur:
        return img
    return Image.blend(img.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), amount * (1 - d / dur))


# ---------- end card ----------
def end_card(t_local, label, line1, line2, handle, sub="tiktok · instagram"):
    """end card sporty: INK grain, label micro, 2 baris Anton cream, handle VOLT, sub micro. Masuk bertahap (rise)"""
    base = ink_slate()
    els = [(micro(label), 0.1, 640), (anton(line1, width=COL_W), 0.15, 680), (anton(line2, width=COL_W), 0.3, 830),
           (anton(handle, width=COL_W, fill=VOLT, max_size=140), 0.5, 1040), (micro(sub, CREAM, 30), 0.6, 1190)]
    for im, dt, y in els:
        paste(base, im, COL_L, y + rise(t_local - dt, 30), "lt", 1, clamp((t_local - dt) / 0.15))
    return base


def end_card_quote(t_local, label, lines, handle, follow="FOLLOW"):
    """end card cerita (Men of Fajr): quote handwriting Caveat Brush. lines=[(teks, warna), ...]"""
    base = ink_slate()
    paste(base, micro(label), CX, 520, "mt", 1, clamp(t_local / 0.2))
    d = ImageDraw.Draw(base)
    d.line([(CX - 60, 575), (CX + 60, 575)], fill=VOLT, width=3)
    y = 640
    for i, (txt, col) in enumerate(lines):
        im = text_img(txt, "brush", 150, col)
        dt = 0.2 + 0.25 * i
        paste(base, im, CX, y + rise(t_local - dt, 24), "mt", 1, clamp((t_local - dt) / 0.2))
        y += 170
    dt = 0.3 + 0.25 * len(lines)
    paste(base, micro(follow), CX, y + 60, "mt", 1, clamp((t_local - dt) / 0.2))
    paste(base, anton(handle, 110, VOLT), CX, y + 100, "mt", 1, clamp((t_local - dt - 0.1) / 0.2))
    return base


# ---------- slide GPX (privacy zone) ----------
def hav(a1, o1, a2, o2):
    p1, p2 = np.radians(a1), np.radians(a2)
    dp, dl = p2 - p1, np.radians(o2 - o1)
    return 2 * 6371000 * np.arcsin(np.sqrt(np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2))


class GpxSlide:
    """ride = dict(lat, lon, ele, cum, info={dist_km}) dari gpx_parse.py.
    stats = [(LABEL, nilai, satuan), ...] maks 6. marks = [(idx, NAMA, 'l'|'r'), ...].
    privacy_m: titik dalam radius ini dari start & finish TIDAK digambar (rumah)."""

    def __init__(self, ride, stats, marks=(), privacy_m=600, show_elevation=True):
        self.stats, self.marks, self.show_ele = stats, marks, show_elevation
        lat, lon = np.array(ride["lat"]), np.array(ride["lon"])
        self.ele, self.cum = np.array(ride["ele"]), np.array(ride["cum"])
        self.dist_km = ride["info"]["dist_km"]
        self.vis = (hav(lat[0], lon[0], lat, lon) > privacy_m) & (hav(lat[-1], lon[-1], lat, lon) > privacy_m)
        box = (COL_L + 20, SAFE_TOP + 220, COL_W - 40, 560 if show_elevation else 600)
        lat0 = math.radians(lat.mean())
        xs, ys = lon * math.cos(lat0), -lat
        s = min(box[2] / np.ptp(xs), box[3] / np.ptp(ys))
        self.px = box[0] + (box[2] - np.ptp(xs) * s) / 2 + (xs - xs.min()) * s
        self.py = box[1] + (box[3] - np.ptp(ys) * s) / 2 + (ys - ys.min()) * s

    def frame(self, p, sp, title_suffix=" GRAVELAN"):
        im = ink_slate()
        d = ImageDraw.Draw(im)
        d.text((COL_L, SAFE_TOP + 20), "RUTE LENGKAP · TITIK START DISAMARKAN", font=font("inter_b", 26), fill=GREY)
        d.text((COL_L, SAFE_TOP + 52), f"{self.dist_km:.2f} KM".replace(".", ",") + title_suffix, font=font("anton", 72), fill=CREAM)
        n, step = len(self.px), 4
        k = max(2, int(n * clamp(p)))

        def runs(limit):
            out, cur = [], []
            for i in range(0, limit, step):
                if self.vis[i]:
                    cur.append((self.px[i], self.py[i]))
                elif cur:
                    out.append(cur)
                    cur = []
            if cur:
                out.append(cur)
            return out
        for r in runs(n):
            if len(r) > 1:
                d.line(r, fill=(70, 70, 74), width=7, joint="curve")
        for r in runs(k):
            if len(r) > 1:
                d.line(r, fill=VOLT, width=9, joint="curve")
        for idx, name, side in self.marks:
            if idx <= k:
                x, y = self.px[idx], self.py[idx]
                d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=VOLT, outline=INK, width=4)
                f = font("inter_b", 26)
                tw = f.getlength(name)
                tx = x + 22 if side == "r" else x - 22 - tw
                tx = min(max(tx, COL_L - 20), COL_R + 40 - tw)
                d.rounded_rectangle([tx - 12, y + 30, tx + tw + 12, y + 74], radius=8, fill=CREAM)
                d.text((tx, y + 36), name, font=f, fill=INK)
        if self.vis[k - 1]:
            x, y = self.px[k - 1], self.py[k - 1]
            d.ellipse([x - 22, y - 22, x + 22, y + 22], outline=VOLT, width=6)
        gy = SAFE_TOP + (770 if self.show_ele else 900)
        cw, ch = (COL_W - 30) / 3, 112
        for i, (kname, v, u) in enumerate(self.stats):
            if sp * len(self.stats) <= i:
                continue
            cx, cy = COL_L + (i % 3) * (cw + 15), gy + (i // 3) * (ch + 12)
            d.rectangle([cx, cy, cx + cw, cy + ch], outline=(243, 237, 225, 70), width=3)
            d.text((cx + 18, cy + 14), kname, font=font("inter_b", 20), fill=GREY)
            d.text((cx + 18, cy + 38), v, font=font("anton", 52), fill=VOLT)
            if u:
                d.text((cx + 22 + font("anton", 52).getlength(v), cy + 70), u, font=font("inter_b", 22), fill=CREAM)
        if self.show_ele:
            ex0, ey0, ew, eh = COL_L, gy + 2 * (ch + 12) + 70, COL_W, 150
            d.text((ex0, ey0 - 40), "PROFIL KETINGGIAN", font=font("inter_b", 22), fill=GREY)
            d.text((ex0 + ew, ey0 - 40), f"{round(self.ele.min())}–{round(self.ele.max())} mdpl", font=font("inter_b", 22), fill=GREY, anchor="ra")
            xs = ex0 + self.cum / self.cum[-1] * ew
            ys = ey0 + eh - (self.ele - self.ele.min()) / max(1e-6, np.ptp(self.ele)) * eh
            d.polygon([(ex0, ey0 + eh)] + list(zip(xs[::4], ys[::4])) + [(ex0 + ew, ey0 + eh)], fill=(40, 40, 44))
            k2 = max(2, int(len(xs) * clamp(p)))
            if k2 > 8:
                d.polygon([(ex0, ey0 + eh)] + list(zip(xs[:k2:4], ys[:k2:4])) + [(xs[k2 - 1], ey0 + eh)], fill=VOLT)
            d.text((COL_L, ey0 + eh + 18), "data: GPX", font=font("inter_m", 20), fill=GREY)
        return im


# ---------- efek ----------
class SlowShutter:
    """motion blur / slow shutter: rata-rata berbobot N frame terakhir (DECAY**umur), stop nge-blend kalau ada cut
    (beda rata-rata 54x96 > cut_thr) biar gak ada 'hantu' orang dari shot sebelumnya."""

    def __init__(self, n=8, decay=0.75, cut_thr=38):
        self.n, self.decay, self.thr, self.buf, self.prev = n, decay, cut_thr, [], None

    def __call__(self, img, strength=1.0):
        a = np.asarray(img.convert("RGB")).astype(np.float32)
        small = np.asarray(img.convert("L").resize((54, 96))).astype(np.float32)
        if self.prev is not None and np.abs(small - self.prev).mean() > self.thr:
            self.buf = []
        self.prev = small
        self.buf = (self.buf + [a])[-self.n:]
        if strength <= 0 or len(self.buf) == 1:
            return img
        wts = np.array([self.decay ** (len(self.buf) - 1 - i) for i in range(len(self.buf))], np.float32)
        out = sum(w * f for w, f in zip(wts, self.buf)) / wts.sum()
        out = a * (1 - strength) + out * strength
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def typewriter(text, t_local, cps_gap=0.06, cursor=True):
    """teks diketik per huruf (jam 04.00 dst). Return (teks_terlihat, daftar waktu ketukan buat SFX)"""
    n = int(t_local / cps_gap) + 1 if t_local >= 0 else 0
    shown = text[:max(0, min(len(text), n))]
    if cursor and (len(shown) < len(text) or int(t_local * 2.5) % 2 == 0):
        shown += "|"
    return shown, [i * cps_gap for i in range(len(text))]
