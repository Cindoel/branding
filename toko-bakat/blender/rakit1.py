"""Rakit episode 1: python rakit1.py FRAMES_DIR keluaran.mp4  (frame yang belum ada diganti frame terdekat)"""
import sys, os, glob, subprocess, wave, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFilter, ImageDraw, ImageFont
D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D0); import musik
SR, FPS, W, H = 44100, 12, 1080, 1920
# adegan: (nama, awal & akhir potongan VO, jeda sebelum VO, jeda sesudah)
AD = [('s1', 0, 5.3, .15, .3), ('s2', 6.44, 11.6, .2, .35), ('s3', 12.55, 16.8, .2, .4), ('s4', 17.86, 22.0, .1, .1), ('s5', 22.38, 23.88, .45, .7), ('s6', None, None, 3.2, 0), ('s7', 24.76, 28.8, .35, .4), ('s8', 29.4, 35.08, .15, .6), ('s9', 36.1, 42.88, .3, 1.8)]
K = """0.08 .16 Di|.28 .44 desa|.48 1.04 ini,|1.2 1.36 kamu|1.44 1.68 bisa|1.73 2 membeli|2.12 2.32 *bakat|2.4 2.64 *apa|2.72 3.24 *pun.|3.52 4.28 Bayarnya,|4.48 4.72 *satu|4.8 5.24 *kenangan.|6.45 6.72 Pandai|6.8 7.12 besi|7.2 7.52 membeli|7.6 7.92 *tangan|8 8.08 *yang|8.16 8.72 *kuat.|8.96 9.12 Ia|9.2 9.52 *lupa|9.64 9.76 nama|9.88 10.56 anjingnya.|10.8 11.08 Murah,|11.12 11.52 kan?|12.6 12.8 Runa|12.88 13.04 cuma|13.12 13.28 ingin|13.36 13.6 satu|13.68 14.2 hal.|14.4 14.64 *Suara|14.72 15.36 *merdu,|15.52 15.84 supaya|15.92 16.16 ibunya|16.24 16.76 bangga.|17.89 18.24 "Kenangan|18.36 18.48 mana|18.56 18.64 yang|18.69 18.8 Tuan|18.88 19.52 ambil?"|19.6 19.76 tanya|19.88 20.16 Runa.|20.56 20.72 Sang|20.76 21.2 Penukar|21.28 21.92 tersenyum.|22.42 22.48 *"Yang|22.64 22.96 *paling|23.08 23.76 *berharga."|24.79 25.04 Malam|25.24 25.76 itu,|25.84 26.08 Runa|26.16 27 *bernyanyi.|27.28 27.68 Seluruh|27.76 28.04 desa|28.08 28.78 menangis.|29.44 29.76 Seorang|29.84 30.32 perempuan|30.4 30.88 memeluknya|30.96 31.52 erat.|31.76 32 Runa|32.12 32.4 bertanya|32.48 33.36 pelan...|33.4 34.24 *"Maaf,|34.28 34.48 *Ibu|34.56 35.07 *siapa?"|36.12 36.16 Di|36.24 36.96 toko,|37 37.2 satu|37.28 37.68 toples|37.76 38 baru|38.08 38.72 menyala.|38.96 39.2 Tapi|39.28 39.52 toples|39.56 39.6 di|39.68 40.56 sebelahnya...|40.64 41.12 bertuliskan|41.2 41.44 nama|41.52 41.68 *Sang|41.76 42.08 *Penukar|42.16 42.96 *sendiri."""
kata = [(float(a), float(b), c) for a, b, c in (x.split(' ', 2) for x in K.split('|'))]
T, q, grup = {}, 0, []
for n, a, b, p, s in AD:
    d = p+(b-a if a is not None else 0)+s; d = round(d*FPS)/FPS; T[n] = (q, q+d); o = q+p-(a or 0); g = []
    if a is not None:
        ks = [(x+o, y+o, w) for x, y, w in kata if a <= x < b]
        for i, k in enumerate(ks):
            g.append(k)
            if len(g) == 3 or k[2][-1] in '.,?"' or i == len(ks)-1: grup.append(g); g = []
    q += d
TOT = q
def fnt(f, s, w): t = ImageFont.truetype(os.path.join(D0, '..', 'fonts', f), s); t.set_variation_by_axes([w]); return t
KR, EM, TI = (244, 233, 208), (255, 196, 70), (12, 9, 12)
yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; VIG = (1-.42*np.clip((xx*xx*.6+yy*yy*.8)-.3, 0, 1))[..., None].astype('f4')
def judul(d, bar, al):
    for i, t in enumerate(bar):
        f = fnt('GrenzeGotisch.ttf', 150 if i == 0 else 100, 800); d.text((W/2, 270+i*120), t, font=f, fill=(*(EM if i == 0 else KR), al), anchor='mm', stroke_width=9, stroke_fill=(*TI, al))
def frame(a):
    i, src, out = a; t = i/FPS; im = Image.open(src).convert('RGB'); x = np.asarray(im.resize((W, H), Image.LANCZOS), 'f4')/255
    sm = np.asarray(im, 'f4')/255; hi = Image.fromarray((np.clip((sm-.55)/.45, 0, 1)*sm*255).astype('u1'))
    for r, k in ((7, .45), (30, .5)): x = 1-(1-x)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r)).resize((W, H)), 'f4')/255*k)
    x = x*VIG*min(1, (i+3)/5, max(0, (TOT-t)/.5)); x += np.random.default_rng(i).normal(0, .012, (H//2, W//2, 1)).repeat(2, 0).repeat(2, 1); im = Image.fromarray((x.clip(0, 1)*255).astype('u1'))
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    if t < T['s1'][1]-.2: judul(d, ['Toko Bakat', 'bayar pakai kenangan'], 255)
    c = T['s9'][1]-2.0
    if t > c: judul(d, ['Kamu mau beli', 'bakat apa?'], int(255*min(1, (t-c)/.3)))
    for j, g in enumerate(grup):
        ak = min(g[-1][1]+.35, grup[j+1][0][0] if j+1 < len(grup) else 1e9)
        if g[0][0]-.04 <= t < ak:
            f = fnt('Alegreya.ttf', 78, 800); ws = [w.lstrip('*') for *_, w in g]; sp = d.textlength(' ', font=f); X = (W-sum(d.textlength(w, font=f) for w in ws)-sp*(len(ws)-1))/2
            for (s, e, w), z in zip(g, ws): d.text((X, 1420), z, font=f, fill=EM if s-.04 <= t else KR, anchor='lm', stroke_width=8, stroke_fill=TI); X += d.textlength(z, font=f)+sp
    im.paste(L, (0, 0), L); im.save(out, quality=94)
def suara(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(D0, '..', 'suara', 'ep1-noxara.mp3'), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout; v = np.frombuffer(raw, 'f4'); N = int(TOT*SR); V = np.zeros(N)
    for n, a, b, p, s in AD:
        if a is None: continue
        c = v[int(a*SR):int(b*SR)].copy(); k = int(.02*SR); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k); i = int((T[n][0]+p)*SR); c = c[:N-i]; V[i:i+len(c)] += c
    V /= np.abs(V).max(); e = np.convolve(np.abs(V), np.ones(SR//5)/(SR//5), 'same'); duck = 1-.55*np.clip(e/.08, 0, 1); M = musik.buat(TOT, T)[:N]; M = np.pad(M, ((0, N-len(M)), (0, 0)))
    m = V[:, None]*.85+M*duck[:, None]*.5; m = np.tanh(m*1.1)*.9; w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    fd, out = sys.argv[1:3]; tmp = out+'_tmp'; os.makedirs(tmp, exist_ok=True); job, i, kurang = [], 0, 0
    for n, *_ in AD:
        F = {int(os.path.basename(f)[3:7]): f for f in glob.glob(f'{fd}/{n}_????.png')}
        for k in range(round((T[n][1]-T[n][0])*FPS)):
            if k not in F: kurang += 1
            job.append((i, F[min(F, key=lambda z: abs(z-k))], f'{tmp}/{i:05d}.jpg')); i += 1
    print('durasi', round(TOT, 2), 'frame', i, 'frame kurang', kurang)
    with ProcessPoolExecutor(4) as ex: list(ex.map(frame, job, chunksize=8))
    suara(tmp+'/a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', tmp+'/%05d.jpg', '-i', tmp+'/a.wav', '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True)
