"""Rakit Part 2: python rakit3.py FRAMES_DIR keluaran.mp4 | python rakit3.py suara keluaran.wav"""
import sys, os, glob, subprocess, wave, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
import rakit1 as r, musik
SR, FPS, W, H = r.SR, r.FPS, r.W, r.H; VO = 'ep2-silas-en.mp3'
# adegan, durasi, [(awal, akhir rekaman, mulai di dalam adegan)]
AD = [('c01', 5.0, [(0, 4.43, .4)]), ('c02', 4.25, [(4.62, 8.66, .35)]), ('c03', 6.5, [(8.66, 14.42, .4)]), ('c04', 6.0, [(14.42, 19.62, .35)]), ('c05', 5.0, [(19.62, 23.58, .35)]), ('c06', 8.5, [(23.58, 30.78, .3)]), ('c07', 5.5, [(30.78, 35.02, .5)]), ('c08', 6.5, [(35.02, 38.56, .3), (38.56, 39.99, 4.2)]),
      ('c09', 4.5, [(39.99, 43.5, .4)]), ('c09b', 3.75, [(43.5, 45.18, .4)]), ('c10', 5.0, [(45.18, 47.78, .3), (47.78, 49.34, 3.1)]), ('c11', 5.25, [(49.34, 53.74, .3)]), ('c12', 3.0, [(53.74, 55.18, .9)]), ('c13', 5.25, [(55.18, 57.17, .3), (57.17, 59.03, 2.7)]), ('c14', 5.5, [(59.03, 61.41, .5), (61.41, 63.18, 3.4)]), ('c15', 4.5, [(63.18, 66.62, .4)]), ('c16', 4.75, [(66.62, 70.4, .4)]), ('c17', 5.25, [(70.4, 73.25, .8)]), ('hitam', 2.75, [])]
K = """.08 .16 The|.24 .64 *Keeper|.8 .96 had|1.01 1.07 a|1.12 1.92 *daughter.|2.24 2.32 And|2.4 2.48 he|2.56 2.8 left|2.88 2.96 her|3.2 3.28 on|3.44 4.05 *purpose.|4.72 4.88 "You're|5 5.12 my|5.36 6 *father,"|6.08 6.24 said|6.32 6.88 Runa.|7.12 7.28 "Why|7.36 7.52 did|7.6 7.68 you|7.84 8.08 *go?"|8.92 9.04 Long|9.2 9.36 before|9.44 10.08 Runa,|10.16 10.24 he|10.32 10.48 loved|10.52 10.56 a|10.64 11.52 *girl.|11.6 11.68 They|11.73 11.84 grew|11.92 12 up|12.08 12.96 together.|13.04 13.12 He|13.24 13.36 never|13.4 13.6 told|13.68 14.24 her.|14.6 14.72 Then|14.8 14.88 she|14.96 15.2 married|15.28 15.52 another|15.6 16.4 *man.|16.48 16.64 So|16.72 16.8 he|16.88 17.12 married|17.32 17.52 someone|17.64 18.32 too.|18.4 18.48 But|18.56 18.64 not|18.72 18.8 for|18.88 19.6 *love.|19.68 19.76 A|19.92 20.08 baby|20.16 20.96 came.|21.04 21.12 He|21.24 21.36 felt|21.44 22.24 *nothing.|22.32 22.4 Or|22.48 22.56 so|22.64 22.72 he|22.8 23.6 believed.|23.68 23.76 So|23.84 23.92 he|24 24.16 bought|24.24 24.4 the|24.52 24.64 one|24.72 25.12 *talent|25.36 25.52 no|25.6 25.68 one|25.76 25.92 should|26 26.72 own.|26.8 27.2 Walking|27.28 27.44 through|27.52 28.52 *time.|28.56 28.64 The|28.88 29.6 price?|29.68 29.84 One|29.92 30.8 *memory.|30.94 30.96 He|31.08 31.2 went|31.36 31.84 back,|31.92 32 and|32.12 32.24 found|32.32 33.28 *himself.|33.36 33.44 Just|33.52 33.6 a|33.68 33.92 shy|34 34.24 little|34.4 35.04 *boy.|35.12 35.36 "Tell|35.44 35.92 *her,"|36 36.08 he|36.12 36.88 whispered.|36.99 37.2 "Before|37.28 37.52 someone|37.64 37.76 else|37.84 38.64 *does."|38.78 38.8 And|38.84 38.88 the|39 39.12 boy|39.2 40 *did.|40.08 40.16 He|40.24 40.32 had|40.4 41.12 *won.|41.16 41.2 But|41.28 41.36 he|41.44 41.6 couldn't|41.8 42 *remember|42.08 42.24 who|42.32 42.4 was|42.56 42.72 waiting|42.8 42.88 at|43.04 43.6 *home.|43.68 43.76 So|43.84 43.92 he|44 44.16 stayed|44.24 44.32 at|44.36 44.4 the|44.48 45.2 *shop.|45.36 45.52 "So|45.6 45.68 you|45.8 45.92 never|46 46.24 *loved|46.32 46.8 us,"|46.88 47.04 said|47.12 47.84 Runa.|47.92 48.48 *"No,"|48.56 48.64 he|48.72 49.36 said.|49.44 49.6 "Then|49.68 49.84 why|49.92 50 was|50.08 50.16 I|50.2 50.24 in|50.32 50.48 your|50.56 51.44 *jar?|51.52 51.6 It|51.68 51.92 only|52.08 52.24 takes|52.28 52.32 what|52.4 52.48 you|52.56 52.8 *treasure|52.88 53.76 *most."|53.9 53.92 He|54 54.08 had|54.16 54.24 no|54.32 55.2 *answer.|55.28 55.44 Then|55.52 55.76 Runa|55.84 56 looked|56.08 56.16 at|56.24 56.32 her|56.76 57.24 *hands.|57.28 57.36 She|57.48 57.6 could|57.72 57.84 see|57.92 58.16 right|58.28 58.4 *through|58.48 59.05 them.|59.12 59.2 A|59.28 59.6 changed|59.68 60.16 *past|60.2 60.56 travels|60.72 61.48 slowly.|61.52 62.2 Tonight,|62.24 62.32 it|62.4 62.64 reached|62.92 63.21 *her.|63.28 63.36 If|63.44 63.52 he|63.6 63.84 married|63.88 63.92 the|64 64.16 girl|64.24 64.4 he|64.48 65.16 loved...|65.2 65.44 Runa|65.52 65.6 was|65.72 65.84 *never|65.92 66.64 *born.|66.72 66.8 He|66.88 67.04 could|67.12 67.2 go|67.28 67.44 back|67.48 67.52 and|67.6 67.84 *undo|67.92 68.44 it.|68.48 68.56 But|68.6 68.64 he|68.72 68.88 would|69 69.12 *lose|69.2 69.28 that|69.36 69.6 girl|69.72 70.41 *forever.|70.56 71.4 *"Father...|71.44 71.6 which|71.68 71.76 one|71.8 71.84 of|71.92 72.08 us|72.16 72.24 will|72.32 72.4 you|72.48 73.24 *choose?\""""
kata = [(float(a), float(b), c) for a, b, c in (x.split(' ', 2) for x in K.split('|'))]
T, q, grup, potong = {}, 0, [], []
for n, d, vo in AD:
    d = round(d*FPS)/FPS; T[n] = (q, q+d)
    for a, b, p in vo:
        potong.append((a, b, q+p)); g = []; ks = [(x-a+q+p, y-a+q+p, w) for x, y, w in kata if a <= x < b]
        for i, k in enumerate(ks):
            g.append(k)
            if len(g) == 3 or k[2][-1] in '.,?"' or i == len(ks)-1: grup.append(g); g = []
    q += d
TOT = q; r.TOT = TOT+9; r.T = {'s1': (0, 3.6), 's9': (0, 1e9)}; r.grup = grup
_j = r.judul; r.judul = lambda d, bar, al: _j(d, ['The Talent Shop', 'Part 2'], al)
def frame(a):
    if a[1]: return r.frame(a)
    i, _, out = a; t = i/FPS-T['hitam'][0]; im = Image.new('RGB', (W, H), (3, 4, 5)); L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L); al = int(255*max(0, min(1, (t-.45)/.25)))
    d.text((W/2, H/2-60), 'Part 3', font=r.fnt('GrenzeGotisch.ttf', 260, 800), fill=(*r.EM, al), anchor='mm'); d.text((W/2, H/2+120), 'The Talent Shop', font=r.fnt('GrenzeGotisch.ttf', 92, 800), fill=(*r.KR, al), anchor='mm')
    im.paste(L, (0, 0), L); im.save(out, quality=94)
def suara(path):
    N = int(TOT*SR); V = np.zeros(N); v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(r.D0, '..', 'suara', VO), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4')
    for a, b, s in potong: c = v[int(a*SR):int(b*SR)].copy(); k = int(.015*SR); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k); i = int(s*SR); V[i:i+len(c)] += c
    V /= np.abs(V).max(); m = lambda n, d=0: T[n][0]+d; e = T['hitam'][0]; x6 = (m('c06', 5.2), T['c06'][1])
    ad = {'s2': T['c03'], 's4': T['c04'], 's5': T['c10'], 's6': x6, 's7': (x6[1], x6[1]), 's9': (m('c14'), m('c14')+8.2), '_hening': [(m('c12'), T['c12'][1]), (m('c17'), e+9)]}
    ad['_nina'] = [(*T['c05'], 'kotak'), (m('c11', 2.2), T['c11'][1], 'kotak'), (m('c17', .1), e-.15, 'kotak')]
    ad['_sfx'] = [(m('c05', 2.5+.52*i), 'langkah') for i in range(5)]+[(m('c06', 3.3+.33*i), 'detik') for i in range(14)]+[(m('c07', .1), 'buka')]+[(m('c07', .2+.33*i), 'detik') for i in range(7)]+[(m('c07', .6+.48*i), 'langkah') for i in range(5)]+[(m('c08', 3.8+.28*i), 'langkah') for i in range(6)]+[(m('c08', 5.4), 'kilau')]
    ad['_sfx'] += [(m('c09', .1+.45*i), 'langkah') for i in (0, 1, 2, 7, 8, 9)]+[(m('c09b', 2.25), 'dum'), (m('c01'), 'retak'), (m('c13', 1.8), 'kilau'), (m('c13', 2.7), 'dum')]+[(m('c14', .7+.3*i), 'padam') for i in range(13)]+[(m('c15'), 'dum'), (m('c15', .6), 'kilau'), (m('c16'), 'dum'), (m('c17', 3.7), 'kilau'), (e, 'dum'), (e+.45, 'nada')]
    env = np.convolve(np.abs(V), np.ones(SR//5)/(SR//5), 'same'); duck = 1-.55*np.clip(env/.08, 0, 1); M = musik.buat(TOT+1.2, ad)[:N]
    x = V[:, None]*.85+M*duck[:, None]*.5; x = np.tanh(x*1.1)*.9; x *= np.clip((TOT-np.arange(N)/SR)/.25, 0, 1)[:, None]
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    fd, out = sys.argv[1:3]
    if fd == 'suara': suara(out); print('durasi', TOT, {n: round(t[0], 2) for n, t in T.items()}); sys.exit()
    tmp = out+'_tmp'; os.makedirs(tmp, exist_ok=True); job, i, kurang = [], 0, 0
    for n, *_ in AD:
        F = {int(os.path.basename(f)[len(n)+1:len(n)+5]): f for f in glob.glob(f'{fd}/{n}_????.png')}
        for k in range(round((T[n][1]-T[n][0])*FPS)):
            if n != 'hitam' and k not in F: kurang += 1
            job.append((i, F[min(F, key=lambda z: abs(z-k))] if n != 'hitam' else None, f'{tmp}/{i:05d}.jpg')); i += 1
    print('durasi', round(TOT, 2), 'frame', i, 'frame kurang', kurang)
    with ProcessPoolExecutor(4) as ex: list(ex.map(frame, job, chunksize=8))
    suara(tmp+'/a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', tmp+'/%05d.jpg', '-i', tmp+'/a.wav', '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True)
