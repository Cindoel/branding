"""Rakit Part 1 versi panjang: python rakit2.py FRAMES_DIR keluaran.mp4  (memakai alat dari rakit1)"""
import sys, os, glob, subprocess, wave, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
import rakit1 as r, musik
SR, FPS, W, H = r.SR, r.FPS, r.W, r.H
V1, V2 = 'ep1-silas-en.mp3', 'ep1-silas-en-2.mp3'
# adegan: nama, durasi, [(rekaman, awal, akhir, mulai di dalam adegan)]
a1 = {n: (a, b, p) for n, a, b, p, _ in r.AD}
lama = lambda n: (n, r.T[n][1]-r.T[n][0], [(V1, *a1[n])] if a1[n][0] is not None else [])
AD = [lama('s1'), lama('s2'), lama('s3'), ('b04', 8.5, [(V2, .07, 6.98, .35)])]+[lama(n) for n in ('s4', 's5', 's6', 's7', 's8')]+[
    ('b10', 10.0, [(V2, 7.93, 15.7, 1.6)]), ('b11', 2.583, [(V2, 16.17, 18.1, .2)]), ('b11b', 3.25, [(V2, 18.1, 20.6, .15)]), ('b12', 6.5, [(V2, 20.84, 26.4, .4)]), ('b13', 6.5, [(V2, 27.08, 32.7, .4)]),
    ('b14', 5.0, [(V2, 33.05, 37.0, .25)]), ('b15', 3.0, [(V2, 37.35, 38.9, .3)]), ('b16', 7.75, [(V2, 39.28, 44.9, 1.2)]), ('b17', 6.0, [(V2, 45.54, 47.3, .4), (V2, 47.68, 48.5, 4.6)]), ('hitam', 2.75, [])]
K2 = """.08 .16 It|.24 .4 was|.48 .8 only|.88 1.04 ever|1.12 1.28 the|1.36 1.44 *two|1.52 1.6 of|1.68 1.95 them.|2.56 2.72 Her|2.88 3.04 *father|3.12 3.28 walked|3.36 3.52 into|3.6 3.68 the|3.84 4 *forest|4.08 4.24 when|4.28 4.32 she|4.4 4.48 was|4.56 4.6 a|4.64 5.05 baby.|5.76 5.92 He|6.04 6.16 *never|6.24 6.4 came|6.48 6.8 home.|7.98 8 The|8.08 8.4 woman|8.48 8.72 didn't|8.8 9.35 scream.|9.92 10.08 She|10.16 10.24 just|10.32 10.56 hummed|10.64 10.72 an|10.8 10.96 old|11.04 11.55 *lullaby.|12.36 12.56 Runa|12.64 12.88 knew|12.96 13.2 every|13.28 13.62 *note.|14.4 14.48 But|14.56 14.72 not|14.8 14.88 the|15.02 15.37 *face.|16.24 16.4 So|16.48 16.72 Runa|16.8 17.04 ran|17.12 17.2 back|17.24 17.28 to|17.36 17.44 the|17.6 18.08 shop.|18.13 18.24 "Take|18.32 18.4 the|18.56 18.96 *voice.|19.04 19.12 Give|19.24 19.36 me|19.48 19.6 back|19.64 19.68 what|19.92 20.05 I|20.12 20.35 *sold."|20.88 21.28 "Nobody|21.36 21.6 gets|21.68 21.76 it|21.92 22.4 *back,"|22.48 22.64 said|22.68 22.72 the|22.8 23.16 Keeper.|23.64 23.76 "I|23.84 23.92 should|24 24.25 *know.|24.88 24.92 I|24.96 25.04 was|25.12 25.2 the|25.28 25.52 *first|25.6 26.08 *customer."|27.12 27.44 Behind|27.52 27.68 her|27.84 28 jar|28.08 28.24 stood|28.32 28.4 an|28.48 28.72 *older|28.8 29.1 one,|29.36 29.52 thick|29.6 29.76 with|29.84 30.23 dust.|30.72 30.8 It|30.88 30.96 had|31 31.04 the|31.12 31.52 *Keeper's|31.6 31.76 own|31.84 32 name|32.08 32.16 on|32.24 32.41 it.|33.1 33.28 "What|33.32 33.36 did|33.44 33.52 you|33.6 34.2 *forget?"|34.32 34.4 she|34.56 34.85 asked.|35.36 35.44 "I|35.48 35.6 don't|35.84 36.32 *remember,"|36.4 36.48 he|36.55 36.78 said.|37.44 37.6 So|37.68 38 Runa|38.08 38.4 *opened|38.52 38.66 it.|39.36 39.99 Inside,|40.32 40.4 a|40.52 40.64 young|40.72 40.96 man|41.04 41.12 was|41.2 41.44 humming|41.56 41.68 that|41.76 42 *same|42.04 42.55 *lullaby...|42.96 43.04 to|43.08 43.12 a|43.2 43.52 baby|43.6 43.76 with|43.84 44.08 bright|44.16 44.32 *red|44.4 44.66 *hair.|45.6 45.7 The|45.88 46.08 Keeper|46.16 46.4 touched|46.52 46.64 his|46.75 47.08 *mask.|47.72 48.2 *"...Runa?\""""
KT = {V1: r.kata, V2: [(float(a), float(b), c) for a, b, c in (x.split(' ', 2) for x in K2.split('|'))]}
T, q, grup, potong = {}, 0, [], []
for n, d, vo in AD:
    d = round(d*FPS)/FPS; T[n] = (q, q+d)
    for f, a, b, p in vo:
        potong.append((f, a, b, q+p)); g = []; ks = [(x-a+q+p, y-a+q+p, w) for x, y, w in KT[f] if a <= x < b]
        for i, k in enumerate(ks):
            g.append(k)
            if len(g) == 3 or k[2][-1] in '.,?"' or i == len(ks)-1: grup.append(g); g = []
    q += d
TOT = q; r.TOT = TOT+9; r.T = {'s1': T['s1'], 's9': (0, 1e9)}; r.grup = grup
def frame(a):
    if a[1]: return r.frame(a)
    i, _, out = a; t = i/FPS-T['hitam'][0]; im = Image.new('RGB', (W, H), (3, 4, 5)); L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L)
    al = int(255*max(0, min(1, (t-.45)/.25)))
    d.text((W/2, H/2-60), 'Part 2', font=r.fnt('GrenzeGotisch.ttf', 260, 800), fill=(*r.EM, al), anchor='mm'); d.text((W/2, H/2+120), 'The Talent Shop', font=r.fnt('GrenzeGotisch.ttf', 92, 800), fill=(*r.KR, al), anchor='mm')
    im.paste(L, (0, 0), L); im.save(out, quality=94)
def suara(path):
    N = int(TOT*SR); V = np.zeros(N); src = {}
    for f in (V1, V2): v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(r.D0, '..', 'suara', f), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4'); k = np.abs(v) > .02; src[f] = v/np.sqrt((v[k]**2).mean())*.13
    for f, a, b, s in potong:
        c = src[f][int(a*SR):int(b*SR)].copy(); k = int(.02*SR); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k); i = int(s*SR); V[i:i+len(c)] += c
    V /= np.abs(V).max(); m = lambda n, d=0: T[n][0]+d; ad = {n: T[n] for n in ('s2', 's4', 's5', 's6', 's7')}; ad['s9'] = T['b13']; e = T['hitam'][0]
    ad['_hening'] = [(m('b15', 1.0), e+9)]; ad['_nina'] = [(*T['b04'], 'kotak'), (m('b10', .1), T['b10'][1]-.2, 'ibu'), (m('b16', .1), T['b16'][1], 'ayah'), (m('b17', 4.0), e-.4, 'kotak')]
    ad['_sfx'] = [(m('b11', .12+.242*i), 'langkah') for i in range(10)]+[(m('b12', 6.5*(.36+i*.0325)), 'padam') for i in range(0, 16, 2)]+[(m('b14'), 'dum'), (m('b15', 1.25), 'buka'), (m('b17'), 'dum'), (m('b17', 2.04), 'retak'), (m('b17', 2.5), 'retak'), (m('b17', 3.6), 'retak'), (e, 'dum'), (e+.45, 'nada')]
    env = np.convolve(np.abs(V), np.ones(SR//5)/(SR//5), 'same'); duck = 1-.55*np.clip(env/.08, 0, 1); M = musik.buat(TOT+1.2, ad)[:N]
    x = V[:, None]*.85+M*duck[:, None]*.5; x = np.tanh(x*1.1)*.9; x *= np.clip((TOT-np.arange(N)/SR)/.25, 0, 1)[:, None]
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    fd, out = sys.argv[1:3]; tmp = out+'_tmp'; os.makedirs(tmp, exist_ok=True)
    if fd == 'suara': suara(out); print('durasi', TOT, {n: round(t[0], 2) for n, t in T.items()}); sys.exit()
    job, i, kurang = [], 0, 0
    for n, *_ in AD:
        F = {int(os.path.basename(f)[len(n)+1:len(n)+5]): f for f in glob.glob(f'{fd}/{n}_????.png')}
        for k in range(round((T[n][1]-T[n][0])*FPS)):
            if n != 'hitam' and k not in F: kurang += 1
            job.append((i, F[min(F, key=lambda z: abs(z-k))] if n != 'hitam' else None, f'{tmp}/{i:05d}.jpg')); i += 1
    print('durasi', round(TOT, 2), 'frame', i, 'frame kurang', kurang)
    with ProcessPoolExecutor(4) as ex: list(ex.map(frame, job, chunksize=8))
    suara(tmp+'/a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', tmp+'/%05d.jpg', '-i', tmp+'/a.wav', '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True)
