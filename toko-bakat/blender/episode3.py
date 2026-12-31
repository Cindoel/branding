"""Part 3 / tamat (d01..d18). python episode3.py SHOT OUTDIR [pct] [samples] [mulai] [langkah]; bisa dilanjutkan."""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episode2 import *
from episode2 import _kabut, _toko2, _label
import episode2
DUR = dict(d01=3.0, d02=4.5, d03=5.0, d04=3.0, d05=6.0, d06=5.5, d07=6.5, d08=5.75, d09=5.0, d10=4.5, d11=7.25, d12=5.0, d13=4.0, d14=5.0, d15=5.5, d16=5.25, d17=3.5, d18=7.5)
def jam_emas(loc, s=1.25):
    """toples bakat waktu (roda emas berputar)"""
    T = toples(loc, s=s); g = mat('emas_t', (1, .55, .14), emit=7)
    for o in T.children:
        if bahan(o) in ('arwah', 'arwah_j'): o.data.materials.clear(); o.data.materials.append(g)
    e2, J2, _ = jam((0, 0, .13), .075, T); lt = light('POINT', (0, -.2, .3), 10, (1, .6, .22), .15, par=T); T.rotation_euler.z = 0; return T, lt
def kosongkan():
    """malam pertama: semua toples toko masih kosong"""
    for o in bpy.data.objects:
        if bahan(o) in ('arwah', 'arwah_j') and o.matrix_world.translation.y < 20: o.hide_render = True
        if o.type == 'LIGHT' and o.parent and any(bahan(c) == 'arwah' for c in o.parent.children): o.data.energy = 0
def tua(loc, rz=0, s=1.2, pose=((.1, .2), (.1, .2)), warna='kayu_m'):
    """sang ayah di usia tua: rambut, alis, dan janggut putih"""
    W = pria(loc, rz, 'polos', s, pose, warna); h = SENDI[W.name]['h']; u = mat('uban', (.62, .59, .53), .7, var=.25, scale=14, stretch=(1, 1, .15), bump=.6)
    for o in h.children:
        if bahan(o) == 'kayu': o.data.materials[0] = u
    for i in range(-4, 5): ball(u, .085, (i*.055, -.225+abs(i)*.014, -.285+abs(i)*.022-.05*(i % 2)), (.75, .6, 1.35), (0, i*.1, 0), h)
    for sd in (-1, 1): ball(u, .05, (sd*.055, -.315, -.115), (1.35, .5, .55), (0, sd*.3, 0), h); tube('kulit2', [(sd*.27, -.262, .07), (sd*.23, -.285, .05)], .005, h)
    return W
def topeng_lepas(nyala=0):
    """toko + topeng Keeper yang retak, lepas dari badannya. Hasil: h (empty topeng), kamera, bagian mata"""
    u0, N, h, C = retak(); u0(8); h.parent = None; N.location.y = 60; b = {}
    for o in list(h.children):
        m = bahan(o)
        if m == 'kulit2': b['kul'] = o
        elif m == 'putih': b['put'] = o
        elif m == 'air': o.hide_render = True
        elif m == 'jubah': b['hood'] = o
        elif m == 'kayu' and o.type == 'CURVE': b['alis'] = o
        elif o.type == 'LIGHT': b['lp'] = o; o.data.energy = 0
    b['api'] = [o for o in h.children if bahan(o) == 'api']
    for o in b['api']: o.scale = (0, 0, 0)
    return h, C, b
def mata_runa(b, on):
    """lubang topeng: kosong hitam, atau memperlihatkan mata pemakainya"""
    b['kul'].data.materials[0] = P('kulit' if on else 'hitam')
    for k in ('put', 'alis'): b[k].hide_render = not on
def rebah(h, loc=(0, 0, 0), rz=.25): h.scale = (.95,)*3; h.location = (loc[0], loc[1], loc[2]+.27); h.rotation_euler = (-1.0, .1, rz)
def kain(x, y):
    for i in range(9): a = i/9*6.28; ball('jubah', .3, (x+.42*math.cos(a), y+.12+.3*sn(a), .02), (1.2, 1, .28+.12*(i % 3)), (0, 0, a), seg=16)
def rak_nyala(t0, lama):
    """toples di rak menyala satu per satu dari kiri ke kanan"""
    bpy.context.view_layer.update(); Z, Lm = [], []
    for o in bpy.data.objects:
        x = o.matrix_world.translation
        if bahan(o) in ('arwah', 'arwah_j') and o.parent and not o.hide_render and -5 < x.y < 20 and x.y > .1 and o.parent.name not in ada_kepala() and x.z < 6: Z.append((o, t0+(x.x+2.8)/5.6*lama+.12*sn(x.x*31+x.z*17)))
        if o.type == 'LIGHT' and o.parent and any(bahan(c) == 'arwah' for c in o.parent.children): Lm.append((o, o.data.energy, t0+(x.x+2.8)/5.6*lama))
    gr = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.parent is None and o.data.type == 'AREA' and o.data.color[0] < .3]
    def u(t):
        for o, w in Z: o.scale = (ease((t-w)/.2)+(.9 if 0 < t-w < .1 else 0),)*3
        for o, e, w in Lm: o.data.energy = e*ease((t-w)/.3)
        for o, e in gr: o.data.energy = e*(.25+.75*ease((t-t0)/lama))
    return u
def pakai(A, h, dy=-.05, s=.98):
    """topeng menempel di kepala Runa"""
    k = SENDI[A.name]['h']; k.scale = (.84,)*3; h.parent = A; h.matrix_parent_inverse.identity(); h.scale = (s,)*3; h.location = (0, dy, 1.17); h.rotation_euler = (.08, 0, 0)
def jubah_runa(A):
    lathe('jubah', [(.5, .02), (.43, .25), (.33, .55), (.27, .74), (.2, .86), (.12, .9)], (0, .02, 0), par=A, seg=66, fold=.09, nf=11)
    for i in range(20): a = i/20*2*math.pi; cone('jubah', .07, .004, .3, (.17*math.cos(a), .17*math.sin(a), .9), (0, 2.2+.15*(i % 3), a), A, seg=6)
    ball('emas', .035, (0, -.29, .8), (1, .5, 1), par=A)
def meja(y=-.55, z=.92, x=0, w=2.7, d=.62):
    box('kayu_m', (w, d, .09), (x, y, z), bevel=.02); box('kayu', (w-.2, d-.12, z-.05), (x, y, (z-.05)/2), bevel=.02)
    for i in range(6): box('kayu_m', (.05, .04, z-.12), (x-w/2+.25+i*(w-.5)/5, y-d/2+.04, (z-.12)/2), bevel=.01)
def dinding_pintu(y=1.0):
    """sisi pintu masuk toko: menutup rak, pintu terbuka ke malam"""
    for sd in (-1, 1): box('batu', (2.45, .2, 6), (sd*1.88, y, 3)); box('kayu', (.16, .3, 2.5), (sd*.7, y-.02, 1.25))
    box('batu', (1.4, .2, 3.6), (0, y, 4.25)); box('kayu', (1.6, .32, .2), (0, y-.02, 2.5)); box(mat('malam', (.05, .14, .19), emit=1.2), (2.7, .04, 3.4), (0, y+.88, 1.6), bevel=0); ball('bulan', .19, (.36, y+.84, 2.25), (1, .1, 1))
    p = empty((-.62, y-.12, 0)); box('kayu_m', (1.2, .08, 2.36), (.6, 0, 1.2), par=p, bevel=.02)
    for z in (.5, 1.2, 1.9): box('kayu', (1.1, .03, .1), (.6, -.05, z), par=p)
    ball('emas', .045, (1.08, -.09, 1.15), par=p); return p
def hangat(x=-1.8, e=46, ke=(0, -.4, 1.3)): return light('AREA', (x, -3.2, 2.5), e, (1, .64, .38), 1.2, ke)

def d01():
    u0 = c17(); C = bpy.context.scene.camera; A = bpy.data.objects[[n for n in SENDI if 'mulut' in SENDI[n] and abs(bpy.data.objects[n].location.x) < .01 and bpy.data.objects[n].location.y > -2][-1]]; C.data.lens = 66
    HANTU['a'] = lambda t: .52+.1*sn(t*3.5)
    def u(t):
        u0(1.7+t); bicara(A, t, (.35, 2.6)); kedip(A, t, (.2, 1.6, 2.9)); arah(C, (-.12, -3.6+.12*t, 1.0), (0, -.6, 1.02)); C.data.dof.focus_distance = 2.7-.12*t
    return u
def d02():
    u0, N, h, C = retak(); gelap(); C.data.lens = 60; ar = [o for o in h.children if bahan(o) == 'air'][0]; ar.hide_render = True; D = DUR['d02']
    def u(t):
        u0(6.5+t*.5); g = ease(t/1.2); q = ease((t-D*.62)/.7); h.rotation_euler = (.42-.0*g-.3*q, .14*(1-q), -.16+.2*q); arah(C, (.12+.03*t, -3.15+.17*t, 2.4), (.28, .5, 2.68)); C.data.dof.focus_distance = 3.0-.17*t
    return u
def _buka(L=44):
    h, C, b = topeng_lepas(); gelap(); B = pria((0, .2, 0), 0, 'polos', 1.3, warna='jubah')
    for i in range(22): a = i/22*2*math.pi; cone('jubah', .1, .005, .42, (.24*math.cos(a), .24*math.sin(a), .86), (0, 2.2+.15*(i % 3), a), B, seg=6)
    hangat(-1.5, 48, (0, .2, 1.5)); C.data.lens = L; h.scale = (1.28,)*3; return h, C, b, B
def d03():
    h, C, b, B = _buka(); j = SENDI[B.name]; D = DUR['d03']; b['hood'].scale = (1.06,)*3
    def u(t):
        g = ease((t-.55)/1.5); on = t < .6; mata_runa(b, on); b['kul'].data.materials[0] = P('kulit2' if on else 'hitam'); napas(B, t, 1.3, .006); a = ease(t/.5)*(1-ease((t-2.0)/.6)); j['l'].rotation_euler = (-2.65*a+.1*(1-a), -.75*a, 0); j['r'].rotation_euler = (-2.65*a+.1*(1-a), .75*a, 0)
        j['h'].scale = (.78+.22*ease((t-.8)/.5),)*3; j['h'].rotation_euler = (.12-.1*g+.14*ease((t-2.6)/.6)-.16*ease((t-D+.9)/.5), 0, .1*sn(t*1.2)*g); kedip(B, t, (1.9, 2.0, 3.4)); h.location = (0, .12-.3*g, 1.5+2.4*g); h.rotation_euler = (.1-.25*g, 0, .03*sn(t*3)*g)
        arah(C, (.12, -4.05+.2*t, 1.68), (0, .2, 1.74)); C.data.dof.focus_distance = 3.95-.2*t
    return u
def d04():
    h, C, b = topeng_lepas(); mata_runa(b, False); b['hood'].hide_render = True; gelap(); kain(0, .1); C.data.lens = 40; hangat(-1.8, 40, (0, 0, .4)); light('AREA', (1.7, -1.6, 1.4), 16, (.2, 1, .65), 1, (0, 0, .3)); M = pria((.42, 1.0, 0), math.pi, 'polos', 1.3); jatuh = .75
    def u(t):
        x = min(1, t/jatuh); q = max(0, t-jatuh); rebah(h, (-.12, -.25, 0), .3); z = 2.6*(1-x*x)+.22*abs(sn(min(q, .7)/.35*math.pi))*math.exp(-3*q)*(q > 0); h.location.z += z; h.rotation_euler.x = -1.0+1.4*(1-x)-.2*sn(min(q, .7)*9)*math.exp(-4*q); h.rotation_euler.z = .3+.9*(1-x)
        w = max(0, t-1.0); M.location = (.42+.05*w, 1.0+.42*w, 0); M.rotation_euler = (0, 0, math.pi)
        if w: langkah(M, t, 7)
        arah(C, (.1, -3.3+.1*t, .95), (.03, .2, .62)); C.data.dof.focus_distance = 3.1-.1*t
    return u
def d05():
    h, C, b = topeng_lepas(); mata_runa(b, False); b['hood'].hide_render = True; gelap(); kain(1.12, .1); rebah(h, (1.08, -.15, 0), -.4); h.scale = (.8,)*3; e, J, lj = jam((.18, 1.62, 1.2), 1.12); D = DUR['d05']
    ds = ball(mat('gerbang', (1, .36, .06), emit=1.1), 1.0, (0, .04, 0), (1, .02, 1), par=e, seg=40); lj.location.y = -.5; M = pria((.18, -.35, 0), math.pi, 'polos', 1.22); A = anak((-.62, -1.35, 0), math.pi-.55, 'nyanyi', ((-1.1, .1), (-.5, .1))); simpan(A); j = SENDI[A.name]; hangat(-1.8, 30, (-.3, -1, 1)); C.data.lens = 34; kb = _kabut(A, 60)
    HANTU.update(o=semua(A), a=lambda t: .28+.14*ease(t/D)+.06*sn(t*4))
    def u(t):
        g = ease((t-.3)/.8); z = 1-ease((t-D+.95)/.6); e.scale = (max(.001, g*z),)*3; putar(J, t, 1.2); lj.data.energy = 150*g*z; w = max(0, t-1.2); s = 1-ease((t-4.0)/.75); d = min(1.75, .62*w); M.location = (.18, -.35+d, 0); M.rotation_euler = (0, 0, math.pi); napas(M, t)
        if 1.2 < t < 4.1: langkah(M, t, 6.5)
        M.scale = [v*s+1e-4 for v in M.scale]; M.location.z += .9*(1-s); napas(A, t, 3); j['h'].rotation_euler = (-.16, .04*sn(t), .1); j['r'].rotation_euler.x = -.5-.85*ease((t-1.6)/.6)*(1-ease((t-4.8)/.6)); kb(t, .9)
        arah(C, (.1, -5.0+.14*t, 1.6), (.02, .3, 1.25)); C.data.dof.focus_distance = 5.2-.1*t; C.data.dof.aperture_fstop = 5
    return u
def d06():
    h, C, b = topeng_lepas(); mata_runa(b, False); b['hood'].hide_render = True; gelap(); kain(.72, .35); rebah(h, (.72, .1, 0), -.35); h.scale = (.8,)*3; A = anak((-.2, -.7, 0), .1, 'takut', ((-.4, .2), (-.4, .2))); simpan(A); j = SENDI[A.name]; hangat(-1.8, 44, (-.2, -.7, .9)); light('AREA', (1.7, -1.8, 1.8), 18, (.2, 1, .65), 1, (0, -.6, .9)); C.data.lens = 44; kb = _kabut(A, 90)
    HANTU.update(o=semua(A), a=lambda t: min(.88, .5+.06*sn(t*3.5)+sum(.115*ease((t-w)/.35) for w in d06.kata)))
    def u(t):
        q = ease((t-d06.kata[0]+.2)/.5)-ease((t-d06.kata[1])/.5); napas(A, t, 3); j['l'].rotation_euler = (-.4-.95*q, .1, .4*q); j['r'].rotation_euler = (-.4-.95*q, -.1, -.4*q); j['h'].rotation_euler = (.0+.26*q-.18*ease((t-d06.kata[1])/.6), .05*sn(t), .3*(ease((t-d06.kata[1])/.5)-ease((t-d06.kata[2])/.5))); kedip(A, t, (.9, 2.9, 4.4)); kb(t, 1)
        arah(C, (.2-.03*t, -4.3+.1*t, 1.3), (.08, -.4, .88)); C.data.dof.focus_distance = 3.6-.1*t; C.data.dof.aperture_fstop = 4
    return u
d06.kata = (1.75, 2.8, 3.85)
def d07():
    kamar(); box('kayu_m', (1.0, .95, .08), (0, .55, .78)); [box('kayu', (.09, .09, .76), (x, y, .38)) for x in (-.42, .42) for y in (.2, .9)]; D = DUR['d07']
    I = warga((.62, .75, 0), -.75, 'merah', 'tudung', 'polos', 1.15, ((-1.15, -.05), (-1.0, .05))); simpan(I); j = SENDI[I.name]; kursi(-.72, .75, 1.25); lilin((-.12, .72, .82), h=.2, r=.05, cahaya=30)
    e = empty((.1, .3, .82)); lathe('kayu', [(.05, 0), (.14, .05), (.16, .09)], par=e, seg=20); ball('lilin', .1, (0, 0, .06), (1, 1, .4), par=e); light('AREA', (-2.6, -2.6, 2.6), 58, (1, .55, .28), 1.6, (0, .5, .9)); light('AREA', (0, 2.2, 2.6), 22, (.45, .7, 1), 1.2, (0, 0, .8)); light('AREA', (-.9, -2.0, 1.9), 26, (1, .66, .4), .8, (.62, .7, 1.25)); C = cam((0, -4, 1.7), (0, .6, 1.05), 38, 4.4, 4)
    api = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'POINT'][0]
    def u(t):
        g = ease((t-.5)/1.1); napas(I, t, 1.6, .012); I.rotation_euler = (0, .05*sn(t*1.9)*ease((t-2.6)/.6), -.75+.35*ease((t-2.4)/.8)); e.location = (.24-.12*g, .36-.06*g, 1.1-.28*g); j['l'].rotation_euler.x = -1.2+.55*ease((t-1.8)/.5); j['r'].rotation_euler.x = -1.2+.55*ease((t-1.8)/.5)
        j['h'].rotation_euler = (.22-.2*ease((t-2.6)/.6)+.12*ease((t-D*.72)/.6), .09*sn(t*1.9)*ease((t-2.6)/.6), .0-.6*ease((t-D*.72)/.6)); kedip(I, t, (1.0, 2.6, 3.8, 3.9, 5.6)); api.data.energy = 30+4*sn(t*11)+3*sn(t*17); arah(C, (-.12, -4.6+.17*t, 1.75), (.02, .7, 1.05)); C.data.dof.focus_distance = 5.1-.17*t
    return u
def d08():
    h, C, b = topeng_lepas(); mata_runa(b, False); b['hood'].hide_render = True; gelap(); kain(0, .1); rebah(h, (0, -.1, 0), .22); C.data.lens = 46; hangat(-1.8, 24, (0, 0, .4)); D = DUR['d08']; ap = b['api']; R.shuffle(ap); lt = light('POINT', (.1, -.55, .75), 0, (.2, 1, .65), .15); in_ = ball('arwah', .05, (.12, -.36, .06), (1, .4, 1.2), par=h)
    for o in ap: o.data.materials[0] = P('arwah')
    B = [ball('arwah', .006+.004*(i % 4), seg=8) for i in range(46)]
    def u(t):
        g = ease((t-D*.42)/1.4); in_.scale = (max(.001, g*(1+.12*sn(t*7))),)*3; lt.data.energy = 26*g*(1+.1*sn(t*7)); b['lp'].data.color = (.2, 1, .65); b['lp'].data.energy = 14*g
        for i, a in enumerate(ap): k = ease((t-D*.5-i*.2)/.2); a.scale = (k*(1+.15*sn(t*13+i)),)*3
        for i, o in enumerate(B): f = (t*.32+i/46) % 1; a = i*2.4+t*1.2; r = 1.5*(1-f)+.12; o.location = (r*math.cos(a), -.1+.6*r*sn(a), .1+.45*sn(f*3)); o.scale = (min(1, f*5)*ease((t-D*.3)/1),)*3
        arah(C, (.35-.05*t, -3.7+.28*t, 1.35-.02*t), (0, .1, .4)); C.data.dof.focus_distance = 3.7-.28*t
    return u
def d09():
    h, C, b = topeng_lepas(); mata_runa(b, False); b['hood'].hide_render = False; gelap(); A = anak((0, -.5, 0), 0, 'nyanyi', ((-.4, .2), (-.4, .2))); simpan(A); j = SENDI[A.name]; j['mulut'].scale = (1, 1, .25); hangat(-1.8, 46, (0, -.5, 1)); light('AREA', (1.7, -1.8, 1.8), 20, (.2, 1, .65), 1, (0, -.5, 1)); C.data.lens = 42; kb = _kabut(A, 80); P1 = 1.5
    lt = light('POINT', (0, -1.3, .8), 8, (.2, 1, .65), .15); HANTU.update(o=semua(A), a=lambda t: (.56+.06*sn(t*4))*(1-ease((t-d09.pas)/.9)))
    for o in b['api']: o.data.materials[0] = P('arwah')
    def u(t):
        p = d09.pas; g = ease((t-.95)/(p-1.4)); q = ease((t-p+.55)/.5); on = t >= p-.05; mata_runa(b, on); napas(A, t, 3); a = ease(t/.5); j['l'].rotation_euler = (-1.0-1.35*g*(1-.0*q)+1.9*ease((t-p-.5)/.6), .15, 0); j['r'].rotation_euler = (-1.0-1.35*g+1.9*ease((t-p-.5)/.6), -.15, 0)
        j['h'].scale = (1-.16*q,)*3; j['h'].rotation_euler = (.3*(1-g), 0, 0); kedip(A, t, (.4, 1.6)); s = .98; h.scale = (s,)*3
        h.location = lerp((0, -1.0, .36), (0, -1.02, 1.22), g) if t < p-.55 else lerp((0, -1.02, 1.22), (0, -.55, 1.17), q); h.rotation_euler = (-.55*(1-g)+.08*q, 0, .04*sn(t*2)*(1-q)); lt.data.energy = 8+50*math.exp(-((t-p-.1)/.25)**2)
        for i, o in enumerate(b['api']): k = ease((t-p-.35-i*.1)/.15); o.scale = (k*(1+.15*sn(t*13+i)),)*3
        b['lp'].data.color = (.2, 1, .65); b['lp'].data.energy = 14*ease((t-p-.3)/.8); kb(t, 1-ease((t-p)/1.2)); arah(C, (.15, -4.5+.1*t, 1.35), (0, -.5, 1.15)); C.data.dof.focus_distance = 3.8-.1*t
    return u
d09.pas = 2.9
def _keeper(loc, rz=0, s=1):
    h, C, b = topeng_lepas(); A = anak(loc, rz, 'polos', ((-.3, .15), (-.3, .15)), s=s); simpan(A); jubah_runa(A); pakai(A, h); mata_runa(b, True)
    for o in b['api']: o.scale = (1, 1, 1)
    b['lp'].data.energy = 12; return A, h, C, b
def d10():
    A, h, C, b = _keeper((0, -.2, 0)); D = DUR['d10']; ny = rak_nyala(.4, D-1.6); C.data.lens = 32; hangat(-1.4, 52, (0, -.2, .9)); C.data.dof.aperture_fstop = 5
    def u(t):
        ny(t); napas(A, t, 1.6, .01); h.rotation_euler = (.12-.16*ease((t-.6)/1), 0, .45*(1-ease((t-.3)/(D-1.4)))-.4*ease((t-.8)/(D-1.8))+.0); k = ease((t-D+1)/.5); h.rotation_euler.z = (-.45+.9*ease((t-.4)/(D-1.6)))*(1-k)
        for i, o in enumerate(b['api']): o.scale = (1+.15*sn(t*13+i),)*3
        q = ease(t/D); arah(C, (.1, -3.7-1.2*q, 1.15+.35*q), (0, .3, 1.3+.2*q)); C.data.dof.focus_distance = 3.6+1.2*q
    return u
def d11():
    padang(); sb = serbuk(60); rumah((-1.9, 9.5, 0), .25, 3, 3, .9, 2.2, .02, 1); C = cam((0, -4, 1.4), (0, .2, 1.2), 40, 4, 3.4); M = pria((-.36, .1, 0), .3, 'polos', 1.22, ((-.2, .1), (-.35, .45))); G = gadis((.4, .1, 0), -.3, s=1.12, pose=((-.35, .45), (-.2, .1))); j, k = SENDI[M.name], SENDI[G.name]; D = DUR['d11']
    def u(t):
        sb(t); q = min(t, D-2.6); y = 2.6-.62*q; w = t < D-2.6; napas(M, t, 2); napas(G, t+1, 2)
        for o, x in ((M, -.46), (G, .47)):
            o.location = (x, y, 0)
            if w: langkah(o, t+(.2 if x > 0 else 0), 5.5, .03, .2)
            else: o.rotation_euler.y = 0
        e = ease((t-D+2.5)/.6); M.rotation_euler.z = .15+.25*e; G.rotation_euler.z = -.15-.25*e; j['h'].rotation_euler = (.02, .05*sn(t*1.5), .3+.35*sn(t*.9)*(1-e)+.25*e); k['h'].rotation_euler = (-.05, -.1*e, -.3+.3*sn(t*.8+1)*(1-e)-.2*e); kedip(M, t, (1.2, 3.6, D-1.4, D-1.3)); kedip(G, t, (2.1, 4.4, D-1.1))
        arah(C, (.15, y-5.0, 1.45), (0, y+.1, 1.2)); C.data.dof.focus_distance = 5.0
    return u
def d12():
    kamar(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if bahan(o) == 'bulan']; sl = mat('selimut', (.09, .15, .27), .9, var=.3, scale=25, bump=.3); D = DUR['d12']; x = -.95; box('batu', (1.75, .5, 2.0), (x, 2.0, 1.0), bevel=.04); box(mat('jelaga', (.012, .009, .008), 1, bump=0), (1.05, .1, .95), (x, 1.74, .55), bevel=0); box('kayu_m', (1.95, .7, .12), (x, 1.95, 2.05)); box('batu', (1.3, .5, 3), (x, 2.1, 3.5)); ap = [ball('api', .1, (x-.27+.09*i, 1.6, .22), (.6, .4, 1.6+.5*(i % 3)), seg=12) for i in range(7)]; [tube('kayu', [(x-.35, 1.55+.06*i, .1+.05*i), (x+.35, 1.62-.05*i, .12+.05*i)], .05) for i in range(3)]; lf = light('POINT', (x+.1, 1.1, .6), 70, (1, .45, .13), .3); lf.visible_camera = False
    T = tua((.3, .55, .12), -.25, 1.2, ((-.85, -.12), (-.85, -.12))); j = SENDI[T.name]; e = empty((.3, .62, 0), -.25)
    box('kayu_m', (1.15, .16, 1.75), (0, .42, .95), (-.08, 0, 0), e, .06); box('merah', (.95, .1, 1.45), (0, .32, 1.0), (-.08, 0, 0), e, .05); [box('kayu_m', (.14, .85, .12), (sd*.55, -.02, .84), par=e, bevel=.04) for sd in (-1, 1)]; [box('kayu_m', (.12, .1, .82), (sd*.55, -.4, .42), par=e) for sd in (-1, 1)]; box('kayu_m', (1.1, .8, .14), (0, 0, .34), par=e)
    ball(sl, .5, (0, -.3, .5), (1.0, .72, .72), par=e, seg=32); lathe(sl, [(.52, .0), (.5, .3), (.42, .55)], (0, -.25, .02), par=e, fold=.08); light('AREA', (-.9, -2.6, 2.0), 62, (1, .62, .36), 1.2, (.3, .5, 1.3)); C = cam((0, -4, 1.5), (0, .5, 1.1), 40, 4.4, 3.4)
    B = [ball('api', R.uniform(.004, .008), seg=6) for _ in range(24)]
    def u(t):
        T.scale = [T['s']*(1+k*sn(t*1.7)) for k in (.004, .004, .022)]; T.rotation_euler.x = .02; j['h'].rotation_euler = (.2+.05*sn(t*1.7), .16, .12); [setattr(o, 'scale', (1, 1, .12)) for o in j['mata']]
        for i, o in enumerate(ap): o.scale = (1, 1, 1+.35*sn(t*9+i*1.9))
        lf.data.energy = 70+9*sn(t*11)+6*sn(t*17)
        for i, o in enumerate(B): f = (t*.35+i/24) % 1; o.location = (x+.35*sn(i*3+t), 1.45, .3+1.0*f); o.scale = (1-f,)*3
        arah(C, (.25-.03*t, -4.4+.24*t, 1.5), (.02, .6, 1.12)); C.data.dof.focus_distance = 4.8-.24*t
    return u
def d13():
    L = contoh.desa(); L['A'].location.y = -80; L['e'].location.y = -80; C = L['C']; M = tua((0, 7.2, 0), math.pi, 1.2, ((-.5, .1), (-.95, .1))); j = SENDI[M.name]; light('AREA', (-2.4, 5.0, 2.8), 55, (1, .62, .34), 1, (0, 7.6, 1.2)); e = empty((.32, 7.6, .75)); lilin((0, 0, 0), e, .14, .035, 22); st = tube('kayu', [(0, 0, 0), (.01, 0, .5), (0, 0, .95), (.07, 0, 1.0)], .025)
    def u(t):
        d = .62*t; napas(M, t); M.location = (0, 7.2+d, 0); M.rotation_euler = (.07, 0, math.pi); langkah(M, t, 5.5, .03, .15); M.rotation_euler.x = -.07; j['l'].rotation_euler.x = -.6; j['r'].rotation_euler.x = -.95; e.location = (-.34, 7.2+d+.42, .74+M.location.z); st.location = (.36, 7.2+d+.3+.12*sn(t*5.5), 0); st.rotation_euler.x = .15*sn(t*5.5)
        j['h'].rotation_euler = (-.12*ease((t-1)/1), .02*sn(t*5), 0); arah(C, (.35, 2.6+.5*t, 1.5), (.0, 14, 3.3));
    return u
def _malam1(isi=True):
    L = _toko2(dinding=False); C = L['C']; L['A'].location.y = -60; L['N'].location.y = 60; bpy.context.view_layer.update(); kosongkan(); return C
def d14():
    C = _malam1(); D = DUR['d14']; meja(-.75, .82); T, lt = jam_emas((.42, -.75, .865), 1.25); M = tua((-.12, .1, .0), 0, 1.24, ((-.55, .1), (-.55, .1))); j = SENDI[M.name]; e, J, lj = jam((-.12, .9, 1.4), 1.0); hangat(-1.7, 44, (0, -.2, 1.4)); lilin((-.95, -.7, .865), h=.18, r=.05, cahaya=10); C.data.lens = 38; C.data.dof.aperture_fstop = 4
    def u(t):
        z = 1-ease((t-1.1)/.8); e.scale = (max(.001, z),)*3; putar(J, t, 1); lj.data.energy = 70*z; g = ease(t/1.3); napas(M, t, 1.4, .01); M.location = (-.12, .75-.65*g, 0)
        if t < 1.3: langkah(M, t, 6)
        else: M.rotation_euler.y = 0
        q = ease((t-1.7)/.6); j['r'].rotation_euler.x = -.4-.75*q; j['l'].rotation_euler.x = -.4-.75*q; T.rotation_euler.z = t*.5; j['h'].rotation_euler = (.06+.2*q-.2*ease((t-D*.62)/.5), 0, .35*q-.35*ease((t-D*.62)/.5)); kedip(M, t, (1.5, 2.9, D-.9)); arah(C, (.15, -4.9+.16*t, 1.6), (.03, 0, 1.32)); C.data.dof.focus_distance = 4.9-.16*t
    return u
def d15():
    C = _malam1(); D = DUR['d15']; p = dinding_pintu(); meja(-1.45, .82, w=3.6); T, lt = jam_emas((.5, -1.5, .865), 1.25); O = tua((-.62, -2.25, 0), math.pi-.25, 1.24, ((-.4, .1), (-.4, .1))); M = pria((0, 1.2, 0), 0, 'sedih', 1.22); j, k = SENDI[M.name], SENDI[O.name]
    light('AREA', (0, .5, 2.4), 22, (.35, .7, .95), 1, (0, 0, .8)); hangat(1.7, 46, (0, -.3, 1.3)); C.data.lens = 36; C.data.dof.aperture_fstop = 4.5
    def u(t):
        g = ease(t/.7); p.rotation_euler.z = -1.75*g-.1; w = ease((t-.4)/2.1); napas(M, t, 1.7); M.location = (-.05+.2*w, 1.5-1.9*w, 0); M.rotation_euler = (0, 0, -.12*w)
        if .5 < t < 2.3: langkah(M, t, 6)
        else: M.rotation_euler.y = 0
        j['h'].rotation_euler = (.24-.2*ease((t-2.4)/.5), .04*sn(t), -.1-.2*ease((t-2.4)/.5)+.45*(ease((t-D*.6)/.4)-ease((t-D*.6-.9)/.4))); kedip(M, t, (.9, 2.4, 3.6, 4.6)); napas(O, t, 1.3, .008); k['h'].rotation_euler = (.05, 0, .1*ease((t-1)/.8)); T.rotation_euler.z = t*.5
        arah(C, (.22, -4.95+.1*t, 1.72), (.04, -.2, 1.25)); C.data.dof.focus_distance = 5.4-1.6*ease((t-.4)/2.1)
    return u
def d16():
    C = _malam1(); D = DUR['d16']; meja(-.75, .82); T, lt = jam_emas((.8, -.72, .865), 1.2); M = tua((0, .1, 0), 0, 1.24, ((-.9, .05), (-.9, .05))); j = SENDI[M.name]; h = j['h']; hangat(-1.7, 30, (0, 0, 1.4)); lt.data.energy = 18; C.data.lens = 62; sm = tube('merah', [(-.1, -.3, -.135), (-.05, -.313, -.165), (0, -.318, -.172), (.05, -.313, -.165), (.1, -.3, -.135)], .011, h); lama = [o for o in h.children if o.type == 'CURVE' and bahan(o) == 'merah' and o != sm][0]
    light('POINT', (.1, -1.0, 1.0), 7, (1, .6, .22), .15)
    def u(t):
        q = t > d16.senyum; sm.hide_render = not q; lama.hide_render = q; g = ease(t/D); napas(M, t, 1.3, .008); h.rotation_euler = (.2-.14*ease((t-.8)/.7)+.05*ease((t-d16.senyum)/.4), .1*ease((t-d16.senyum)/.8), .14*(1-ease((t-1)/.8))); kedip(M, t, (.8, 2.4, d16.senyum)); T.rotation_euler.z = t*.5; arah(C, (.1, -3.4+.22*t, 1.5), (.02, .1, 1.38)); C.data.dof.focus_distance = 3.2-.22*t
    return u
d16.senyum = 3.4
def d17():
    C = _malam1(); D = DUR['d17']; meja(-.3, .82, 0, .95, 1.5); T, lt = jam_emas((0, -.55, .865), 1.35); O = tua((-.78, -.25, 0), 1.2, 1.24, ((-1.15, .05), (-1.15, .05))); M = pria((.8, -.25, 0), -1.2, 'sedih', 1.22, ((-.6, .05), (-.6, .05))); j, k = SENDI[O.name], SENDI[M.name]; hangat(-1.4, 46, (0, -.3, 1.3)); light('AREA', (2.0, -2.8, 2.2), 18, (.35, .7, .95), 1, (.6, -.2, 1.3)); C.data.lens = 37; C.data.dof.aperture_fstop = 5
    def u(t):
        g = ease((t-.5)/1.3); T.location = (-.26+.5*g, -.55, .865); T.rotation_euler.z = t*.5; napas(O, t, 1.3, .008); napas(M, t, 1.8); O.rotation_euler.y = 0; j['l'].rotation_euler.x = j['r'].rotation_euler.x = -1.1-.25*g*(1-ease((t-2.2)/.5)); k['l'].rotation_euler.x = k['r'].rotation_euler.x = -.5-.75*ease((t-1.6)/.5); j['h'].rotation_euler = (.12, 0, -.25); k['h'].rotation_euler = (.28-.15*ease((t-2.4)/.5), 0, .25); kedip(O, t, (1.0, 2.6)); kedip(M, t, (.7, 2.3)); lt.data.energy = 14+3*sn(t*7)
        arah(C, (.05, -4.8+.2*t, 1.55), (0, -.2, 1.2)); C.data.dof.focus_distance = 4.5-.2*t
    return u
def d18():
    A, h, C, b = _keeper((0, .05, .42), 0, 1.1); D = DUR['d18']; meja(-.75, .82); T = toples((-.62, -.72, .865), s=1.3, cahaya=6); toples((.72, -.68, .865), s=1.15, nyala=False); lilin((.98, -.82, .865), h=.16, r=.045, cahaya=6); hangat(-1.7, 44, (0, 0, 1.5)); C.data.lens = 40; j = SENDI[A.name]; bi = light('AREA', (1.4, -5.6, 2.0), 0, (.4, .72, 1), 1.2, (0, 0, 1.4)); C.data.dof.aperture_fstop = 4
    def u(t):
        g = ease((t-.3)/.9); q = ease((t-d18.tanya+.3)/.8); bi.data.energy = 60*g; napas(A, t, 1.5, .01); A.rotation_euler.x = .1*q; h.rotation_euler = (.3-.3*ease((t-.9)/.7)+.1*q, .2*q, .05*sn(t*1.1)); k = .1 if any(abs(t-z) < .07 for z in (2.4, 4.6, d18.tanya-.4)) else 1; b['put'].scale = (1, 1, k)
        for i, o in enumerate(b['api']): o.scale = (1+.15*sn(t*13+i),)*3
        j['l'].rotation_euler.x = j['r'].rotation_euler.x = -.5-.5*q; T.rotation_euler.z = t*.35; s = ease(t/D); arah(C, (.1*(1-s), -5.3+1.7*s, 1.75), (0, 0, 1.62+.08*s)); C.data.dof.focus_distance = 5.2-1.7*s
    return u
d18.tanya = 4.4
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
