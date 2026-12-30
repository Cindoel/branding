"""Part 2 (c01..c17). python episode2.py SHOT OUTDIR [pct] [samples] [mulai] [langkah]; bisa dilanjutkan.
Adegan 'hantu' dirender dua kali (dengan & tanpa Runa) lalu dicampur supaya ia tembus pandang."""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episode1b import *
from episode1b import _toko2, _label
DUR = dict(c01=5.0, c02=4.25, c03=6.5, c04=6.0, c05=5.0, c06=8.5, c07=5.5, c08=6.5, c09=4.5, c09b=3.75, c10=5.0, c11=5.25, c12=3.0, c13=5.25, c14=5.5, c15=4.5, c16=4.75, c17=5.25)
HANTU = {}
def semua(b): return [b]+list(b.children_recursive)
def bahan(o): return o.data.materials[0].name if o.type in ('MESH', 'CURVE') and o.data.materials else ''
def sembunyi(b):
    for o in semua(b): o.hide_render = True
def pirang(): return mat('pirang', (.6, .36, .09), .5, var=.4, scale=14, stretch=(1, 1, .15), bump=.6)
def biru(): return mat('biru', (.05, .1, .2), .9, var=.3, scale=25, bump=.3)
def ungu(): return mat('ungu', (.27, .13, .3), .9, var=.25, scale=25, bump=.3)
def _tanpa_topi(W):
    h = SENDI[W.name]['h']
    for o in [o for o in h.children if o.type == 'MESH' and (bahan(o) == 'merah' or (bahan(o) == 'kayu' and o.location.z > .15))]: bpy.data.objects.remove(o)
    return h
def pria(loc, rz=0, mood='polos', s=1.22, pose=((.1, .2), (.1, .2)), warna='kayu_m'):
    """ayah Runa sebelum menjadi Keeper; s kecil = waktu bocah"""
    W = warga(loc, rz, warna, 'topi', mood, s, pose); h = _tanpa_topi(W)
    for i in range(-4, 5): ball('kayu', .085, (i*.06, -.25+abs(i)*.012, .22-abs(i)*.012), (.65, .6, 1.0), (0, i*-.12, 0), h)
    simpan(W); return W
def gadis(loc, rz=0, mood='polos', s=.85, pose=((.1, .2), (.1, .2)), warna=None):
    W = warga(loc, rz, warna or ungu(), 'topi', mood, s, pose); h = _tanpa_topi(W); p = pirang()
    for o in h.children:
        if o.type == 'MESH' and bahan(o) == 'kayu': o.data.materials[0] = p
    for i in range(-4, 5): ball(p, .085, (i*.062, -.25+abs(i)*.012, .225-abs(i)*.014), (.65, .6, 1.0), (0, i*-.12, 0), h)
    for sd in (-1, 1):
        for i in range(5): ball(p, .1-.008*i, (sd*(.3-.012*i), .02+.02*i, -.05-.11*i), (.8, .9, 1), par=h)
    ball(p, .3, (0, .14, -.2), (1, .6, 1.3), par=h)
    for i in range(12):
        a = i/12*2*math.pi; ball('linen' if i % 3 else 'merah', .036, (.32*math.cos(a), .04+.32*math.sin(a), .235), (1, 1, .7), par=h, seg=10)
    simpan(W); return W
def bunga(x, y, z=.0, h=.2, par=None, m='linen'):
    e = empty((x, y, z), par=par); tube('cemara', [(0, 0, 0), (.01, 0, h*.5), (0, 0, h)], .007, e)
    for i in range(5): a = i/5*2*math.pi; ball(m, .024, (.028*math.cos(a), .028*math.sin(a), h), (1, 1, .5), par=e, seg=8)
    ball('emas', .016, (0, 0, h+.012), par=e, seg=8); return e
def padang():
    """padang rumput masa kecil, senja keemasan"""
    reset({'col': (.42, .2, .075), 'start': 6, 'end': 45, 'max': .9}); dunia_langit((.36, .19, .085), .9); P('jendela')
    rp = mat('rumput', (.085, .1, .022), .95, var=.6, scale=9, bump=.9); dn = mat('daun', (.3, .11, .02), .9, var=.6, scale=7, bump=.8)
    box(rp, (90, 90, .1), (0, 20, -.05), bevel=0)
    for x, y, r in ((-9, 24, 9), (8, 27, 11), (0, 36, 13)): ball(rp, r, (x, y, 0), (1.3, 1, .32), seg=40)
    ball(mat('surya', (1, .62, .24), emit=5, fog=False), 4.2, (-7, 75, 12.5), seg=40)
    e = empty((2.3, 4.4, 0)); tube('kayu', [(0, 0, 0), (.1, 0, 1.4), (-.1, 0, 2.6), (.1, 0, 3.4)], .3, e, .14); tube('kayu', [(0, 0, 2), (-.6, -.1, 2.8), (-1.2, -.1, 3.1)], .13, e, .05)
    for i in range(26): a = R.random()*6.3; q = R.random()**.5; ball(dn, R.uniform(.35, .65), (-.2+1.7*q*math.cos(a), 1.1*q*math.sin(a), 3.6+R.uniform(-.5, .9)), (1, 1, .8), par=e, seg=12)
    for i in range(70):
        x, y = R.uniform(-3.2, 3.2), R.uniform(-1.2, 6)
        if abs(x) < .9 and y < .8: continue
        bunga(x, y, 0, R.uniform(.1, .24), m=['linen', 'merah', 'pipi'][i % 3])
    rm = mat('rumput2', (.24, .21, .045), .9, var=.3, bump=0)
    for i in range(420): x, y = R.uniform(-3, 3), R.uniform(-1.6, 5); cone(rm, .011, .001, R.uniform(.05, .13), (x, y, 0), (R.uniform(-.3, .3), R.uniform(-.3, .3), 0), seg=4)
    light('SUN', (0, 0, 20), 2.6, (1, .56, .25), look=(8, -14, 9)); light('AREA', (-1.8, -3.4, 2.6), 80, (1, .68, .42), 2, (0, 0, .9))
def serbuk(n=40):
    B = [ball('api', R.uniform(.004, .009), seg=8) for _ in range(n)]; p = [Vector((R.uniform(-1.6, 1.6), R.uniform(-1.5, 3), R.uniform(.2, 2.6))) for _ in B]
    def u(t):
        for i, o in enumerate(B): o.location = p[i]+Vector((.12*sn(t*.6+i), 0, .07*t+.05*sn(t+i)))
    return u
def jam(loc, r=.9, par=None):
    """lingkaran jam emas: bakat berjalan menembus waktu"""
    e = empty(loc, par=par); g = mat('emas_t', (1, .55, .14), emit=7)
    def ring(q, w):
        bm = bmesh.new(); n = 64; m = 6; V = [[bm.verts.new(((q+w*math.cos(b))*math.cos(a), w*math.sin(b), (q+w*math.cos(b))*math.sin(a))) for b in [j/m*2*math.pi for j in range(m)]] for a in [i/n*2*math.pi for i in range(n)]]
        for i in range(n):
            for j in range(m): bm.faces.new((V[i][j], V[(i+1) % n][j], V[(i+1) % n][(j+1) % m], V[i][(j+1) % m]))
        import dunia; dunia._obj(bm, g, par=e)
    ring(r, .016); ring(r*.84, .007)
    for i in range(12): a = i/12*2*math.pi; box(g, (.02, .015, .1 if i % 3 else .16), (r*.92*sn(a), 0, r*.92*math.cos(a)), (0, a, 0), e, 0)
    J = []
    for L, w in ((.5, .022), (.74, .013)): k = empty((0, 0, 0), par=e); box(g, (w, .012, r*L), (0, 0, r*L/2), par=k, bevel=0); J.append(k)
    return e, J, light('POINT', (0, -.3, 0), 0, (1, .6, .22), .3, par=e)
def putar(J, t, v=1): J[0].rotation_euler.y = -1.1*t*v; J[1].rotation_euler.y = -6.5*t*v
def langkah(b, t, f=7, k=.035, l=.4):
    w = t*f; b.location.z = abs(sn(w))*k; b.rotation_euler.y = .035*sn(w); j = SENDI[b.name]; j['l'].rotation_euler.x = l*sn(w); j['r'].rotation_euler.x = -l*sn(w)
def retak():
    """Keeper dengan topeng yang sudah pecah (memakai b17); u0(t) dipanggil dengan t>4.4"""
    ada = set(bpy.data.objects); u0 = b17(); N = next(bpy.data.objects[n] for n in SENDI if 'l' not in SENDI[n]); s = bpy.context.scene
    H = [o for o in bpy.data.objects if o.type == 'EMPTY' and o.parent is None and o.name not in SENDI and any(bahan(c) == 'jubah' for c in o.children)]
    def u(t):
        u0(t)
        for o in H: o.location.z = -30
    return u, N, SENDI[N.name]['h'], s.camera

def c01():
    u0, N, h, C = retak(); C.data.lens = 60
    def u(t):
        u0(4.45+t*.75); g = ease(t/4.6); h.rotation_euler = (.15+.05*sn(t*.9), .1, .04*sn(t*1.4)); arah(C, (.34-.2*g, -1.75-1.5*g, 2.55-.1*g), (.27-.02*g, .5, 2.72)); C.data.dof.focus_distance = 1.75+1.4*g
    return u
def _runa_toples(z=.36, s=1.6):
    L = _toko2('nyanyi', ((-.95, .02), (-.95, .02)), False); A, N, C = L['A'], L['N'], L['C']; N.location.y = 60; A.location = (0, -.5, 0); T = toples((0, -1.0, z), s=s, cahaya=2.5); T.rotation_euler.z = 0; e = _label(0, -1.215, 'The\nKeeper', 0, s=.95); e.location.z = z+.14
    for o in T.children:
        if bahan(o) in ('kayu_m', 'emas', 'arwah', 'arwah_j'): o.hide_render = True
    light('AREA', (-1.8, -3, 2.4), 48, (1, .64, .38), 1.2, (0, -.5, .9)); light('AREA', (1.7, -1.6, 1.8), 14, (.2, 1, .65), 1, (0, -.5, 1)); return A, C, SENDI[A.name]
def c02():
    A, C, j = _runa_toples(); C.data.lens = 46
    def u(t):
        napas(A, t, 3); g = ease(t/1); j['h'].rotation_euler = (.12-.3*g, .05*sn(t*1.6), .06*sn(t)); bicara(A, t, (.4, 1.6), (2.7, 3.7)); kedip(A, t, (.3, 2.3, 3.9)); arah(C, (.35-.05*t, -3.9+.13*t, 1.25), (0, -.5, .93)); C.data.dof.focus_distance = 3.05-.13*t
    return u
def c03():
    padang(); sb = serbuk(); B = pria((-.48, .1, 0), .45, 'polos', .84, ((.3, -.1), (.1, .2)), biru()); G = gadis((.46, .2, 0), -.35); C = cam((0, -4, 1.1), (0, .2, .95), 42, 3.8, 3)
    j, k = SENDI[B.name], SENDI[G.name]; f = bunga(0, -.06, -.5, .22, j['r'], 'merah'); D = DUR['c03']
    def u(t):
        sb(t); napas(B, t, 2); napas(G, t+1, 1.7); l = ease((t-.8)/.6)-ease((t-3.9)/.35); m = ease((t-3.6)/.5)-ease((t-5.6)/.6)
        j['h'].rotation_euler = (.05+.22*ease((t-3.9)/.35), 0, -.35+.95*l-.45*ease((t-3.9)/.35)); k['h'].rotation_euler = (-.18+.15*m, .05*sn(t), .35-.95*m); k['r'].rotation_euler.x = .1*sn(t*1.5)
        j['r'].rotation_euler = (-.75+.65*ease((t-3.8)/.4), -.05, 0); kedip(B, t, (1.0, 3.95, 5.1)); kedip(G, t, (2.2, 4.8)); arah(C, (-.25+.07*t, -4.4+.13*t, 1.15), (0, .2, .93)); C.data.dof.focus_distance = 4.5-.13*t
    return u
def c04():
    padang(); sb = serbuk(); C = cam((0, -4, 1.4), (0, .2, 1.2), 40, 3.6, 2.6)
    e = empty((-.78, 2.9, 0)); n = 26
    for i in range(n+1): a = math.pi*i/n; x, z = .95*math.cos(a), 1.5+.75*sn(a); ball(['linen', 'merah', 'cemara'][i % 3], R.uniform(.08, .13), (x, R.uniform(-.05, .05), z), par=e, seg=10)
    for sd in (-1, 1): box('kayu', (.07, .07, 1.5), (sd*.95, 0, .75), par=e); [ball(['linen', 'cemara'][i % 2], .08, (sd*.95, -.03, .2+.21*i), par=e, seg=10) for i in range(6)]
    G = gadis((-1.2, 2.8, 0), .95, s=1.12, warna='linen', pose=((-.7, 0), (-.7, 0))); W = warga((-.4, 2.8, 0), -.95, 'jubah', 'topi', 'polos', 1.22, ((-.7, 0), (-.7, 0)))
    B = pria((.12, -.1, 0), .1, 'sedih', 1.22); I = warga((2.4, .15, 0), -.45, 'merah', 'tudung', 'polos', 1.16); simpan(W, I); j, k = SENDI[B.name], SENDI[I.name]
    def u(t):
        sb(t); napas(B, t, 1.8); napas(G, t); napas(W, t+1); g = ease((t-1.9)/1.1); napas(I, t); I.location = (2.4-1.78*g, .1, 0); w = ease((t-1.9)/.2)-ease((t-2.9)/.2); I.location.z = abs(sn(t*8))*.03*w
        q = ease((t-3.9)/.7); j['h'].rotation_euler = (.12, .04*sn(t), -.55*(1-ease((t-.7)/.6))+.45*ease((t-2.7)/.4)*(1-q)-.4*q); k['h'].rotation_euler = (.02+.22*ease((t-4.3)/.6), 0, -.35*g); kedip(B, t, (1.0, 2.7, 4.0)); kedip(I, t, (3.3, 4.7)); B.location.x = .38-.66*g
        arah(C, (.1, -4.5+.12*t, 1.5), (-.02+.05*g, .3, 1.28)); C.data.dof.focus_distance = 6.6-2.4*ease((t-.7)/.8)-.1*t
    return u
def c05():
    u0 = b16(); C = bpy.context.scene.camera; W = next(bpy.data.objects[n] for n in SENDI); j = SENDI[W.name]; D = DUR['c05']; Q = [o for o in bpy.data.objects if o.type == 'EMPTY' and o.parent is None and o != W][0]; W.location = (-.45, .62, 0)
    def u(t):
        u0(3+t); g = ease((t-1.7)/.7); w = ease((t-2.4)/.4); x = max(0, t-2.5); W.rotation_euler = (0, 0, .5-1.75*g); W.location = (-.45-.33*x, .62-.1*x, 0)
        if w: langkah(W, t, 6)
        else: j['l'].rotation_euler.x = -.75*(1-g); j['r'].rotation_euler.x = -.75*(1-g)
        j['h'].rotation_euler = (.24-.1*g, 0, .22-.3*g+.9*(ease((t-3.6)/.4)-ease((t-4.5)/.3))); kedip(W, t, (1.2, 1.75, 4.5)); arah(C, (.05, -4.3+.1*t, 1.55), (.02, .3, 1.05)); C.data.dof.focus_distance = 4.4-.1*t; bpy.context.scene.view_settings.exposure = .8
    return u
def c06():
    L = _toko2(dinding=False); C = L['C']; L['A'].location.y = -60; L['N'].location.y = 60; D = DUR['c06']
    for o in bpy.data.objects:
        if bahan(o) in ('arwah', 'arwah_j') and o.matrix_world.translation.y < 20: o.hide_render = True
        if o.type == 'LIGHT' and o.parent and any(bahan(c) == 'arwah' for c in o.parent.children): o.data.energy = 0
    B = pria((-.05, -.35, 0), .05, 'polos', 1.22, ((-.95, .02), (-.95, .02))); j = SENDI[B.name]; T = toples((-.05, -.98, .64), s=1.25); g_ = mat('emas_t', (1, .55, .14), emit=7)
    for o in T.children:
        if bahan(o) in ('arwah', 'arwah_j'): o.hide_render = False; o.data.materials.clear(); o.data.materials.append(g_)
    lt = light('POINT', (-.05, -1.15, .95), 14, (1, .6, .22), .15); e, J, lj = jam((-.05, .35, 1.45), .86); e2, J2, _ = jam((0, 0, .13), .075, T); K = toples((.62, -1.1, .55), s=1.15); inti = [o for o in K.children if bahan(o) in ('arwah', 'arwah_j')]; lk = light('POINT', (.62, -1.3, .75), 0, (.2, 1, .65), .1)
    B_ = [ball('arwah', .010+.012*(i % 4)/3, seg=10) for i in range(48)]; light('AREA', (-1.9, -3.2, 2.5), 40, (1, .64, .38), 1.2, (0, -.4, 1.2)); C.data.lens = 38
    def u(t):
        napas(B, t, 2); g = ease((t-3.2)/.8); f = ease((t-5.1)/.6); e.scale = (max(.001, g),)*3; putar(J, max(0, t-3.2), .8); lj.data.energy = 60*g*(1-.5*f); T.rotation_euler.z = t*.5; T.location.z = .64+.012*sn(t*3); lt.data.energy = 14+3*sn(t*7)
        j['h'].rotation_euler = (.22-.36*g+.1*f, .04*sn(t*1.3), .05*sn(t)-.12*f); kedip(B, t, (1.4, 3.1, 5.3, 5.4)); n = 0
        for i, b in enumerate(B_):
            q = ((t-5.2)*.8+i/48) % 1; on = 5.2+i*.012 < t < 7.6; p = lerp((.12, -.55, 1.55), (.62, -1.1, .95), q); a = q*9+i*2.1; r = .15*sn(math.pi*q); b.location = p+Vector((r*math.cos(a), -.1*sn(math.pi*q), r*sn(a))); b.scale = ((1-.4*q) if on else 0,)*3
        h = ease((t-5.9)/1.4); K.scale = (1.15*max(.001, ease((t-4.6)/.5)),)*3; lk.data.energy = 12*h
        for o in inti: o.scale = (h,)*3
        arah(C, (.12, -4.7+.12*t, 1.5), (.1, .0, 1.22)); C.data.dof.focus_distance = 4.2-.12*t
    return u
def c07():
    padang(); sb = serbuk(); C = cam((0, -4, 1.3), (0, .2, 1.1), 38, 4, 4); e, J, lj = jam((-.75, 1.9, 1.05), 1.0); M = pria((-.75, 1.7, 0), .2, 'polos', 1.22); B = pria((.52, -.1, 0), -.25, 'takut', .84, ((-.6, .0), (-.6, .0)), biru()); f = bunga(.0, -.42, .42, .22, B, 'merah'); j, k = SENDI[M.name], SENDI[B.name]
    def u(t):
        sb(t); g = ease(t/.5); z = 1-ease((t-2.0)/.8); e.scale = (max(.001, g*z),)*3; putar(J, t); lj.data.energy = 70*g*z; q = ease((t-.5)/2.1); napas(M, t, 1.8); M.scale = [v*ease((t-.25)/.35)+1e-4 for v in M.scale]; M.location = (-.75+.33*q, 1.7-1.55*q, 0); M.rotation_euler = (0, 0, .2+.55*q)
        if .5 < t < 2.6: langkah(M, t, 6.5)
        napas(B, t, 2.2); d = ease((t-2.5)/.4); k['h'].rotation_euler = (.3-.52*d, 0, -.15-.4*d); B.rotation_euler.z = -.25-.3*d; j['h'].rotation_euler = (.05+.22*ease((t-2.4)/.5), 0, .1*sn(t)); kedip(M, t, (2.6, 4.4)); kedip(B, t, (1.1, 2.5, 4.0, 4.1))
        arah(C, (.15-.03*t, -4.75+.16*t, 1.3), (0, .2, 1.08)); C.data.dof.focus_distance = 5-.2*t
    return u
def c08():
    padang(); sb = serbuk(); C = cam((0, -4, 1.3), (0, .2, 1.1), 44, 3.6, 3.2); M = pria((-.52, .12, 0), 1.0, 'polos', 1.22, ((-.5, .1), (-.5, .1))); B = pria((.26, -.05, 0), -.1, 'polos', .84, ((-.6, .0), (-.6, .0)), biru()); G = gadis((2.75, 1.0, 0), .5); f = bunga(0, -.06, -.5, .22, SENDI[B.name]['r'], 'merah'); j, k, l = SENDI[M.name], SENDI[B.name], SENDI[G.name]
    def u(t):
        sb(t); g = ease(t/.8); q = ease((t-3.75)/1.75); napas(M, t, 1.6); napas(B, t, 2.4); napas(G, t); M.rotation_euler = (.0, .2*g*(1-q), 1.0); j['h'].rotation_euler = (.3*g-.2*q, .1*g*(1-q), .1*g+.04*sn(t*6)*(1-q)); k['h'].rotation_euler = (-.08+.12*sn(t*.8)*(1-q), 0, -.35*g+.35*ease((t-2.6)/.5)+.4*ease((t-3.1)/.4)*(1-q)); kedip(B, t, (.6, 1.9, 2.7)); kedip(M, t, (1.4, 3.4)); kedip(G, t, (4.2, 5.7))
        x = .26+1.85*q; B.location = (x, -.05+.95*q, 0); B.rotation_euler = (0, 0, -.1+1.1*ease((t-3.5)/.35)); r = ease((t-5.4)/.4); k['r'].rotation_euler = (-.6-.75*r, -.05, 0)
        if 3.75 < t < 5.4: B.location.z = abs(sn(t*11))*.06; k['l'].rotation_euler.x = .8*sn(t*11)
        l['h'].rotation_euler = (-.05, .05*sn(t), 0.3-.65*ease((t-4.7)/.5)); G.rotation_euler.z = .5-.75*ease((t-4.7)/.6); c = ease((t-3.7)/1.6); arah(C, (-.05+2.25*c, -3.6-.2*c+.05*t, 1.2), (-.08+2.45*c, .1+.5*c, 1.05-.1*c)); C.data.dof.focus_distance = 3.7+.8*c
    return u
def c09():
    L = contoh.desa(); L['A'].location.y = -80; L['e'].location.y = -80; C = L['C']; M = pria((-.2, -.6, 0), math.pi, 'polos', 1.22); j = SENDI[M.name]; light('AREA', (-2.6, -2.2, 2.6), 45, (1, .6, .3), 1, (-.2, 0, 1.3))
    def u(t):
        w = ease((t-.0)/.2); s = 1.4; d = .5*min(t, s)+.5*max(0, t-3.1); jln = t < s or t > 3.1; napas(M, t); M.location = (-.2, -.6+d, 0); M.rotation_euler = (0, 0, math.pi)
        if jln: langkah(M, t, 7)
        g = ease((t-1.4)/.5)-ease((t-2.9)/.4); M.rotation_euler.z = math.pi-.45*g; j['h'].rotation_euler = (0, .06*g*sn(t*2), -.95*g); kedip(M, t, (1.9, 2.6)); arah(C, (.25, -5.3+.35*t, 1.6), (.0, 8, 3.5-.12*t))
    return u
def c09b():
    L = _toko2(dinding=False); C, N = L['C'], L['N']; L['A'].location.y = -60; h = SENDI[N.name]['h']; N.location.y = 60; h.parent = None; h.rotation_euler = (0, 0, 0); h.scale = (1.28,)*3; B = pria((0, .2, 0), 0, 'polos', 1.3, warna='jubah'); j = SENDI[B.name]
    for i in range(22): a = i/22*2*math.pi; cone('jubah', .1, .005, .42, (.24*math.cos(a), .24*math.sin(a), .86), (0, 2.2+.15*(i % 3), a), B, seg=6)
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if bahan(o) in ('arwah', 'arwah_j') and o.parent and not (o.parent == h) and abs(o.matrix_world.translation.y-2.2) < .5: o.hide_render = True
    K = toples((.74, 2.0, 1.9), s=1.25, cahaya=10)
    light('AREA', (-1.5, -3, 2.6), 48, (1, .64, .38), 1, (0, .2, 1.5)); C.data.lens = 44; hood = [o for o in h.children if bahan(o) == 'jubah'][0]; hood.scale = (1.06, 1.06, 1.06)
    def u(t):
        napas(B, t, 1.3, .006); g = ease((t-.35)/1.9); j['h'].rotation_euler = (-.1*(1-g)+.06, 0, .02*sn(t)); j['h'].scale = (1-.22*ease((t-1.5)/.6),)*3; kedip(B, t, (.3, 1.2, 1.3)); h.location = (0, .2-.32*0-.08-.25*(1-g), 1.5+1.55*(1-g)); h.rotation_euler = (.1+.12*ease((t-2.4)/.6), 0, .03*sn(t)*(1-g)); arah(C, (0, -4.0+.22*t, 1.7), (0, .2, 1.72)); C.data.dof.focus_distance = 3.9-.22*t; bpy.context.scene.view_settings.exposure = .5-7*ease((t-3.3)/.4)
    return u
def _berdua(kn=0):
    u0, N, h, C = retak(); N.location = (.78, .1, kn); N.rotation_euler.z = -.72; A = anak((-.62, -.75, 0), 1.05, 'nyanyi', ((-.4, .2), (-.4, .2))); simpan(A); C.data.lens = 33; C.data.dof.aperture_fstop = 5; light('AREA', (-1.8, -3.4, 2.2), 46, (1, .64, .38), 1.2, (0, -.4, 1.4)); return u0, N, h, C, A, SENDI[A.name]
def c10():
    u0, N, h, C, A, j = _berdua()
    def u(t):
        u0(6+t); napas(A, t, 2.4); g = ease((t-2.7)/.6); h.rotation_euler = (.3+.12*g, .05*sn(t), .1+.55*g); j['h'].rotation_euler = (-.24+.3*ease((t-3.4)/.6), 0, .1+.04*sn(t)); bicara(A, t, (.3, 1.8)); kedip(A, t, (.2, 2.1, 3.5)); arah(C, (-.24+.03*t, -4.8+.1*t, 1.6), (.06, -.1, 1.62)); C.data.dof.focus_distance = 4.4-.13*t
    return u
def c11():
    A, C, j = _runa_toples(.44); C.data.lens = 58
    def u(t):
        napas(A, t, 3); j['h'].rotation_euler = (.28*(1-ease((t-.1)/.5))-.16, .05*sn(t*1.4), .05*sn(t*2)); bicara(A, t, (.3, 2.1), (2.4, 4.5)); kedip(A, t, (.4, 2.2, 3.4, 4.8)); arah(C, (-.3+.03*t, -3.85+.09*t, 1.2), (0, -.5, 1.02)); C.data.dof.focus_distance = 3.05-.09*t
    return u
def c12():
    u0, N, h, C = retak(); C.data.lens = 62
    def u(t):
        u0(4.05+t*.7); g = ease((t-.8)/1.4); h.rotation_euler = (.16+.22*g, .1+.06*g, -.04); arah(C, (.2, -2.75+.1*t, 2.45), (.31, .5, 2.70-.05*g)); C.data.dof.focus_distance = 2.65-.1*t
    return u
def gelap():
    """semua toples di rak sudah padam (sesudah c14)"""
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if bahan(o) in ('arwah', 'arwah_j') and o.parent and o.matrix_world.translation.y > .1 and o.matrix_world.translation.z < 6 and o.parent.name not in ada_kepala(): o.hide_render = True
        if o.type == 'LIGHT' and o.parent and any(bahan(c) == 'arwah' for c in o.parent.children): o.data.energy = 0
def ada_kepala(): return {v['h'].name for v in SENDI.values()} | set(SENDI)
def _kabut(A, n=46):
    B = [ball('arwah', R.uniform(.005, .012), seg=8) for _ in range(n)]; p = [(R.uniform(-.38, .38), R.uniform(-.35, .1), R.uniform(.1, 1.4), R.random()) for _ in B]
    def u(t, k):
        for i, o in enumerate(B): f = (t*.45+p[i][3]) % 1; o.location = A.location+Vector((p[i][0]+.1*sn(t+i), p[i][1], p[i][2]+.7*f)); o.scale = ((1-f)*min(1, f*6)*(1 if i/n < k else 0),)*3
    return u
def c13():
    L = _toko2('nyanyi', ((-1.25, .05), (-1.25, .05)), False); A, N, C = L['A'], L['N'], L['C']; N.location.y = 60; A.location = (0, -.6, 0); j = SENDI[A.name]; j['mulut'].scale = (1, 1, .2); kb = _kabut(A); C.data.lens = 50; light('AREA', (-1.8, -3, 2.4), 48, (1, .64, .38), 1.2, (0, -.5, .9)); light('AREA', (1.7, -1.6, 1.8), 16, (.2, 1, .65), 1, (0, -.5, 1))
    HANTU.update(o=semua(j['l'])+semua(j['r']), a=lambda t: .64*ease((t-1.7)/1.8)+.05*sn(t*9)*ease((t-1.7)/1))
    def u(t):
        napas(A, t, 3); g = ease(t/.9); q = ease((t-2.2)/.5); j['l'].rotation_euler = (-.4-.95*g, .1, .5*g); j['r'].rotation_euler = (-.4-.95*g, -.1, -.5*g); j['h'].rotation_euler = (.05+.26*g, .05*sn(t*1.4), .28*ease((t-1)/.5)-.5*ease((t-2.6)/.6)); j['mulut'].scale = (1, 1, .2+.55*q); kedip(A, t, (.8, 2.3, 2.4, 4.4)); kb(t, .7*ease((t-1.5)/1.5))
        arah(C, (.0, -3.6+.12*t, 1.3), (0, -.5, .98)); C.data.dof.focus_distance = 2.7-.12*t
    return u
def c14():
    L = _toko2('nyanyi', ((-.4, .2), (-.4, .2)), False); A, N, C = L['A'], L['N'], L['C']; N.location.y = 60; A.location = (.75, -.2, 0); A.rotation_euler.z = -.55; j = SENDI[A.name]; j['mulut'].scale = (1, 1, .3); bpy.context.view_layer.update(); D = DUR['c14']; Z = []
    for o in bpy.data.objects:
        if bahan(o) in ('arwah', 'arwah_j') and o.parent and not o.hide_render and o.matrix_world.translation.y < 20: x = o.matrix_world.translation; Z.append((o, .7+(x.x+2.8)/5.6*3.7+.12*sn(x.x*31+x.z*17)))
    Lm = [(o, o.data.energy, .7+(o.matrix_world.translation.x+2.8)/5.6*3.7) for o in bpy.data.objects if o.type == 'LIGHT' and o.parent and any(bahan(c) == 'arwah' for c in o.parent.children)]
    gr = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.parent is None and o.data.type == 'AREA' and o.data.color[0] < .3]; ge = [o.data.energy for o in gr]; light('AREA', (-1.2, -3.4, 2.4), 60, (1, .64, .38), 1.2, (.7, -.2, .9)); kb = _kabut(A); HANTU.update(o=semua(A), a=lambda t: .45*ease((t-4.2)/.8)); C.data.lens = 34
    def u(t):
        for o, w in Z: k = 1-ease((t-w)/.25)+(.9 if 0 < t-w < .09 else 0); o.scale = (max(k, 0),)*3
        for o, e, w in Lm: o.data.energy = e*(1-ease((t-w)/.3))
        for o, e in zip(gr, ge): o.data.energy = e*(1-.75*ease((t-.7)/3.7))
        napas(A, t, 3.4); g = ease((t-1)/.6); j['h'].rotation_euler = (-.12*g, .03*sn(t*5), -.55*g+.95*ease((t-4.1)/.5)); A.rotation_euler.z = -.55+.45*ease((t-4.1)/.5); kedip(A, t, (.9, 2.6, 4.2, 4.3)); j['mulut'].scale = (1, 1, .3+.5*ease((t-4.2)/.3)); kb(t, .7*ease((t-4.1)/.8))
        q = ease(t/4.6); arah(C, (-.55+.95*q, -4.9+.75*q, 1.5), (-.45+1.0*q, .6, 1.5-.25*q)); C.data.dof.focus_distance = 5.4-1.4*q
    return u
def c15():
    u0, N, h, C, A, j = _berdua(-.62); A.location = (-.6, -.75, 0); gelap(); kb = _kabut(A); HANTU.update(o=semua(A), a=lambda t: .3+.2*ease(t/3.5)+.08*sn(t*5)); j['mulut'].scale = (1, 1, .25); C.data.lens = 38
    for o in semua(N):
        if bahan(o) in ('arwah', 'arwah_j', 'kaca', 'kayu_m', 'emas') and o.parent != N and o.parent != h: o.hide_render = True
    light('AREA', (1.6, -2.6, 2.6), 26, (.25, 1, .7), 1, (.5, 0, 1.6))
    def u(t):
        u0(6+t); g = ease(t/1.2); N.rotation_euler.x = .06+.08*g; N.location.x = .78-.1*g; h.rotation_euler = (.2+.1*g, .04*sn(t*6)*g, .15); napas(A, t, 3); j['h'].rotation_euler = (-.12, 0, .12+.04*sn(t*2)); kedip(A, t, (1.1, 3.0, 3.1)); kb(t, .85)
        arah(C, (-.25, -4.8+.12*t, 1.35), (0, -.1, 1.25)); C.data.dof.focus_distance = 4.4-.16*t
    return u
def c16():
    L = contoh.runa(); L['A'].location.y = -80; C = L['C']
    for o in bpy.data.objects:
        if o.type == 'EMPTY' and o.parent is None and o != L['A']: o.location.y = -80
        if o.type == 'LIGHT' and o.data.type == 'AREA': o.data.energy *= .25
    N = penukar((0, -.9, 0), math.pi, .68, .1, False); simpan(N); h = SENDI[N.name]['h']; G = gadis((-1.28, 1.1, 0), .3, 'polos', 1.12, ((-.7, .1), (.1, .2))); A = anak((1.25, 1.1, 0), -.3, 'takut', ((-.5, .1), (.1, .2)), s=1.25); simpan(A); j, k = SENDI[A.name], SENDI[G.name]
    for i in range(40): a = R.random()*6.3; q = R.random()**.5; bunga(-1.35+1.0*q*math.cos(a), 1.5+.9*q*sn(a), 0, R.uniform(.08, .2), m=['linen', 'merah', 'pipi'][i % 3])
    s1 = light('SPOT', (-1.7, -1.4, 3.6), 420, (1, .6, .26), .3, (-1.28, 1.1, .8)); s2 = light('SPOT', (1.7, -1.4, 3.6), 330, (.25, 1, .68), .3, (1.25, 1.1, .8)); light('AREA', (0, .9, 3.7), 110, (.4, .7, .95), 1.2, (0, -.9, 1.6)); kb = _kabut(A); HANTU.update(o=semua(A), a=lambda t: .4+.25*ease(t/4)+.12*sn(t*4)); C.data.lens = 36; C.data.dof.aperture_fstop = 7
    def u(t):
        napas(N, t, 1.2, .008); napas(A, t, 3); napas(G, t); h.rotation_euler = (.12, 0, .42*ease((t-.4)/.8)-.85*ease((t-2.2)/.9)); j['h'].rotation_euler = (-.12, .04*sn(t), .0); k['h'].rotation_euler = (-.1, .05*sn(t*1.2), 0); k['l'].rotation_euler.x = -.7+.1*sn(t*2); kedip(A, t, (1.6, 3.6)); kedip(G, t, (.9, 2.9)); kb(t, .9); s1.data.energy = 420*(1-.55*ease((t-2.4)/1))
        arah(C, (0, -6.2+.18*t, 1.75), (0, 1, 1.3)); C.data.dof.focus_distance = 7.6-.18*t
    return u
def c17():
    L = _toko2('nyanyi', ((-.4, .2), (-.4, .2)), False); A, N, C = L['A'], L['N'], L['C']; N.location.y = 60; A.location = (0, -.6, 0); j = SENDI[A.name]; gelap(); kb = _kabut(A, 80); C.data.lens = 54; light('AREA', (-1.8, -3, 2.4), 48, (1, .64, .38), 1.2, (0, -.5, .9)); light('AREA', (1.7, -1.6, 1.8), 22, (.2, 1, .65), 1, (0, -.5, 1))
    HANTU.update(o=semua(A), a=lambda t: min(.84, .38+.12*sn(t*3.5)*(1-ease((t-3.2)/1))+.12*ease(t/3)+.45*ease((t-3.6)/1.3)))
    def u(t):
        napas(A, t, 3); g = ease((t-.4)/1.2); j['r'].rotation_euler = (-.4-.95*g, .1, 0); j['h'].rotation_euler = (-.14, .05*sn(t*1.3), .05*sn(t)); bicara(A, t, (.7, 1.3), (1.7, 3.4)); kedip(A, t, (.5, 1.5, 3.7)); kb(t, 1); arah(C, (.05, -3.9+.2*t, 1.15), (0, -.6, .98)); C.data.dof.focus_distance = 3.2-.2*t
    return u
def campur(p, q, a):
    from PIL import Image; import numpy as np
    x, y = (np.asarray(Image.open(f).convert('RGB'), 'f4')/255 for f in (p, q)); d = np.abs(x-y).max(2, keepdims=True); m = np.clip(d*4, 0, 1); z = x*(1-a)+y*a; z = z+m*a*(1-a)*np.array([.02, .22, .15], 'f4'); Image.fromarray((z.clip(0, 1)*255).astype('u1')).save(p)
if __name__ == '__main__':
    n, out = sys.argv[1:3]; pct, smp, mul, lang = [int(x) for x in (sys.argv[3:7]+['50', '8', '0', '1'][len(sys.argv)-3:])]
    os.makedirs(out, exist_ok=True); u = globals()[n](); atur_render(smp, pct); s = bpy.context.scene; s.render.use_persistent_data = True; s.cycles.use_animated_seed = False
    for f in range(mul, round(DUR[n]*FPS), lang):
        p = os.path.join(out, f'{n}_{f:04d}.png')
        if os.path.exists(p): continue
        t0 = time.time(); u(f/FPS); bpy.context.view_layer.update(); s.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); a = max(0, min(1, HANTU['a'](f/FPS))) if HANTU else 0
        if a > .01:
            for o in HANTU['o']: o.hide_render = True
            s.render.filepath = p+'.b.tmp.png'; bpy.ops.render.render(write_still=True); campur(p+'.tmp.png', p+'.b.tmp.png', a); os.remove(p+'.b.tmp.png')
            for o in HANTU['o']: o.hide_render = False
        os.rename(p+'.tmp.png', p); print('DETIK', n, f, round(time.time()-t0, 1), flush=True)
