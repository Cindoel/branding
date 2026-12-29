"""Animasi episode 1, 12 fps (gaya stop-motion). python episode1.py SHOT OUTDIR [pct] [samples] [mulai] [langkah]
Frame yang sudah ada dilewati, jadi aman dilanjutkan bila terputus."""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dunia import *
import contoh
FPS = 12
sn = math.sin
def ease(x): x = max(0, min(1, x)); return x*x*(3-2*x)
def lerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def arah(o, loc, look): o.location = loc; o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def kedip(b, t, kapan):
    k = .12 if any(abs(t-q) < .07 for q in kapan) else 1
    for e in SENDI[b.name]['mata']: e.scale = (1, 1, k)
def napas(b, t, f=1.6, k=.012): b.scale = (b['s']*(1-k*.4*sn(t*f)), b['s']*(1-k*.4*sn(t*f)), b['s']*(1+k*sn(t*f)))
def simpan(*bs):
    for b in bs: b['s'] = b.scale[0]
def tulis(m, isi, uk, loc, par=None):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = isi; cu.size = uk; cu.extrude = .003; cu.align_x = cu.align_y = 'CENTER'
    cu.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'Alegreya.ttf')); cu.materials.append(P(m))
    o = bpy.data.objects.new('tx', cu); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (math.pi/2, 0, 0); o.parent = par; return o

def s1():
    L = contoh.desa(); A, C, e = L['A'], L['C'], L['e']; simpan(A); ay = A.location.y; ex = e.location.copy()
    def u(t):
        w = t*7; d = .42*t; A.location = (-.25, ay+d, abs(sn(w))*.035); A.rotation_euler = (0, .035*sn(w), math.pi+.05); j = SENDI[A.name]; j['h'].rotation_euler = (-.12*ease(t/2), .03*sn(w), 0); j['l'].rotation_euler.x = .35*sn(w)
        e.location = ex+Vector((0, d, abs(sn(w))*.035)); arah(C, (.15, -5.6+.6*t, 1.5+.03*t), (.1, 10, 4.3-.12*t))
    return u
def s2():
    reset({'col': (.02, .03, .03), 'start': 5, 'end': 20, 'max': .6}); dunia_langit((.012, .018, .02)); box('batu', (12, .2, 7), (0, 2.6, 3)); contoh.rak(2.2, -4.2, 4.2, 6)
    box('kayu_m', (12, 8, .1), (0, 0, -.05)); W = warga((.25, .7, 0), .1, 'kayu_m', 'topi', 'polos', 1.3, ((-1.0, .02), (-1.0, .02))); T = toples((.25, .1, .78), s=1.25, cahaya=16); simpan(W)
    light('AREA', (-2, -3, 3), 95, (1, .6, .32), 1.5, (0, .6, 1.2)); light('AREA', (0, 1.9, 2.5), 30, (.15, 1, .6), 4, (0, -2, 1)); C = cam((0, -3, 1.4), (0, 1, 1.4), 38, 3.4, 3)
    def u(t):
        napas(W, t); h = SENDI[W.name]['h']; g = ease((t-2)/.5); h.rotation_euler = (.28-.33*g, .2*g*sn(t*1.3+1), .3*g*sn((t-2)*2.4)); kedip(W, t, (1.2, 2.3, 3.6)); T.location.z = .78+.015*sn(t*3); T.rotation_euler.z = t*.5
        arah(C, (-1.1+.28*t, -3.1+.1*t, 1.55), (.05, 1, 1.42))
    return u
def s3():
    L = contoh.runa(); A, C = L['A'], L['C']; simpan(A)
    T = [o for o in bpy.data.objects if o.parent is None and o.type == 'EMPTY' and o != A][-1]; K = [(o, o.location.copy()) for o in bpy.data.objects if o.type == 'MESH' and o.parent is None and o.data.materials and o.data.materials[0].name == 'arwah']
    def u(t):
        napas(A, t); h = SENDI[A.name]['h']; g = ease((t-1.6)/.7); h.rotation_euler = (.16-.2*g, .07*sn(t*.9), -.05+.1*sn(t*.7)); kedip(A, t, (1.6, 3.4, 3.6)); T.rotation_euler.z = t*.6
        for i, (o, p) in enumerate(K): o.location = p+Vector((.09*sn(t*.8+i), .05*sn(t+i*2), .07*t+.05*sn(t*1.3+i*3)))
        arah(C, (.12-.04*t, -3.55+.13*t, 1.05), (0, 0, .93)); C.data.dof.focus_distance = 3.3-.13*t
    return u
def _toko(): L = contoh.toko(); simpan(L['A'], L['N']); return L
def s4():
    L = _toko(); A, N, C = L['A'], L['N'], L['C']
    def u(t):
        napas(N, t, 1.1, .008); napas(A, t, 2.4); SENDI[N.name]['h'].rotation_euler = (.02+.24*ease(t/3), .06*sn(t*.8), .05*sn(t*.6)); N.rotation_euler.x = .05*ease(t/3); SENDI[A.name]['h'].rotation_euler = (-.12-.1*ease(t/2), .05*sn(t*1.5), 0)
        arah(C, (-.25+.04*t, -5.3+.18*t, 1.45), (.06, .5, 2.05))
    return u
def s5():
    L = _toko(); N, C = L['N'], L['C']; L['A'].location.y = -30; C.data.lens = 50; light('AREA', (-1.4, -2.4, 2.2), 26, (1, .62, .35), 1, (.2, .5, 2.7))
    def u(t):
        g = ease(t/2.2); napas(N, t, 1.1, .008); SENDI[N.name]['h'].rotation_euler = (.1+.16*g, .22*ease((t-.7)/1.2), .06*sn(t)); N.rotation_euler.x = .09*g
        arah(C, (.12, -3.5+.22*t, 2.05), (.26, .6, 2.68))
    return u
def s6():
    L = contoh.runa(); A, C = L['A'], L['C']; simpan(A); T = [o for o in bpy.data.objects if o.parent is None and o.type == 'EMPTY' and o != A][-1]; T.location = (.42, -.95, .72); j = SENDI[A.name]
    B = [ball('arwah', .012+.012*(i % 4)/3, seg=10) for i in range(48)]; inti = light('POINT', (0, -.6, .75), 0, (.2, 1, .65), .2)
    def u(t):
        napas(A, t, 6, .02); g = ease(t/.7); j['h'].rotation_euler = (-.32*g, .06*sn(t*9), .06*sn(t*7)); j['l'].rotation_euler = (-.35, .55*g, 0); j['r'].rotation_euler = (-.35, -.55*g, 0); kedip(A, t, (.9, 1.0, 1.1))
        for i, b in enumerate(B):
            f = (t*.75+i/48) % 1; on = t > .3+i*.012 and t < 2.6; p = lerp((0, -.28, .68), (.42, -.95, .9), f); a = f*9+i*2.1; q = .17*sn(math.pi*f); b.location = p+Vector((q*math.cos(a), 0, q*sn(a))); b.scale = ((1-.4*f) if on else 0,)*3
        inti.data.energy = 26*g*(1 if t < 2.6 else max(0, 1-(t-2.6)*3)); arah(C, (.35-.08*t, -3.3+.18*t, 1.0), (.1, 0, .93)); C.data.dof.focus_distance = 3.0-.18*t; bpy.context.scene.view_settings.exposure = .5-7*ease((t-2.7)/.5)
    return u
def s7():
    L = contoh.panggung(); A, I, C = L['A'], L['I'], L['C']; I.location = (.78, 1.35, 0); simpan(A, I); W = [bpy.data.objects[n] for n in SENDI if n not in (A.name, I.name)]; simpan(*W); j = SENDI[A.name]
    def u(t):
        napas(A, t, 5, .015); j['h'].rotation_euler = (-.12, .09*sn(t*1.7), .16*sn(t*1.1)); m = .55+.55*abs(sn(t*4.2)); j['mulut'].scale = (1, 1, m); kedip(A, t, (1.4, 1.5, 3.2)); a = .25*sn(t*1.3); j['l'].rotation_euler = (-.3, 1.0+a, 0); j['r'].rotation_euler = (-.3, -1.0-a, 0)
        for i, w in enumerate(W): w.rotation_euler.y = .05*sn(t*1.7+i*.4); napas(w, t+i)
        SENDI[I.name]['h'].rotation_euler = (.1+.06*sn(t*5), 0, 0); arah(C, (-.3+.03*t, -4.2+.55*t, 1.75), (0, 3, 1.75)); C.data.dof.focus_distance = 7.6-.55*t
    return u
def s8():
    L = contoh.panggung(); A, I, C = L['A'], L['I'], L['C']
    for n in SENDI:
        if n not in (A.name, I.name): bpy.data.objects[n].location.x *= 1.6; bpy.data.objects[n].location.y += .4
    A.location = (-.33, -.35, 0); A.scale = (1.12,)*3; A.rotation_euler.z = .42; I.location = (.42, -.2, 0); I.rotation_euler.z = -.5; simpan(A, I); j = SENDI[A.name]; k = SENDI[I.name]
    light('AREA', (-1.6, -2.8, 2.3), 60, (1, .68, .42), 1.4, (0, -.3, 1.1)); C.data.lens = 48; j['mulut'].scale = (1, 1, .22)
    def u(t):
        napas(I, t, 7, .015); napas(A, t); g = ease((t-.2)/.9); k['h'].rotation_euler = (.16+.03*sn(t*7), .2*g, -.05); I.location.x = .5-.09*g; k['l'].rotation_euler = (-1.0, .75*g, 0); kedip(I, t, (.6, .7, 1.9, 2.0, 3.8))
        q = ease((t-2.2)/.8); j['h'].rotation_euler = (-.1*q, -.05-.2*q, .3*q); kedip(A, t, (1.5, 2.4, 4.1)); j['mulut'].scale = (1, 1, .22+(.45*abs(sn(t*8)) if 3.2 < t < 4.0 or 4.4 < t < 5.0 else 0)); arah(C, (-.12, -4.1+.16*t, 1.35), (.02, -.2, 1.13)); C.data.dof.focus_distance = 3.6-.16*t
    return u
def s9():
    reset({'col': (.012, .02, .02), 'start': 3, 'end': 9, 'max': .7}); dunia_langit((.01, .014, .016)); box('batu', (8, .1, 6), (0, .7, 0)); box('kayu_m', (8, 1, .08), (0, .2, -.04)); box('kayu_m', (8, 1, .08), (0, .2, .92))
    ts = []
    for i, x in enumerate((-1.85, -1.3, -.42, .42, 1.3, 1.85)): ts.append(toples((x, .12 if i in (2, 3) else .3, 0), s=1.95 if i in (2, 3) else 1.5, nyala=i != 1, cahaya=5 if i == 2 else 0))
    inti = [o for o in bpy.data.objects if o.type == 'LIGHT'][0]
    for i in range(9): toples((-2+.5*i, .3, .96), s=1.4, nyala=i % 3 > 0)
    def label(x, isi, uk, m): box('linen' if m else 'tulang', (.3, .012, .15), (x, -.135, .17), (0, .05 if m else -.09, 0), bevel=.004); tulis('kayu', isi, uk, (x, -.146, .17))
    label(-.42, 'MOTHER', .068, 1); label(.42, 'The\nKeeper', .068, 0); lilin((.05, -.02, 0), h=.16, r=.045, cahaya=4)
    for i in range(6): tube('linen', [(.42-.22, -.1, .5-.02*i), (.42+.02*i, -.2, .42), (.42+.22, -.1, .5-.03*i)], .0015)
    light('AREA', (-.7, -2, 1.3), 13, (1, .7, .45), .8, (.1, 0, .2)); C = cam((-.42, -1.6, .35), (-.42, 0, .22), 50, 1.55, 3)
    def u(t):
        g = ease((t-3.0)/1.4); x = -.42+.84*g; arah(C, (x*.95, -1.75+.05*t, .36), (x, 0, .23)); inti.data.energy = 5+1.6*sn(t*3)
        for i, e in enumerate(ts): e.rotation_euler.z = t*.35+i
    return u
DUR = dict(s1=5.8, s2=5.8, s3=5.8, s4=4.1, s5=2.8, s6=3.3, s7=4.8, s8=5.9, s9=8.5)
if __name__ == '__main__':
    n, out = sys.argv[1:3]; pct, smp, mul, lang = [int(x) for x in (sys.argv[3:7]+['50', '14', '0', '1'][len(sys.argv)-3:])]
    os.makedirs(out, exist_ok=True); u = globals()[n](); atur_render(smp, pct); s = bpy.context.scene; s.render.use_persistent_data = True; s.cycles.use_animated_seed = False
    for f in range(mul, round(DUR[n]*FPS), lang):
        p = os.path.join(out, f'{n}_{f:04d}.png')
        if os.path.exists(p): continue
        t0 = time.time(); u(f/FPS); bpy.context.view_layer.update(); s.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png', p); print('DETIK', n, f, round(time.time()-t0, 1), flush=True)
