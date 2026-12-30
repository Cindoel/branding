"""Musik dan efek suara sintetis (orisinal, bebas royalti). fungsi buat(durasi, adegan) -> stereo float 44.1k"""
import numpy as np
SR = 44100
def nf(m): return 440*2**((m-69)/12)
def petik(f, d, terang=.5):  # Karplus-Strong ala kecapi
    n = int(SR/f); L = int(d*SR); b = np.random.default_rng(int(f*7)).uniform(-1, 1, n); b = terang*b+(1-terang)*np.roll(b, 1); o = np.empty(L)
    i = 0
    while i < L: k = min(n, L-i); o[i:i+k] = b[:k]; b = .996*.5*(b+np.roll(b, 1)); i += n
    return o*np.minimum(1, np.arange(L)[::-1]/(.05*SR))
def kotak(f, d): t = np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)*np.exp(-3*t)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-7*t)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-14*t))
def pad(f, d, v=4.5, vib=.004):  # paduan suara samar
    t = np.arange(int(d*SR))/SR; o = 0
    for det in (.997, 1, 1.004):
        ph = 2*np.pi*f*det*t+vib*f/v*np.sin(2*np.pi*v*det*t)
        for h in range(1, 9): fr = f*h; o = o+np.sin(h*ph)/h*(np.exp(-((fr-650)/320)**2)+.6*np.exp(-((fr-1100)/300)**2)+.25)
    e = np.minimum(1, np.minimum(t/.25, (d-t)/.35)).clip(0); return o*e/4
def derau(d, lo, hi, seed=0):
    L = int(d*SR); X = np.fft.rfft(np.random.default_rng(seed).normal(size=L)); f = np.fft.rfftfreq(L, 1/SR); X *= np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/np.log(hi/lo))**2*2); o = np.fft.irfft(X, L); return o/np.abs(o).max()
def buat(D, ad):
    """ad: dict nama adegan -> (mulai, selesai)"""
    N = int(D*SR); M = np.zeros((N, 2))
    def t(x, s, g=1, p=0):
        i = int(s*SR); k = min(len(x), N-i)
        if k > 0 and i >= 0: M[i:i+k, 0] += x[:k]*g*(1-max(0, p)); M[i:i+k, 1] += x[:k]*g*(1+min(0, p))
    a = np.arange(N)/SR; t(derau(D, 150, 700, 3)*(.6+.4*np.sin(a*.7)), 0, .05); x6 = ad['s6']; x7 = ad['s7']
    chords = [(38, 45, 53), (36, 43, 52), (34, 41, 50), (33, 45, 49)]; mel = [74, 77, 76, 74, 69, None, 72, 74, 72, 70, 69, None, 67, 69, 70, 69, 65, 64, 62, None]; bt = .62; c = bt*8
    H = ad.get('_hening', []); nina = ad.get('_nina', []); senyap = lambda s, d=0: any(a-d < s < b for a, b in H+[(a, b) for a, b, _ in nina])
    for i in range(int(D/c)+1):
        if senyap(i*c+c*.5): continue
        for m in chords[i % 4]: t(pad(nf(m), c+.35), i*c, .045 if m > 40 else .09)
    k = 0; s = 0
    while s < D-3:
        if not (x6[0]-.2 < s < x7[1]) and not senyap(s, .3):  # hening saat kenangan diambil; panggung punya nyanyian sendiri
            m = mel[k % len(mel)]; ch = chords[int(s/c) % 4]
            if m and k % 1 == 0: t(kotak(nf(m+12), 2), s, .06, .3*np.sin(k))
            if k % 2 == 0: t(petik(nf(ch[(k//2) % 3]+12), 1.6), s, .1, -.25)
        s += bt; k += 1
    for i, (m, d) in enumerate([(69, .9), (72, .45), (74, .45), (77, 1.1), (76, .5), (74, .5), (72, 1.0), (74, 1.5)]):  # Runa bernyanyi
        q = x7[0]+.15+sum(z for _, z in [(69, .9), (72, .45), (74, .45), (77, 1.1), (76, .5), (74, .5), (72, 1.0), (74, 1.5)][:i])
        if q < x7[1]: t(pad(nf(m), min(d+.25, x7[1]+.6-q), 5.5, .012), q, .13, .08)
    u = np.arange(int(2.6*SR))/SR; t(np.sin(2*np.pi*(180*u+130*u**2))*(u/2.6)**2*.3+derau(2.6, 900, 5000, 5)*(u/2.6)**2*.5, x6[0], .3)
    tt = np.arange(int(.35*SR))/SR; tutup = np.sin(2*np.pi*2300*tt)*np.exp(-22*tt)*.5+np.sin(2*np.pi*190*tt)*np.exp(-30*tt); t(tutup, x6[0]+2.62, .5)
    td = np.arange(int(1.6*SR))/SR; dum = np.sin(2*np.pi*(46*td+9*(1-np.exp(-9*td))))*np.exp(-3.2*td)
    for q in (0.02, ad['s4'][0], ad['s5'][0], x6[0]+2.7, ad['s9'][0], ad['s9'][0]+(ad['s9'][1]-ad['s9'][0])*.5): t(dum, q, .5)
    for i, m in enumerate((86, 89, 93)): t(kotak(nf(m), 1.6), ad['s2'][0]+.2+.11*i, .07, .4)
    LAGU = [(69, .55), (74, 1.1), (72, .55), (69, 1.1), (67, .55), (65, 1.1), (67, .55), (69, 1.65), (65, .55), (69, 1.1), (67, .55), (64, 1.1), (65, .55), (62, 2.2)]  # nina bobo keluarga Runa
    for a0, b0, jenis in nina:
        q = a0
        for m in (38, 45): t(pad(nf(m), b0-a0+.4), a0, .09)
        for m, d in LAGU:
            if q+d*.6 > b0: break
            if jenis == 'kotak': t(kotak(nf(m+12), 2), q, .1, .2)
            else: x = pad(nf(m-(12 if jenis == 'ayah' else 0)), min(d+.2, b0+.5-q), 5.2, .008); t(x, q, .15 if jenis == 'ibu' else .17, .1); t(kotak(nf(m+12), 2), q, .025, -.2)
            q += d
    rg = np.random.default_rng(11)
    for q, jenis in ad.get('_sfx', []):
        if jenis == 'langkah': t(derau(.12, 60, 400, int(rg.integers(99)))*np.exp(-np.arange(int(.12*SR))/SR*35), q, .3)
        elif jenis == 'padam': e = np.arange(int(.4*SR))/SR; t(derau(.4, 500, 4000, int(rg.integers(99)))*np.exp(-9*e)*np.minimum(1, e*60), q, .12, float(rg.uniform(-.6, .6)))
        elif jenis == 'retak':
            for z in range(7): t(derau(.05, 1200, 9000, int(rg.integers(99)))*np.exp(-np.arange(int(.05*SR))/SR*90), q+float(rg.uniform(0, .16)), .35)
        elif jenis == 'buka':
            for i, m in enumerate((74, 77, 81, 86, 89, 93)): t(kotak(nf(m), 2.2), q+.07*i, .08, .3)
            u2 = np.arange(int(1.8*SR))/SR; t(derau(1.8, 900, 6000, 8)*(u2/1.8)**2, q, .16)
        elif jenis == 'dum': t(dum, q, .7)
        elif jenis == 'nada': t(kotak(nf(81), 2.4), q, .22)
        elif jenis == 'detik': t(kotak(1900, .12)+derau(.12, 1500, 7000, 4)*np.exp(-np.arange(int(.12*SR))/SR*70), q, .13, .2)
        elif jenis == 'kilau':
            for i, m in enumerate((93, 89, 86, 81, 77)): t(kotak(nf(m), 1.8), q+.13*i, .05, -.3)
    ir = derau(2.2, 300, 4000, 9)*np.exp(-np.arange(int(2.2*SR))/SR*2.6); n2 = N+len(ir); F = np.fft.rfft(ir, n2)
    w = np.stack([np.fft.irfft(np.fft.rfft(M[:, j], n2)*F, n2)[:N] for j in (0, 1)], 1); M += .5*w/np.abs(w).max()*np.abs(M).max()
    M *= np.minimum(1, (D-a)/1.2)[:, None]; return M/np.abs(M).max()*.8
