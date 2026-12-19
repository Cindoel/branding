"""Image toolkit for the Cindul carousel style.

Import this from a per-carousel build script:
    import sys; sys.path.insert(0, '<skill>/scripts'); from carousel_lib import *

All outputs are 1080x1350 (4:5) unless stated.
Requires: pillow, numpy, rembg, onnxruntime (pip install rembg onnxruntime).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

W, H = 1080, 1350
PAPER = (246, 246, 240)
_rng = np.random.default_rng(7)


# ---------- basic photo treatment ----------
def fit(src, cy=0.5, w=W, h=H, cx=0.5):
    """Crop/scale a photo to w x h. cy/cx = focus point (0 top/left, 1 bottom/right)."""
    im = Image.open(src).convert('RGB')
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(cx, cy))


def motion(im, n=30, step=3):
    """Horizontal motion blur, like the running-club references."""
    a = np.asarray(im, np.float32)
    acc = np.zeros_like(a)
    for i in range(-n // 2, n // 2):
        acc += np.roll(a, i * step, axis=1)
    return Image.fromarray((acc / n).astype(np.uint8))


def grain(im, s=12, sat=0.45, dark=0.6):
    """Desaturate, darken and add film grain. For backgrounds under text."""
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(dark)
    a = np.asarray(im, np.float32) + _rng.normal(0, s, (im.height, im.width, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def charcoal(path, color=(26, 28, 25)):
    grain(Image.new('RGB', (W, H), color), 9, 1, 1).save(path, quality=90)


def crumple(path, w=W, h=H, seed=3):
    """Soft crumpled-paper texture, use at 12-20% multiply on lime slides."""
    r = np.random.default_rng(seed)
    a = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    for _ in range(14):
        x0, y0, ang = r.uniform(0, w), r.uniform(0, h), r.uniform(0, np.pi)
        d = (xx - x0) * np.cos(ang) + (yy - y0) * np.sin(ang)
        a += np.tanh(d / r.uniform(60, 220)) * r.uniform(.3, 1)
    a = (a - a.min()) / np.ptp(a)
    g = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)), np.float32) / 255
    gy, gx = np.gradient(g)
    g = np.clip(1 - np.abs(gx * 40) - np.abs(gy * 40), 0, 1)
    rgb = np.stack([g * 209 + 46] * 3, -1)
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(path)


# ---------- background removal ----------
def remove_bg(src, out):
    """Cut the subject out (rembg). Always check the result visually:
    dark wheels / thin poles / hands can get lost."""
    from rembg import remove
    o = remove(Image.open(src).convert('RGB'))
    o.save(out)
    return o.getbbox()


# ---------- paper effects ----------
def paper_texture(size, base=PAPER):
    w, h = size
    arr = np.clip(np.array(base, np.float32) + _rng.normal(0, 7, (h, w, 1)), 0, 255).astype(np.uint8)
    return Image.fromarray(arr)


def rough_alpha(alpha, grow, rough=10, seed=0):
    """Dilate a mask and make its edge look cut with scissors."""
    a = alpha.filter(ImageFilter.MaxFilter(grow * 2 + 1)) if grow else alpha
    a = a.filter(ImageFilter.GaussianBlur(rough))
    n = np.random.default_rng(seed).normal(0, 1, (a.size[1] // 24 + 2, a.size[0] // 24 + 2))
    n = Image.fromarray(((n - n.min()) / np.ptp(n) * 255).astype(np.uint8)).resize(a.size, Image.BICUBIC)
    v = np.asarray(a, np.float32) + (np.asarray(n, np.float32) - 128) * .9
    m = (v > 118).astype(np.uint8) * 255
    return Image.fromarray(m).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))


def paper_cut(cut_png, out, width, border=22, seed=3, mode='color'):
    """Cut-out subject + white torn-paper border. mode: 'color' | 'bw'."""
    im = Image.open(cut_png).convert('RGBA')
    im = im.crop(im.getbbox())
    s = width / im.width
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    pad = border * 3
    c = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    c.paste(im, (pad, pad), im)
    al = c.split()[3].point(lambda v: 255 if v > 110 else 0)
    res = Image.new('RGBA', c.size, (0, 0, 0, 0))
    res.paste(paper_texture(c.size), (0, 0), rough_alpha(al, border, seed=seed))
    rgb = c.convert('RGB')
    if mode == 'bw':
        g = ImageEnhance.Contrast(ImageOps.grayscale(rgb)).enhance(1.4)
        rgb = Image.merge('RGB', [g] * 3)
    else:
        rgb = ImageEnhance.Contrast(ImageEnhance.Color(rgb).enhance(.9)).enhance(1.1)
    res.paste(rgb, (0, 0), al.filter(ImageFilter.MinFilter(3)))
    res.crop(res.getbbox()).save(out)


def torn_photo(src, out, w, h, cy=0.5, border=16, seed=1, bw=False):
    """Rectangular photo glued on rough white paper (collage card)."""
    ph = fit(src, cy, w, h)
    if bw:
        g = ImageEnhance.Contrast(ImageOps.grayscale(ph)).enhance(1.3)
        ph = Image.merge('RGB', [g] * 3)
    pad = border * 3
    c = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    c.paste(ph, (pad, pad))
    al = Image.new('L', c.size, 0)
    al.paste(255, (pad, pad, pad + w, pad + h))
    res = Image.new('RGBA', c.size, (0, 0, 0, 0))
    res.paste(paper_texture(c.size), (0, 0), rough_alpha(al, border, rough=4, seed=seed))
    res.paste(ph, (pad, pad))
    res.crop(res.getbbox()).save(out)


def torn_strip(w, h, out, color=PAPER, seed=3, jag=7):
    """Torn paper strip / tape (for labels, sub-titles)."""
    r = np.random.default_rng(seed)
    pts = [(x, r.uniform(0, jag)) for x in range(0, w + 1, 9)]
    pts += [(x, h - r.uniform(0, jag)) for x in range(w, -1, -9)]
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    img.paste(paper_texture((w, h), color), (0, 0), m)
    img.save(out)


# ---------- halftone ----------
def halftone(gray, cell=7, ang=45):
    """L image -> black dot halftone on white."""
    big = gray.rotate(ang, expand=True, fillcolor=255)
    bw_, bh_ = big.size
    out = Image.new('L', (bw_, bh_), 255)
    d = ImageDraw.Draw(out)
    px = np.asarray(big.resize((bw_ // cell + 1, bh_ // cell + 1), Image.BILINEAR), np.float32) / 255
    for j in range(px.shape[0]):
        for i in range(px.shape[1]):
            r = (1 - px[j, i]) ** .9 * cell * .72
            if r > .4:
                cx, cy = i * cell + cell / 2, j * cell + cell / 2
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    out = out.rotate(-ang, fillcolor=255)
    ow, oh = gray.size
    l, t = (bw_ - ow) // 2, (bh_ - oh) // 2
    return out.crop((l, t, l + ow, t + oh))


def halftone_cut(cut_png, out, width, cell=9, border=20, seed=8):
    """Black-dot halftone subject on paper border (newspaper poster look)."""
    im = Image.open(cut_png).convert('RGBA')
    im = im.crop(im.getbbox())
    s = width / im.width
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    pad = border * 3
    c = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    c.paste(im, (pad, pad), im)
    al = c.split()[3].point(lambda v: 255 if v > 110 else 0)
    g = ImageEnhance.Contrast(ImageOps.grayscale(c.convert('RGB'))).enhance(1.45)
    dots = Image.merge('RGB', [halftone(g, cell)] * 3)
    res = Image.new('RGBA', c.size, (0, 0, 0, 0))
    res.paste(paper_texture(c.size), (0, 0), rough_alpha(al, border, seed=seed))
    res.paste(dots, (0, 0), al.filter(ImageFilter.MinFilter(3)))
    res.crop(res.getbbox()).save(out)


def dots_silhouette(cut_png, out, width, cell=9, color=(242, 242, 236)):
    """White-dot halftone silhouette, no paper (for charcoal slides)."""
    im = Image.open(cut_png).convert('RGBA')
    im = im.crop(im.getbbox())
    s = width / im.width
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    al = im.split()[3].point(lambda v: 255 if v > 110 else 0)
    g = ImageOps.invert(ImageEnhance.Contrast(ImageOps.grayscale(im.convert('RGB'))).enhance(1.3))
    d = halftone(g, cell=cell)
    m = Image.fromarray(np.minimum(255 - np.asarray(d), np.asarray(al)).astype(np.uint8))
    o = Image.new('RGBA', im.size, (0, 0, 0, 0))
    o.paste(Image.new('RGBA', im.size, color + (255,)), (0, 0), m)
    o.save(out)


# ---------- masking ----------
def same_photo_subject(cut_png, out, cy=0.5):
    """Subject layer aligned to fit(src, cy). Stack: bg photo -> BIG TEXT -> this."""
    im = Image.open(cut_png).convert('RGBA')
    ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(.5, cy)).save(out)


# ---------- elevation line ----------
def elevation(out_txt, n_slides, profile, base=1185, seed=3):
    """Continuous jagged line across all slides (SVG path, x 0..n*1080).
    profile: list of per-slide (start_offset, end_offset) in px relative to base,
    negative = higher. e.g. flat [(0,0)], climb [(0,-300)].
    Use transform="translate(-1080*i,0)" on slide i."""
    r = np.random.default_rng(seed)
    xs = np.arange(0, n_slides * W + 1, 10)
    ys = []
    for x in xs:
        i = min(int(x // W), n_slides - 1)
        t = (x - i * W) / W
        a, b = profile[i]
        ys.append(base + a + (b - a) * (t ** 1.4))
    y = np.array(ys) + np.convolve(r.normal(0, 4, len(xs)), np.ones(4) / 4, 'same')
    path = 'M' + ' L'.join(f'{x:.0f} {v:.1f}' for x, v in zip(xs, y))
    open(out_txt, 'w').write(path)
    return path
