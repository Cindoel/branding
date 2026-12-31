"""Rakit episode 1: python rakit1.py FRAMES_DIR keluaran.mp4  (frame yang belum ada diganti frame terdekat)"""
import sys, os, glob, subprocess, wave, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFilter, ImageDraw, ImageFont
D0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D0); import musik
SR, FPS, W, H = 44100, 12, 1080, 1920
# adegan: (nama, awal & akhir potongan VO, jeda sebelum VO, jeda sesudah)
AD = [('s1', 0, 5.35, .15, .3), ('s2', 6.9, 12.15, .2, .35), ('s3', 13.5, 18.65, .15, .4), ('s4', 20.0, 23.7, .1, .2), ('s5', 24.1, 25.7, .45, .7), ('s6', None, None, 3.2, 0), ('s7', 26.9, 30.8, .35, .5), ('s8', 32.15, 37.1, .15, .7), ('s9', 38.35, 44.24, .3, 2.2)]
K = """0.08 .16 In|.24 .4 this|.48 1.06 village,|1.36 1.44 you|1.52 1.6 can|1.68 2 buy|2.16 2.32 *any|2.44 2.87 *talent.|3.36 3.44 The|3.68 3.97 price?|4.56 4.72 *One|4.8 5.31 *memory.|6.94 7 The|7.12 7.52 blacksmith|7.6 7.84 bought|7.92 8.32 *stronger|8.4 8.92 *hands.|9.36 9.44 He|9.6 9.76 *forgot|9.84 9.92 his|10 10.24 dog's|10.4 10.6 name.|11.12 11.2 A|11.28 11.76 bargain,|11.92 12.1 right?|13.64 13.84 Runa|13.92 14.32 wanted|14.4 14.64 just|14.72 14.96 one|15.04 15.31 thing.|15.84 15.92 A|16 16.48 *beautiful|16.56 17.02 *voice,|17.36 17.44 to|17.52 17.6 make|17.68 17.76 her|17.92 18.08 *mother|18.16 18.6 proud.|20.08 20.24 "Which|20.32 20.56 *memory|20.64 20.72 will|20.8 20.88 you|21.04 21.44 take?"|21.52 21.6 she|21.68 22.03 asked.|22.64 22.72 The|22.88 23.04 Keeper|23.12 23.64 smiled.|24.22 24.28 *"The|24.32 24.48 *one|24.56 24.72 *you|24.8 25.12 *treasure|25.36 25.64 *most."|26.96 27.12 That|27.2 27.6 night,|28.04 28.24 Runa|28.32 28.73 *sang.|29.28 29.36 And|29.44 29.52 the|29.6 29.84 whole|29.92 30.24 village|30.32 30.73 *wept.|32.2 32.32 One|32.4 32.64 woman|32.72 32.88 held|32.96 33.12 her|33.32 33.56 tight.|34.09 34.32 Runa|34.36 34.77 whispered...|35.32 35.44 *"I'm|35.52 35.88 *sorry.|36.48 36.56 *Who|36.64 36.8 *are|36.88 37.02 *you?"|38.4 38.48 Back|38.56 38.64 in|38.72 38.8 the|38.96 39.36 shop,|39.44 39.52 a|39.64 39.76 new|39.84 40 jar|40.08 40.24 was|40.28 40.68 glowing.|41.12 41.2 But|41.24 41.28 the|41.36 41.52 jar|41.64 41.92 beside|42 42.21 it...|42.59 42.64 had|42.68 42.72 the|42.8 43.2 *Keeper's|43.28 43.52 *own|43.64 43.76 *name|43.8 43.84 on|43.92 44.2 it."""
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
        f = fnt('GrenzeGotisch.ttf', 142 if i == 0 else 100, 800); d.text((W/2, 270+i*120), t, font=f, fill=(*(EM if i == 0 else KR), al), anchor='mm', stroke_width=9, stroke_fill=(*TI, al))
Y = lambda t: 1420
def frame(a):
    i, src, out = a; t = i/FPS; im = Image.open(src).convert('RGB'); x = np.asarray(im.resize((W, H), Image.LANCZOS), 'f4')/255
    sm = np.asarray(im, 'f4')/255; hi = Image.fromarray((np.clip((sm-.55)/.45, 0, 1)*sm*255).astype('u1'))
    for r, k in ((7, .45), (30, .5)): x = 1-(1-x)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r)).resize((W, H)), 'f4')/255*k)
    x = x*VIG*min(1, (i+3)/5, max(0, (TOT-t)/.5)); x += np.random.default_rng(i).normal(0, .012, (H//2, W//2, 1)).repeat(2, 0).repeat(2, 1); im = Image.fromarray((x.clip(0, 1)*255).astype('u1'))
    L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    if t < T['s1'][1]-.2: judul(d, ['The Talent Shop', 'pay with a memory'], 255)
    c = T['s9'][1]-2.0
    if t > c: judul(d, ['What talent', 'would you buy?'], int(255*min(1, (t-c)/.3)))
    for j, g in enumerate(grup):
        ak = min(g[-1][1]+.35, grup[j+1][0][0]-.04 if j+1 < len(grup) else 1e9)
        if g[0][0]-.04 <= t < ak:
            f = fnt('Alegreya.ttf', 78, 800); ws = [w.lstrip('*') for *_, w in g]; sp = d.textlength(' ', font=f); X = (W-sum(d.textlength(w, font=f) for w in ws)-sp*(len(ws)-1))/2
            for (s, e, w), z in zip(g, ws): d.text((X, Y(t)), z, font=f, fill=EM if s-.04 <= t else KR, anchor='lm', stroke_width=8, stroke_fill=TI); X += d.textlength(z, font=f)+sp
    im.paste(L, (0, 0), L); im.save(out, quality=94)
def suara(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(D0, '..', 'suara', 'ep1-silas-en.mp3'), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout; v = np.frombuffer(raw, 'f4'); N = int(TOT*SR); V = np.zeros(N)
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
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', tmp+'/%05d.jpg', '-i', tmp+'/a.wav', '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True)
