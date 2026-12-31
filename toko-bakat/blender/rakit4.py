"""Rakit Part 3: python rakit4.py FRAMES_DIR keluaran.mp4 | python rakit4.py suara keluaran.wav"""
import sys, os, glob, subprocess, wave, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
import rakit1 as r, musik
SR, FPS, W, H = r.SR, r.FPS, r.W, r.H; VO = 'ep3-silas-en.mp3'
# adegan, durasi, [(awal, akhir rekaman, mulai di dalam adegan)]
AD = [('d01', 3.0, [(0, 2.6, .3)]), ('d02', 4.5, [(3.1, 7.2, .45)]), ('d03', 5.0, [(7.6, 9.45, .7), (9.8, 11.7, 3.05)]), ('d04', 3.0, [(12.3, 13.9, 1.1)]), ('d05', 6.0, [(14.5, 19.4, .4)]), ('d06', 5.5, [(19.95, 24.5, .35)]), ('d07', 6.5, [(25.1, 31.1, .4)]), ('d08', 5.75, [(31.7, 36.9, .4)]), ('d09', 5.0, [(37.45, 41.0, .4)]), ('d10', 4.5, [(41.58, 44.5, .8)]),
      ('d11', 7.25, [(45.15, 51.8, .45)]), ('d12', 5.0, [(52.05, 56.2, .5)]), ('d13', 4.0, [(57.0, 60.2, .4)]), ('d14', 5.0, [(60.52, 64.9, .4)]), ('d15', 5.5, [(65.32, 67.6, .5), (67.6, 69.95, 3.0)]), ('d16', 5.25, [(70.25, 74.98, .3)]), ('d17', 3.5, [(75.55, 77.8, .8)]), ('d18', 7.5, [(78.36, 81.6, .8), (81.8, 84, 4.4)]), ('hitam', 3.0, [])]
K = """.15 .32 "Which|.4 .48 one|.56 .64 of|.72 .88 us|.96 1.04 will|1.12 1.2 you|1.36 1.92 *choose?"|3.25 3.36 He|3.44 3.6 looked|3.64 3.68 at|3.76 3.84 his|3.92 4.4 *daughter.|5.04 5.12 For|5.2 5.32 a|5.44 5.76 very|6 6.16 *long|6.24 6.72 *time.|7.75 7.84 Then|7.92 8 he|8.08 8.16 took|8.24 8.32 off|8.4 8.48 his|8.56 9.12 *mask.|9.9 10 "I'm|10.16 10.8 *sorry,"|10.88 11.04 he|11.16 11.52 said.|12.43 12.56 He|12.68 12.88 *wasn't|12.96 13.6 sorry.|14.64 14.72 He|14.8 15 walked|15.04 15.2 through|15.28 16 *time,|16.12 16.24 back|16.32 16.4 to|16.44 16.48 the|16.56 16.72 *girl|16.8 16.88 he|16.96 17.36 loved.|18 18.08 He|18.16 18.32 didn't|18.4 18.56 look|18.76 19.01 *back.|20.07 20.32 Runa|20.4 20.96 *faded.|21.44 21.52 Her|21.6 22.32 *hands.|22.48 22.56 Her|22.64 23.04 *hair.|23.52 23.6 Her|23.68 24.16 *name.|25.2 25.28 At|25.36 26 home,|26.08 26.16 her|26.28 26.4 mother|26.48 26.64 set|26.68 26.72 the|26.88 27.04 table|27.12 27.2 for|27.28 28.16 *one.|28.24 28.32 She|28.4 28.56 hummed|28.64 28.68 a|28.72 29.6 *lullaby,|29.68 29.76 and|29.84 30 didn't|30.08 30.16 know|30.24 30.64 *why.|31.8 31.84 But|31.92 32 the|32.08 32.4 shop|32.64 32.8 *never|32.88 33.2 throws|33.28 33.68 anything|33.88 34.56 away.|34.64 34.8 It|34.88 35.2 *keeps|35.28 35.36 what|35.44 35.48 the|35.52 35.76 world|35.84 36.48 *forgets.|37.54 37.6 The|37.68 38.08 *mask|38.16 38.24 was|38.36 38.48 still|38.56 39.2 warm.|39.44 39.6 So|39.72 39.92 Runa|40.08 40.16 put|40.24 40.32 it|40.44 40.64 *on.|41.68 41.76 And|41.84 42 one|42.08 42.24 by|42.32 42.88 one,|42.92 42.96 the|43.12 43.44 *jars|43.52 43.76 woke|43.84 44.1 up.|45.25 45.3 And|45.36 45.44 her|45.52 46.4 *father?|46.48 46.56 He|46.68 46.8 got|46.88 47.2 *everything|47.28 47.36 he|47.44 48.24 wanted.|48.28 48.32 A|48.4 49.12 *wife.|49.16 49.2 A|49.28 50 *home.|50.04 50.08 A|50.24 50.64 long,|50.8 50.96 *happy|51.04 51.47 life.|52.2 52.32 No|52.4 53.2 *guilt.|53.24 53.28 No|53.36 54.24 *nightmares.|54.48 54.64 He|54.68 55.04 slept|55.2 55.87 *beautifully.|57.14 57.2 When|57.24 57.28 he|57.36 57.52 was|57.6 58.16 *old,|58.24 58.32 he|58.44 58.56 had|58.68 58.8 one|58.88 59.2 *last|59.32 59.44 thing|59.52 59.6 to|59.72 60.1 do.|60.64 60.72 He|60.84 60.96 went|61.08 61.2 back|61.28 61.36 to|61.44 61.52 the|61.68 61.84 very|62 62.16 *first|62.24 62.88 *night.|63 63.12 And|63.24 63.52 waited|63.6 63.76 behind|63.84 63.92 the|64.16 64.7 *counter.|65.44 65.52 A|65.6 66.16 *heartbroken|66.28 66.4 young|66.52 66.64 man|66.72 66.96 walked|67.04 67.5 in.|68 68.08 "What|68.12 68.16 does|68.24 68.32 it|68.4 68.96 *cost?"|69.04 69.12 he|69.2 69.7 asked.|70.4 70.48 The|70.56 70.72 old|70.8 70.96 man|71.04 71.2 knew|71.36 71.76 *exactly|71.84 71.92 what|72 72.08 it|72.16 72.8 cost.|73.28 73.44 Her|73.72 74 name|74.08 74.16 was|74.24 74.9 *Runa.|75.7 75.92 "Just|76 76.16 *one|76.24 76.88 *memory,"|76.96 77.04 he|77.12 77.5 said.|78.48 78.56 The|78.76 78.96 shop|79.04 79.12 is|79.2 79.36 still|79.56 80.1 *open.|80.28 80.4 There's|80.44 80.48 a|80.56 80.72 *new|80.84 80.96 *Keeper|81.04 81.5 now.|81.92 82.5 *"So...|82.76 82.8 what|82.88 82.96 would|83.04 83.12 you|83.2 83.28 like|83.36 83.44 to|83.6 83.95 *buy?" """
kata = [(float(a), float(b), c) for a, b, c in (x.split(' ', 2) for x in K.strip().split('|'))]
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
r.Y = lambda t: 1580 if T['d03'][0] <= t < T['d03'][1] else 1420
_j = r.judul; r.judul = lambda d, bar, al: _j(d, ['The Talent Shop', 'Part 3'], al)
def frame(a):
    if a[1]: return r.frame(a)
    i, _, out = a; t = i/FPS-T['hitam'][0]; im = Image.new('RGB', (W, H), (3, 4, 5)); L = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(L); al = int(255*max(0, min(1, (t-.45)/.25)))
    d.text((W/2, H/2-60), 'The End', font=r.fnt('GrenzeGotisch.ttf', 260, 800), fill=(*r.EM, al), anchor='mm'); d.text((W/2, H/2+120), 'The Talent Shop', font=r.fnt('GrenzeGotisch.ttf', 92, 800), fill=(*r.KR, al), anchor='mm')
    im.paste(L, (0, 0), L); im.save(out, quality=94)
def suara(path):
    N = int(TOT*SR); V = np.zeros(N); v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(r.D0, '..', 'suara', VO), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4')
    for a, b, s in potong: c = v[int(a*SR):int(b*SR)].copy(); k = int(.015*SR); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k); i = int(s*SR); V[i:i+len(c)] += c
    V /= np.abs(V).max(); m = lambda n, d=0: T[n][0]+d; e = T['hitam'][0]
    z = T['d18'][0]+.4; ad = {'s2': T['d08'], 's4': T['d05'], 's5': T['d11'], 's6': (-9, -9), 's7': (-9, -9), 's9': (z, z+8.2), '_hening': [(m('d02'), T['d02'][1]), (m('d04'), T['d04'][1]), (m('d06', 2.6), T['d06'][1]), (m('d16', 2.4), T['d16'][1]), (e, e+9)]}
    ad['_nina'] = [(0, T['d01'][1], 'kotak'), (m('d07', 2.7), T['d07'][1], 'ibu'), (*T['d12'], 'kotak'), (e+.6, e+9, 'kotak')]; S_ = ad['_sfx'] = []; L_ = lambda n, a, c, k, j='langkah': S_.extend((m(n, a+c*i), j) for i in range(k))
    S_ += [(m('d01'), 'dum'), (m('d03', .55), 'retak'), (m('d03', .6), 'kilau'), (m('d04', .75), 'dum'), (m('d04', .75), 'retak'), (m('d04', 1.1), 'langkah'), (m('d05', .3), 'buka'), (m('d05', 5.1), 'dum'), (m('d08', 2.4), 'kilau'), (m('d08', 2.6), 'dum'), (m('d09', 2.9), 'dum'), (m('d09', 3.0), 'buka'), (m('d14'), 'kilau'), (m('d15', .05), 'langkah'), (m('d16', 3.3), 'dum'), (m('d18', .3), 'nada'), (m('d18', 4.3), 'dum'), (e, 'dum')]
    L_('d04', 1.45, .45, 4); L_('d05', 1.2, .48, 6); L_('d05', .5, .33, 14, 'detik'); S_ += [(m('d06', w), 'padam') for w in (1.75, 2.8, 3.85)]; L_('d08', 2.9, .2, 9, 'padam'); L_('d10', .4, .24, 13, 'padam'); S_ += [(m('d10', .4+.7*i), 'nada') for i in range(4)]
    L_('d11', .1, .57, 8); L_('d13', .1, .57, 7); L_('d14', .1, .33, 5, 'detik'); L_('d14', .1, .5, 3); L_('d15', .5, .5, 4); L_('d17', .4, .33, 5, 'detik')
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
