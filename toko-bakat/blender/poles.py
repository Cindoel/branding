"""Poles akhir: bloom, vignette, grain, teks. python poles.py in.png out.jpg "SUBTITLE|kata kuning" ["JUDUL|baris 2"]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts'); W, H = 1080, 1920
im = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS); a = np.asarray(im)/255.
hi = Image.fromarray((np.clip((a-.55)/.45, 0, 1)*a*255).astype('uint8'))
for r, k in ((14, .45), (60, .5)): a = 1-(1-a)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r)))/255.*k)
y, x = np.mgrid[-1:1:H*1j, -1:1:W*1j]; a *= (1-.42*np.clip((x*x*.6+y*y*.8)-.3, 0, 1))[..., None]
a += np.random.default_rng(1).normal(0, .012, (H, W, 1)); im = Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8'))
d = ImageDraw.Draw(im)
def font(f, s, w): t = ImageFont.truetype(os.path.join(F, f), s); t.set_variation_by_axes([w]); return t
KREM, EMAS, TINTA = (244, 233, 208), (255, 196, 70), (12, 9, 12)
if len(sys.argv) > 4:
    for i, t in enumerate(sys.argv[4].split('|')): d.text((W/2, 235+i*125), t, font=font('GrenzeGotisch.ttf', 150 if i == 0 else 118, 800), fill=EMAS if i == 0 else KREM, anchor='mm', stroke_width=9, stroke_fill=TINTA)
p = sys.argv[3].split('|'); f = font('Alegreya.ttf', 74, 800); tot = d.textlength(' '.join(p), font=f); X = (W-tot)/2
for i, t in enumerate(p): d.text((X, 1430), t, font=f, fill=EMAS if i else KREM, anchor='lm', stroke_width=8, stroke_fill=TINTA); X += d.textlength(t+' ', font=f)
im.save(sys.argv[2], quality=92)
