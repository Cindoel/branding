"""Adegan tambahan Part 1 versi panjang (b04..b17). python episode1b.py SHOT OUTDIR [pct] [samples] [mulai] [langkah]; bisa dilanjutkan."""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episode1 import *
from episode1 import _toko
DUR = dict(b04=9.0, b10=9.5, b11=2.8, b11b=4.6, b12=6.2, b13=7.2, b14=5.6, b15=3.2, b16=7.5, b17=6.0)
def bicara(b, t, *rentang, diam=.2):
    m = diam+(.6*abs(sn(t*9)) if any(a < t < z for a, z in rentang) else 0); SENDI[b.name]['mulut'].scale = (1, 1, m)
def kursi(x, y, rz):
    e = empty((x, y, 0), rz)
    for a in (-.22, .22):
        for c in (-.2, .2): box('kayu_m', (.06, .06, .5 if c < 0 else 1.25), (a, c, .25 if c < 0 else .625), par=e, bevel=.01)
    box('kayu_m', (.54, .5, .06), (0, 0, .5), par=e, bevel=.015)
    for z in (.8, 1.0, 1.18): box('kayu_m', (.44, .04, .09), (0, .2, z), par=e, bevel=.012)
    return e
def kamar(hangat=True):
    reset({'col': (.03, .02, .014), 'start': 7, 'end': 30, 'max': .4}); dunia_langit((.014, .016, .02))
    for i in range(18): box('kayu_m', (.46, 9, .08), (-4+i*.48, 0, -.04), bevel=.012)
    for x, w in ((-2.55, 3.9), (2.55, 3.9)): box('plester', (w, .15, 4.6), (x, 2.4, 2.3))
    box('plester', (1.3, .15, 1.2), (0, 2.4, .6)); box('plester', (1.3, .15, 2.1), (0, 2.4, 3.55))
    for x in (-3.4, -1.9, -.7, .7, 1.9, 3.4): box('kayu', (.16, .2, 4.6), (x, 2.33, 2.3))
    for z in (1.15, 2.55, 3.6): box('kayu', (8, .2, .15), (0, 2.31, z))
    for d in (0,): box('kayu', (.05, .08, 1.4), (d, 2.36, 1.85), bevel=0); box('kayu', (1.3, .08, .05), (0, 2.36, 1.85), bevel=0)
    for i in range(12): cemara((R.uniform(-5, 5), R.uniform(9, 17), 0), R.uniform(4, 6))
    ball('bulan', 1.1, (.0, 30, 6.9), seg=40)
def b04():
    kamar(); box('kayu_m', (1.0, .95, .08), (0, .55, .78)); [box('kayu', (.09, .09, .76), (x, y, .38)) for x in (-.42, .42) for y in (.2, .9)]
    A = anak((-.8, .2, .1), .95, 'polos', ((-.7, .1), (-.7, .1)), .1, s=.98); I = warga((.84, .45, 0), -.85, 'merah', 'tudung', 'polos', 1.15, ((-.9, -.1), (-.9, -.1))); simpan(A, I)
    kursi(0, 1.35, 0); lilin((0, .5, .82), h=.2, r=.05, cahaya=30); lilin((.16, .66, .82), h=.12, r=.04)
    for x in (-.3, .34): lathe('kayu', [(.05, 0), (.14, .05), (.16, .09)], (x, .3, .82), seg=20); ball('lilin', .1, (x, .3, .88), (1, 1, .4))
    light('AREA', (-2.6, -2.6, 2.6), 62, (1, .55, .28), 1.6, (0, .5, .9)); light('AREA', (0, 2.2, 2.6), 22, (.45, .7, 1), 1.2, (0, 0, .8)); C = cam((0, -4, 1.7), (0, .6, 1.05), 38, 4.4, 4)
    api = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'POINT'][0]
    def u(t):
        g = ease((t-2.6)/3.6); napas(A, t); napas(I, t+1, 1.3); SENDI[A.name]['h'].rotation_euler = (.1*(1-g), 0, .1-.0*g+1.05*g*0+.05*sn(t)); SENDI[I.name]['h'].rotation_euler = (.12+.12*g, 0, -.1-.35*g*0); kedip(A, t, (1.1, 3.2, 5.8)); kedip(I, t, (1.8, 4.4, 4.5, 7))
        api.data.energy = 30+4*sn(t*11)+3*sn(t*17); arah(C, (0, -4.6+2.2*g+.05*t, 1.7-.1*g), (0, .7+.5*g, 1.05+.02*g)); C.data.dof.focus_distance = 5.2-1.5*g
    return u
def b10():
    L = contoh.panggung(); A, I, C = L['A'], L['I'], L['C']; D = DUR['b10']
    for n in SENDI:
        if n not in (A.name, I.name): bpy.data.objects[n].location.x *= 1.7; bpy.data.objects[n].location.y += .5
    A.location = (-.95, -.3, 0); A.scale = (1.12,)*3; A.rotation_euler.z = .55; I.location = (.72, -.1, 0); I.rotation_euler.z = -.45; simpan(A, I); j = SENDI[A.name]; k = SENDI[I.name]; j['mulut'].scale = (1, 1, .2)
    light('AREA', (-1.6, -2.8, 2.3), 62, (1, .68, .42), 1.4, (0, -.3, 1.1)); C.data.lens = 50
    j['l'].rotation_euler = (-.3, .1, 0); j['r'].rotation_euler = (-.3, -.1, 0); k['l'].rotation_euler = (-1.1, .45, 0); k['r'].rotation_euler = (-1.1, -.45, 0)
    def u(t):
        g = ease((t-D*.50)/1.3); napas(I, t, 1.8, .012); napas(A, t, 3); I.rotation_euler.y = .055*sn(t*1.9); k['h'].rotation_euler = (.12, .1*sn(t*1.9), .1); kedip(I, t, (.8, 2.1, 2.2, 2.3, 2.4, 4.4))
        j['h'].rotation_euler = (.02, .06*sn(t*1.9)*ease((D*.82-t)/.5)-.2*ease((t-D*.82)/.6), .15); kedip(A, t, (3, D*.62, D*.78, D*.79)); x = .62-1.5*g
        arah(C, (x*.62, -3.35-.1*sn(g*3.1), 1.35), (x, -.2, 1.2)); C.data.dof.focus_distance = 3.2
    return u
def b11():
    L = contoh.runa(); L['A'].location.y = 300; C = L['C']; A = anak((0, 0, 0), 0, 'takut'); simpan(A); j = SENDI[A.name]
    for o in list(bpy.data.objects):
        if o.type == 'EMPTY' and o.parent is None and o not in (A, L['A']): o.location.z = -9
    for y in range(9):
        for sd in (-1, 1): cemara((sd*R.uniform(1.5, 2.6), 5.5-y*1.5+R.uniform(-.3, .3), 0), R.uniform(4, 6.5))
    A.rotation_euler.z = 0; light('AREA', (0, -8, 3), 70, (.5, .75, 1), 2, (0, 0, 1)); ku = light('AREA', (-1, -3, 2), 45, (1, .66, .4), 1, (0, 0, 1))
    def u(t):
        w = t*13; y = 3.2-2.1*t; A.location = (.1*sn(t*2), y, abs(sn(w))*.09); A.rotation_euler = (.13, .07*sn(w), .06*sn(w)); j['h'].rotation_euler = (-.12, -.05*sn(w), .04*sn(w)); j['l'].rotation_euler = (1.0*sn(w), .35, 0); j['r'].rotation_euler = (-1.0*sn(w), -.35, 0); kedip(A, t, (.9, 2.2))
        ku.location = (-1.2, y-2.6, 2.1); arah(ku, ku.location, (0, y, 1)); arah(C, (.25+.03*sn(w*.5), y-3.8, .95+.03*sn(w)), (.05, y, .98)); C.data.dof.focus_distance = 3.5
    return u
def _toko2(mood='nyanyi', pose=((-.4, .2), (-.4, .2)), dinding=True):
    L = contoh.toko(); A0, N = L['A'], L['N']; A0.location.y = -40
    if dinding: box('batu', (9, .2, 7), (0, -5.2, 3)); contoh.rak(-4.8, -2.8, 2.8, 6)
    A = anak((0, 0, 0), 0, mood, pose); L['A'] = A; simpan(A, N); return L
def b11b():
    L = _toko2(); A, N, C = L['A'], L['N'], L['C']; N.location = (.62, 1.5, 0); A.location = (-.2, -.9, 0); A.rotation_euler.z = math.pi-.1; C.data.lens = 40; j = SENDI[A.name]
    light('AREA', (.9, .9, 2.0), 85, (1, .68, .44), 1, (-.2, -.9, 1)); light('AREA', (0, -4.2, 2.6), 30, (.15, 1, .6), 3, (0, 0, 1)); N.rotation_euler.z = 0
    def u(t):
        napas(A, t, 6, .02); napas(N, t, 1.1, .008); g = ease((t-1.7)/.6); j['h'].rotation_euler = (-.2-.05*g, .04*sn(t*4), .05*sn(t*2)); bicara(A, t, (.35, 1.4), (1.9, 4.0)); kedip(A, t, (.2, 1.6, 3.1)); j['l'].rotation_euler = (-.4-.8*g, .15, 0); j['r'].rotation_euler = (-.4-.8*g, -.15, 0)
        arah(C, (-.75+.05*t, 1.95-.1*t, 1.75), (-.17, -.9, 1.08)); C.data.dof.focus_distance = 2.85-.1*t
    return u
def b12():
    L = _toko(); N, C = L['N'], L['C']; D = DUR['b12']; L['A'].location.y = -30; C.data.lens = 46; h = SENDI[N.name]['h']; light('AREA', (-1.4, -2.4, 2.2), 24, (1, .62, .35), 1, (.2, .5, 2.7))
    ap = [o for o in h.children if o.type == 'MESH' and o.data.materials[0].name == 'api']; R.shuffle(ap); lp = [o for o in h.children if o.type == 'LIGHT'][0]; hij = light('AREA', (1.2, -1.6, 1.2), 0, (.2, 1, .65), .8, (.25, .5, 2.6))
    def u(t):
        g = ease(t/D); napas(N, t, 1.1, .008); h.rotation_euler = (.12+.2*g, -.16*ease((t-1)/1.2)+.2*ease((t-D*.6)/1), .05*sn(t)); N.rotation_euler.x = .05+.1*g; n = 0
        for i, a in enumerate(ap): on = t < D*.36+i*D*.52/len(ap); n += on; k = (1+.15*sn(t*13+i)) if on else 0; a.scale = (k,)*3
        f = n/len(ap); lp.data.energy = 28*f; hij.data.energy = 26*(1-f); arah(C, (.0, -3.7+1.0*g, 2.15), (.26, .6, 2.78-.05*g))
    return u
def _label(x, y, isi, m, rz=0, s=1):
    e = empty((x, y, .17), s=s, rot=(0, .05 if m else -.09, rz)); box('linen' if m else 'tulang', (.3, .012, .15), par=e, bevel=.004); tulis('kayu', isi, .068, (0, -.012, 0), e); return e
def b13():
    reset({'col': (.012, .02, .02), 'start': 3, 'end': 9, 'max': .7}); dunia_langit((.01, .014, .016)); D = DUR['b13']; box('batu', (8, .1, 6), (0, 1.5, 0)); box('kayu_m', (8, 1.8, .08), (0, .6, -.04))
    M = toples((-.3, .0, 0), s=1.95, cahaya=5); K = toples((.28, .72, 0), s=2.1, cahaya=2.2); _label(-.3, -.255, 'MOTHER', 1); _label(.28, .445, 'The\nKeeper', 0, s=1.05)
    for x, y in ((-1.25, .2), (-.95, .8), (1.35, .3), (1.05, .95), (-1.8, .6), (1.9, .7)): toples((x, y, 0), s=1.6, nyala=x < 0)
    for i in range(7): tube('linen', [(.0, .5, .62-.03*i), (.28, .42, .5-.035*i), (.62, .5, .6-.03*i)], .0016)
    for i in range(4): tube('linen', [(.1+.1*i, .47, .64-.02*i), (.12+.1*i, .43, .5), (.16+.1*i, .45, .36)], .0013)
    for i in range(70): ball('plester', R.uniform(.004, .012), (.28+R.uniform(-.35, .35), .55+R.uniform(-.25, .25), .003), (1, 1, .5), seg=8)
    db = [ball('lilin', R.uniform(.002, .0045), (R.uniform(-.5, .9), R.uniform(-.4, .6), R.uniform(.05, .7)), seg=6) for _ in range(40)]; pp = [o.location.copy() for o in db]
    light('AREA', (-.7, -2, 1.3), 13, (1, .7, .45), .8, (0, 0, .2)); ob = light('AREA', (.9, -.5, .9), 4, (1, .7, .45), .4, (.28, .5, .25)); C = cam((-.3, -1.7, .35), (-.3, 0, .24), 50, 1.5, 2.2)
    def u(t):
        g = ease((t-D*.08)/(D*.42)); arah(C, (-.32+.62*g, -1.85+.75*g+.02*t, .37+.03*g), (-.3+.58*g, .72*g, .25)); C.data.dof.focus_distance = 1.6+.05*g; ob.data.energy = 5*g; K.rotation_euler.z = t*.2; M.rotation_euler.z = t*.35
        for i, o in enumerate(db): o.location = pp[i]+Vector((.02*sn(t*.5+i), 0, .03*sn(t*.4+i*2)))
    return u
def b14():
    L = _toko2(dinding=False); A, N, C = L['A'], L['N'], L['C']; D = DUR['b14']; A.location = (-.62, -.75, 0); A.rotation_euler.z = 1.05; N.location = (.78, .1, 0); N.rotation_euler.z = -.72; j = SENDI[A.name]; h = SENDI[N.name]['h']; C.data.lens = 33
    light('AREA', (-1.8, -3.4, 2.2), 40, (1, .64, .38), 1.2, (0, -.4, 1.4))
    def u(t):
        napas(A, t); napas(N, t, 1.1, .008); j['h'].rotation_euler = (-.24, 0, .1+.04*sn(t)); bicara(A, t, (.2, 1.4)); kedip(A, t, (1.7, 4.2)); g = ease((t-D*.36)/1.2); h.rotation_euler = (.12+.2*g, .12*sn(t*1.2)*g+.16*g, -.2+.35*g); N.rotation_euler.x = .03+.03*g
        arah(C, (-.2+.03*t, -5.0+.12*t, 1.6), (.02, -.1, 1.66)); C.data.dof.focus_distance = 4.6-.12*t; C.data.dof.aperture_fstop = 5
    return u
def b15():
    L = _toko2('nyanyi', ((-.95, .02), (-.95, .02)), False); A, N, C = L['A'], L['N'], L['C']; N.location.y = 60; D = DUR['b15']; A.location = (0, -.5, 0); j = SENDI[A.name]; T = toples((0, -1.0, .36), s=1.6, cahaya=6); T.rotation_euler.z = 0; e = _label(0, -1.215, 'The\nKeeper', 0, s=.95); e.location.z = .5
    tut = [o for o in T.children if o.type == 'MESH' and o.data.materials[0].name in ('kayu_m', 'emas')]; z0 = [o.location.z for o in tut]; ln = [o for o in T.children if o.type == 'LIGHT'][0]; j['mulut'].scale = (1, 1, .2); C.data.lens = 50
    light('AREA', (-1.8, -3, 2.4), 42, (1, .64, .38), 1.2, (0, -.5, .9)); B = [ball('arwah', .008+.004*(i % 4), seg=8) for i in range(40)]; s = bpy.context.scene
    def u(t):
        g = ease((t-D*.42)/.5); napas(A, t, 3); j['h'].rotation_euler = (.2-.16*g, .05*sn(t*2), 0); kedip(A, t, (.5,)); j['mulut'].scale = (1, 1, .2+.45*g)
        for o, z in zip(tut, z0): o.location = (.42*g, -.02*g, z+.05*ease((t-D*.3)/.4)-.12*g); o.rotation_euler.y = .9*g
        for i, b in enumerate(B): f = ((t-D*.42)*.6+i/40) % 1; k = 1 if t > D*.42+i*.01 else 0; b.location = (.3*f*sn(i*2.4+t*3), -1.0+.2*f*math.cos(i*1.7), .85+1.2*f); b.scale = (k*(1-.6*f),)*3
        ln.data.energy = 6+90*g; arah(C, (.1, -3.7+.2*t, 1.05), (0, -.5, .95)); C.data.dof.focus_distance = 2.8-.2*t; s.view_settings.exposure = .5+6*ease((t-D+.55)/.5)
    return u
def b16():
    kamar(); D = DUR['b16']; P('jendela'); light('AREA', (-2.4, -2.2, 2.4), 95, (1, .6, .26), 1.6, (0, .3, .9)); light('AREA', (1.8, 1.9, 2.4), 60, (1, .75, .4), 1, (0, .3, 1)); light('AREA', (0, -3.4, 2.4), 22, (1, .75, .5), 2, (0, 0, .9))
    W = warga((-.52, .62, 0), .5, 'kayu_m', 'topi', 'polos', 1.22, ((-.8, .1), (-.8, .1))); h = SENDI[W.name]['h']; hl = {o for o in h.children if o.type == 'MESH' and (o.data.materials[0].name == 'merah' or (o.data.materials[0].name == 'kayu' and o.location.z > .15))}
    for o in hl: bpy.data.objects.remove(o)
    for i in range(-4, 5): ball('kayu', .085, (i*.06, -.25+abs(i)*.012, .22-abs(i)*.012), (.65, .6, 1.0), (0, i*-.12, 0), h)
    simpan(W); Q = empty((.5, -.05, .0)); bu = [box('kayu_m', (.95, .06, .34), (0, y, .5), (x, 0, 0), Q, .02) for y, x in ((-.3, -.18), (.3, .18))]
    box('kayu_m', (.06, .66, .5), (-.47, 0, .55), par=Q, bevel=.02); box('kayu_m', (.06, .66, .8), (.47, 0, .68), par=Q, bevel=.02); box('kayu_m', (.95, .55, .05), (0, 0, .36), par=Q)
    for x in (-.4, .4): tube('kayu', [(x, -.45, .16), (x, -.2, .05), (x, .2, .05), (x, .45, .16)], .035, Q); box('kayu', (.05, .4, .25), (x, 0, .22), par=Q)
    ball('linen', .3, (-.08, 0, .62), (1.25, .85, .5), par=Q); b = empty((.2, -.06, .8), par=Q, rot=(-.35, -.25, -.35), s=.62); box('kulit', (.6, .56, .56), par=b, bevel=.17); ball('rambut', .345, (0, .085, .075), (1.02, .92, .92), par=b)
    for i in range(-4, 5): ball('rambut', .08, (i*.062, -.262+abs(i)*.012, .235-abs(i)*.012), (.62, .6, .9), (0, i*-.1, 0), b)
    wajah(b, 'polos'); mt, _ = _muka_(b); ball('linen', .1, (0, -.24, -.3), (2.4, 1, .8), par=b)
    B = [ball('api', R.uniform(.003, .008), seg=8) for _ in range(46)]; pp = [Vector((R.uniform(-1.4, 1.4), R.uniform(-1.4, 1.6), R.uniform(.2, 2.3))) for _ in B]; C = cam((0, -4, 1.5), (0, .3, 1.0), 39, 3.8, 2.8); s = bpy.context.scene
    def u(t):
        napas(W, t, 1.8); Q.rotation_euler.x = .1*sn(t*1.9); h.rotation_euler = (.24+.03*sn(t*1.9), .09*sn(t*1.9), .22); kedip(W, t, (1.2, 3.4, 5.6)); SENDI[W.name]['r'].rotation_euler.x = -.8-.12*sn(t*1.9)
        g = ease((t-D*.5)/2)
        for i, e in enumerate(mt): e.scale = (1, 1, .12+.88*ease((t-D*.62)/.5))
        for i, o in enumerate(B): o.location = pp[i]+Vector((.1*sn(t*.6+i), 0, .06*t+.05*sn(t+i)))
        arah(C, (-.05+.12*g, -4.0+.55*g+.03*t, 1.55+.1*g), (.16+.1*g, .3, 1.08-.03*g)); C.data.dof.focus_distance = 4.2-.7*g; s.view_settings.exposure = .9+4*(1-ease(t/.5))
    return u
def _muka_(h): import dunia; return dunia._muka[h.name]
def b17():
    L = _toko(); N, C = L['N'], L['C']; D = DUR['b17']; L['A'].location.y = -30; C.data.lens = 58; h = SENDI[N.name]['h']; light('AREA', (-1.2, -2.2, 2.6), 26, (1, .66, .4), .9, (.2, .5, 2.7))
    for o in h.children:
        if o.type == 'MESH' and o.data.materials[0].name == 'api': o.scale = (0, 0, 0)
        if o.type == 'LIGHT': o.data.energy = 9
    hij = light('AREA', (1.1, -1.7, 2.2), 16, (.2, 1, .65), .8, (.25, .5, 2.6))
    mata = [o for o in h.children if o.type == 'MESH' and o.data.materials[0].name in ('hitam', 'arwah') and o.location.x > .09 and o.location.z > 0]; dk = [o for o in mata if o.data.materials[0].name == 'arwah'][0]
    alis = [o for o in h.children if o.type == 'CURVE' and o.data.materials[0].name == 'topeng' and o.data.splines[0].points[0].co.x > 0][0]; luka = [o for o in h.children if o.type == 'CURVE' and o.data.materials[0].name == 'merah' and o.data.splines[0].points[0].co.x > 0][0]
    pusat = (.125, .055); rr = random.Random(5); tepi = [(pusat[0]+(.125+rr.uniform(-.022, .028))*math.cos(a), pusat[1]+(.165+rr.uniform(-.03, .03))*math.sin(a)) for a in [i/13*2*math.pi for i in range(13)]]
    def muka(x, z, k):
        tt = z/.43; q = 1 if tt > 0 else 1+.55*tt; v = 1-tt*tt-(x/(.27*q))**2; return -.2*math.sqrt(max(v, 0))-.17-.05*max(0, -tt)-k
    def keping(m, k, tebal=0):
        bm = bmesh.new(); rg = []
        for f in (.0, .35, .7, 1):
            rg.append([bm.verts.new((x, muka(x, z, k), z)) for x, z in [(pusat[0]+(a-pusat[0])*f, pusat[1]+(c-pusat[1])*f) for a, c in tepi]] if f else [bm.verts.new((pusat[0], muka(*pusat, k), pusat[1]))])
        for i in range(13): bm.faces.new((rg[0][0], rg[1][i], rg[1][(i+1) % 13]))
        for a, c in zip(rg[1:], rg[2:]):
            for i in range(13): bm.faces.new((a[i], c[i], c[(i+1) % 13], a[(i+1) % 13]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return _obj_(bm, m, h)
    kul = keping('kulit2', .004); pec = keping('topeng', .010); pec.modifiers.new('s', 'SOLIDIFY').thickness = .02
    ret = tube('hitam', [(x, muka(x, z, .006), z) for x, z in tepi+tepi[:1]], .006, h)
    rk = [tube('hitam', [(x, muka(x, z, .003), z) for x, z in P_], .0045, h, .001) for P_ in ([(.05, .17), (.0, .23), (.02, .3), (-.04, .37)], [(.04, -.05), (-.02, -.1), (-.01, -.17), (-.06, -.22)], [(.02, .08), (-.05, .1), (-.09, .15), (-.16, .16)])]
    put = ball('putih', .02, (.1, -.385, .085), par=h, seg=12); al2 = tube('kayu', [(.05, -.385, .185), (.12, -.375, .2), (.2, -.32, .165)], .012, h); air = ball(mat('air', (.35, .65, .8), .05, var=0, bump=0), .022, (.125, -.375, -.03), (1, .6, 1.7), par=h)
    H = empty((0, 0, 0)); tube('jubah', [(.75, -.6, -.9), (.62, -.45, -.45), (.5, -.35, -.2)], .12, H, .14); tube('topeng', [(.5, -.35, -.2), (.4, -.3, -.02)], .04, H, .032); ball('topeng', .06, (.38, -.29, .03), (1, .6, 1.2), par=H)
    for f in range(4): tube('topeng', [(.36-.02*f, -.29, .05+.03*f), (.29-.02*f, -.31, .08+.045*f), (.22-.015*f, -.3, .07+.05*f)], .015, H, .008)
    tp = D*.60
    def u(t):
        napas(N, t, 2.2, .01); g = ease(t/(D*.3)); q = max(0, t-tp); pecah = t >= tp; h.rotation_euler = (.2-.05*ease((t-tp)/1), .12*ease((t-tp)/1.2), .03*sn(t*2)+(.02*sn(t*40) if D*.38 < t < tp else 0)); N.rotation_euler.x = .06
        w = h.matrix_world if t else h.matrix_world; dn = ease((t-D*.42)/.7); H.location = (.17, .42, 2.55-1.1*(1-g)-.9*dn); 
        for i, r in enumerate(rk): r.scale = (1, 1, 1) if t > D*(.34+.07*i) else (0, 0, 0)
        ret.scale = (1, 1, 1) if t > D*.5 else (0, 0, 0); kul.scale = (1, 1, 1) if pecah else (0, 0, 0)
        for o in (alis, luka): o.location = (0, -.6*q, -5*q*q); o.scale = (1, 1, 1) if q < .5 else (0, 0, 0)
        pec.location = (.25*q, -.7*q, -5*q*q); pec.rotation_euler = (0, 0, 0); pec.scale = (1, 1, 1) if .0 <= q < .6 and t > D*.5 else (0, 0, 0)
        dk.scale = (0, 0, 0) if pecah else (1, 1, 1); a = 1 if pecah else 0; k = .12 if any(abs(t-z) < .07 for z in (tp+.5, tp+.6)) else 1; put.scale = (a, a, a*k); al2.scale = (a, a, a); m = ease((t-tp-.9)/.5); air.scale = (m, m, m); air.location.z = -.03-.12*ease((t-tp-1.2)/1.4)
        for o in mata:
            if o != dk: o.scale = (.8, 1, 1.35*k) if pecah else (1, 1, 1)
        hij.data.energy = 16; arah(C, (.12, -3.3+.75*ease(t/D), 2.4), (.28, .5, 2.72)); C.data.dof.focus_distance = 3.15-.75*ease(t/D)
    return u
def _obj_(bm, m, par): import dunia; return dunia._obj(bm, m, par=par)
if __name__ == '__main__':
    n, out = sys.argv[1:3]; pct, smp, mul, lang = [int(x) for x in (sys.argv[3:7]+['50', '8', '0', '1'][len(sys.argv)-3:])]
    os.makedirs(out, exist_ok=True); u = globals()[n](); atur_render(smp, pct); s = bpy.context.scene; s.render.use_persistent_data = True; s.cycles.use_animated_seed = False
    for f in range(mul, round(DUR[n]*FPS), lang):
        p = os.path.join(out, f'{n}_{f:04d}.png')
        if os.path.exists(p): continue
        t0 = time.time(); u(f/FPS); bpy.context.view_layer.update(); s.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png', p); print('DETIK', n, f, round(time.time()-t0, 1), flush=True)
