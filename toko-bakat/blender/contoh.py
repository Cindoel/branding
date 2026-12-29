import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dunia import *
def desa():
    reset({'col': (.022, .05, .062), 'start': 10, 'end': 75, 'max': .88}); dunia_langit((.02, .046, .058))
    box('jalan', (200, 200, .1), (0, 40, -.05), bevel=0)
    for i, (x, y, rz, w, t, lt, m) in enumerate([(-5.2, 3, 1.1, 3, 2, 2.4, .03), (5.6, 4.5, -1.1, 3.2, 2.2, 2.3, -.04), (-5.4, 10, 1.0, 3, 2.3, 2.8, -.04), (5.9, 12, -.95, 3, 1.9, 2.6, .05), (-6, 18, .8, 3.4, 2.4, 3, .03), (7, 20, -.7, 3.2, 2.2, 2.6, -.03), (-11, 25, .4, 3, 2, 3, 0), (12, 28, -.4, 3, 2, 3, 0)]): rumah((x, y, 0), rz, w, 3.4, t, lt, m)
    rumah((0, 21, 0), 0, 3.4, 3, 2.2, 2.8, .05, 1, jendela='arwah'); light('POINT', (0, 17, 1.6), 260, (.15, 1, .6), .6)
    gereja((-5, 44, 0), 1.25)
    for i in range(46): cemara((R.uniform(-34, 34), R.uniform(36, 66), 0), R.uniform(7, 13))
    pohon_mati((3.3, -1.5, 0), 7.5, 4); ball('bulan', 9, (17, 120, 48), seg=48)
    A = anak((-.25, -1.2, 0), math.pi+.05, pose=((.1, .25), (-.7, .3)))
    e = empty((.17, -.92, .5)); lilin((0, 0, 0), e, .12, .035, 14)
    light('SUN', (0, 0, 20), 1.1, (.5, .72, .9), look=(-9, -14, 0)); light('AREA', (3, -5, 5), 90, (.4, .6, .8), 4, (0, 0, .8))
    C = cam((.15, -5.6, 1.5), (.1, 10, 4.3), 30); return locals()
def rak(y, x0, x1, tinggi, z0=.4):
    for r in range(tinggi):
        z = z0+r*.72; box('kayu_m', (x1-x0, .42, .07), ((x0+x1)/2, y, z))
        x = x0+.2
        while x < x1-.15:
            if R.random() < .87: toples((x, y+R.uniform(-.06, .06), z+.035), s=R.uniform(.95, 1.4), nyala=R.random() < .8)
            x += R.uniform(.3, .4)
    for x in (x0, (x0+x1)/2, x1): box('kayu', (.13, .46, tinggi*.72+.4), (x, y+.02, z0+tinggi*.36-.1))
def toko():
    reset({'col': (.02, .03, .03), 'start': 6, 'end': 30, 'max': .6}); dunia_langit((.012, .018, .02))
    for i in range(16): box('kayu_m', (.48, 12, .08), (-3.8+i*.5, 0, -.04), bevel=.012)
    box('batu', (9, .2, 7), (0, 2.6, 3)); box('batu', (.2, 12, 7), (-3, 0, 3)); box('batu', (.2, 12, 7), (3, 0, 3))
    rak(2.2, -2.8, 2.8, 6)
    for y in (-1.4, .4, 2.0): box('kayu', (6.4, .28, .3), (0, y, 4.95))
    N = penukar((.25, .95, 0), -.12, 1.12, .2); A = anak((-.42, -1.05, 0), math.pi-.42, 'takut', ((-.5, .2), (-.5, .2)), -.18)
    for x, y, z in ((-2.3, -.2, 0), (-2.05, .1, 0), (2.2, -.1, 0), (1.95, -.45, 0), (2.45, .2, 0)): lilin((x, y, z), h=R.uniform(.25, .6), r=.07, cahaya=5)
    for i, x in enumerate((-1.9, -1.1, 1.3, 2.0)): tube('kayu', [(x, .2, 4.9), (x, .2, 3.9+.2*(i % 2))], .012); toples((x, .2, 3.55+.2*(i % 2)), s=1.2, cahaya=5)
    light('AREA', (0, 1.9, 2.4), 24, (.15, 1, .6), 4, (0, -2, 1)); light('AREA', (-2, -4, 3.6), 38, (.5, .65, .9), 2.5, (0, 0, 1.3)); light('SPOT', (-2.4, -2.4, 2.4), 60, (1, .6, .3), .4, (.1, .4, 2.6))
    C = cam((-.15, -5.1, 1.55), (.06, .5, 2.05), 34); return locals()
def runa():
    reset({'col': (.03, .055, .062), 'start': 5, 'end': 40, 'max': .92}); dunia_langit((.022, .045, .055))
    box('tanah', (90, 90, .1), (0, 20, -.05), bevel=0)
    for i in range(34): cemara((R.uniform(-15, 15), R.uniform(9, 34), 0), R.uniform(6, 11))
    pohon_mati((-2.1, 3.4, 0), 6, 3); pohon_mati((2.4, 4.6, 0), 7, 9); ball('bulan', 5.5, (-9, 80, 19), seg=48)
    A = anak((0, 0, 0), .16, 'polos', ((-.95, .02), (-.95, .02)), .02, -.05); toples((.055, -.43, .56), s=.95, cahaya=9)
    light('AREA', (-2, -3, 2.6), 62, (1, .66, .4), 1.6, (0, 0, .9)); light('AREA', (1.8, 2, 2.6), 120, (.35, .7, .9), 1.2, (0, 0, 1))
    for i in range(22): ball('arwah', R.uniform(.006, .014), (R.uniform(-1.3, 1.3), R.uniform(-.6, 3), R.uniform(.1, 2.4)), seg=8)
    C = cam((0, -3.5, 1.05), (0, 0, .93), 52, 3.25, 2.2); return locals()
def panggung():
    reset({'col': (.045, .032, .03), 'start': 7, 'end': 40, 'max': .85}); dunia_langit((.018, .03, .042))
    box('jalan', (90, 90, .1), (0, 20, -.05), bevel=0)
    for a in ((-5, 9, .7, 3, 2, 2.6, .03), (0, 12, 0, 3.4, 2.3, 2.6, -.03), (5, 9, -.7, 3, 2, 2.6, -.04)): rumah((a[0], a[1], 0), a[2], a[3], 3, a[4], a[5], a[6], 1)
    for i in range(9): box('kayu_m', (.42, 2.6, .1), (-1.75+i*.44, 3.6, .75), bevel=.015)
    box('kayu', (3.9, 2.4, .7), (0, 3.65, .35))
    A = anak((0, 3.5, .8), 0, 'nyanyi', ((-.3, 1.0), (-.3, 1.0)), -.12, s=1.05); light('SPOT', (0, .6, 4.4), 330, (1, .7, .38), .3, (0, 3.5, 1.5))
    for x in (-1.75, 1.75): box('kayu', (.1, .1, 2.6), (x, 2.5, 1.3)); lilin((x, 2.5, 2.6), h=.2, r=.07, cahaya=35)
    k = ['gaun', 'kayu_m', 'plester', 'jubah', 'gaun']; hh = ['topi', 'tudung', 'kerucut']
    for i, (x, y) in enumerate([(-1.75, 1.0), (-1.05, 1.5), (1.15, 1.45), (1.85, .9), (-1.5, -.1), (2.2, .3), (.3, 1.75)]): warga((x, y, 0), math.pi+R.uniform(-.2, .2), k[i % 5], hh[i % 3], s=1.12)
    I = warga((.5, -.25, 0), .3, 'merah', 'tudung', 'sedih', 1.22, ((-1.0, -.2), (-1.0, -.2)), .1)
    light('AREA', (-1.2, -3.4, 2.4), 48, (.55, .72, 1), 1.6, (.5, -.2, 1.3))
    for i in range(6): tube('kayu', [(-4+i*1.6, 5.4, 4.3), (-3.2+i*1.6, 5.4, 3.95), (-2.4+i*1.6, 5.4, 4.3)], .012); ball('jendela', .1, (-3.2+i*1.6, 5.4, 3.9), (1, 1, 1.3))
    C = cam((-.35, -4.5, 1.6), (.12, 1.5, 1.72), 33, 4.4, 4); return locals()
if __name__ == '__main__':
    n, pct, smp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]; globals()[n](); t = time.time(); render(out, smp, pct); print('DETIK', n, round(time.time()-t, 1))
