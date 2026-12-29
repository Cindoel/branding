"""Pustaka aset 'Toko Bakat': material, karakter, bangunan. Dipakai semua episode."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
R = random.Random(7)
FOG = {'col': (0.018, 0.035, 0.05), 'start': 8, 'end': 60, 'max': .9}
_m = {}
SENDI = {}  # nama karakter -> kepala, lengan, mata, mulut (untuk animasi)
_muka = {}

def reset(fog=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); SENDI.clear(); _muka.clear(); R.seed(7)
    if fog: FOG.update(fog)

def mat(name, col, rough=.75, emit=0, var=.35, scale=6, stretch=(1, 1, 1), bump=.25, kind='noise', metal=0, fog=True):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); c = (*col, 1)
    if emit:
        sh = n.new('ShaderNodeEmission'); sh.inputs[0].default_value = c; sh.inputs[1].default_value = emit
    else:
        sh = n.new('ShaderNodeBsdfPrincipled'); sh.inputs['Roughness'].default_value = rough; sh.inputs['Metallic'].default_value = metal
        tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
        l.new(tc.outputs['Object'], mp.inputs[0])
        if kind == 'cobble':
            t = n.new('ShaderNodeTexVoronoi'); t.feature = 'DISTANCE_TO_EDGE'; t.inputs['Scale'].default_value = scale
            r = n.new('ShaderNodeMapRange'); r.inputs[2].default_value = .16; l.new(t.outputs[0], r.inputs[0]); fac = r.outputs[0]
        else:
            t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 5; fac = t.outputs[0]
        l.new(mp.outputs[0], t.inputs['Vector'])
        rp = n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .25 if kind == 'noise' else 0; rp.color_ramp.elements[1].position = .75 if kind == 'noise' else 1
        rp.color_ramp.elements[0].color = (*[x*(1-var) for x in col], 1); rp.color_ramp.elements[1].color = (*[min(1, x*(1+var)) for x in col], 1)
        l.new(fac, rp.inputs[0]); l.new(rp.outputs[0], sh.inputs['Base Color'])
        if bump:
            b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .05
            l.new(fac, b.inputs['Height']); l.new(b.outputs[0], sh.inputs['Normal'])
    if fog:  # kabut murah: campur warna berdasarkan jarak kamera, tanpa volumetrik
        cd = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange')
        for i, v in ((1, FOG['start']), (2, FOG['end']), (3, 0), (4, FOG['max'])): mr.inputs[i].default_value = v
        fe = n.new('ShaderNodeEmission'); fe.inputs[0].default_value = (*FOG['col'], 1); mx = n.new('ShaderNodeMixShader')
        l.new(cd.outputs['View Distance'], mr.inputs[0]); l.new(mr.outputs[0], mx.inputs[0]); l.new(sh.outputs[0], mx.inputs[1]); l.new(fe.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    else: l.new(sh.outputs[0], out.inputs[0])
    _m[name] = m; return m

# palet
def P(k):
    w = (1, 1, .15)
    return {
     'kulit': lambda: mat('kulit', (.62, .36, .2), .5, var=.12, scale=9, stretch=w, bump=.12),
     'kulit2': lambda: mat('kulit2', (.5, .3, .18), .55, var=.15, scale=9, stretch=w, bump=.15),
     'topeng': lambda: mat('topeng', (.56, .49, .37), .55, var=.35, scale=8, stretch=w, bump=.5),
     'kayu': lambda: mat('kayu', (.075, .04, .022), .7, var=.5, scale=9, stretch=w, bump=.6),
     'kayu_m': lambda: mat('kayu_m', (.17, .085, .04), .65, var=.45, scale=8, stretch=(1, .15, 1), bump=.5),
     'plester': lambda: mat('plester', (.33, .28, .2), .9, var=.4, scale=3, bump=.4),
     'batu': lambda: mat('batu', (.13, .135, .14), .85, var=.55, scale=5, kind='cobble', bump=.8),
     'jalan': lambda: mat('jalan', (.1, .105, .115), .42, var=.6, scale=2.6, kind='cobble', bump=.9),
     'tanah': lambda: mat('tanah', (.03, .04, .028), .95, var=.6, scale=2, bump=.8),
     'atap': lambda: mat('atap', (.085, .05, .05), .75, var=.5, scale=5, bump=.4),
     'rambut': lambda: mat('rambut', (.36, .085, .018), .5, var=.45, scale=14, stretch=w, bump=.6),
     'gaun': lambda: mat('gaun', (.045, .1, .065), .9, var=.3, scale=25, bump=.3),
     'merah': lambda: mat('merah', (.36, .018, .02), .8, var=.3, scale=22, bump=.3),
     'linen': lambda: mat('linen', (.6, .53, .4), .9, var=.15, scale=30, bump=.3),
     'jubah': lambda: mat('jubah', (.017, .017, .024), .85, var=.5, scale=12, stretch=(1, 1, .1), bump=.6),
     'emas': lambda: mat('emas', (.62, .36, .1), .35, var=.3, scale=10, metal=1, bump=.2),
     'tulang': lambda: mat('tulang', (.34, .26, .17), .6, var=.4, scale=10, bump=.5),
     'hitam': lambda: mat('hitam', (.006, .005, .006), .08, var=0, bump=0),
     'cemara': lambda: mat('cemara', (.012, .03, .026), .95, var=.6, scale=7, bump=.8),
     'pipi': lambda: mat('pipi', (.6, .12, .07), .6, var=.1, bump=0),
     'putih': lambda: mat('putih', (1, .95, .85), emit=2.2),
     'jendela': lambda: mat('jendela', (1, .42, .09), emit=3.5),
     'api': lambda: mat('api', (1, .5, .13), emit=14),
     'lilin': lambda: mat('lilin', (.7, .6, .42), .5, var=.1, bump=.1),
     'arwah': lambda: mat('arwah', (.13, .95, .62), emit=5),
     'arwah_j': lambda: mat('arwah_j', (.08, .7, .45), emit=2),
     'bulan': lambda: mat('bulan', (.8, .88, .8), emit=1.7, fog=False),
    }[k]()

def _obj(bm, m, loc=(0, 0, 0), rot=(0, 0, 0), par=None, bevel=0, smooth=True, name='o'):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o); me.materials.append(P(m) if isinstance(m, str) else m)
    o.location = loc; o.rotation_euler = rot; o.parent = par
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
        o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o
def box(m, size, loc=(0, 0, 0), rot=(0, 0, 0), par=None, bevel=.03, taper=1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        k = taper if v.co.z > 0 else 1
        v.co = Vector((v.co.x*size[0]*k, v.co.y*size[1]*k, v.co.z*size[2]))
    return _obj(bm, m, loc, rot, par, bevel, smooth=bool(bevel))
def ball(m, r, loc=(0, 0, 0), sc=(1, 1, 1), rot=(0, 0, 0), par=None, seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x*sc[0], v.co.y*sc[1], v.co.z*sc[2]))
    return _obj(bm, m, loc, rot, par)
def cone(m, r1, r2, h, loc=(0, 0, 0), rot=(0, 0, 0), par=None, seg=24, bevel=0, smooth=True):
    """alas di loc, tumbuh ke +z"""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=max(r2, .001), depth=h)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, h/2)); return _obj(bm, m, loc, rot, par, bevel, smooth)
def lathe(m, prof, loc=(0, 0, 0), rot=(0, 0, 0), par=None, seg=40, fold=0, nf=11):
    """profil [(r,z)] diputar; fold = lipatan kain"""
    bm = bmesh.new(); rings = []
    for i, (r, z) in enumerate(prof):
        f = fold*(1-i/(len(prof)-1)); rings.append([bm.verts.new((math.cos(a)*r*(1+f*math.sin(nf*a)), math.sin(a)*r*(1+f*math.sin(nf*a)), z)) for a in [2*math.pi*j/seg for j in range(seg)]])
    for a, b in zip(rings, rings[1:]):
        for j in range(seg): bm.faces.new((a[j], a[(j+1) % seg], b[(j+1) % seg], b[j]))
    bm.faces.new(rings[-1]); return _obj(bm, m, loc, rot, par)
def tube(m, pts, r, par=None, r2=None):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True
    s = cu.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u = True; s.order_u = min(4, len(pts))
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = 1+((r2/r if r2 else 1)-1)*i/(len(pts)-1)
    o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(P(m)); o.parent = par; return o
def empty(loc=(0, 0, 0), rz=0, par=None, s=1, rot=None):
    e = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(e); e.location = loc; e.rotation_euler = rot or (0, 0, rz); e.scale = (s,)*3; e.parent = par; return e
def light(kind, loc, power, col, size=.3, look=None, par=None):
    d = bpy.data.lights.new('l', kind); d.energy = power; d.color = col
    if kind == 'AREA': d.size = size
    elif kind == 'SUN': d.angle = .03
    else: d.shadow_soft_size = size
    if kind == 'SPOT': d.spot_size = math.radians(55); d.spot_blend = .7
    o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = par
    if look: o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
def cam(loc, look, lens=35, focus=None, fstop=2.8):
    d = bpy.data.cameras.new('c'); d.lens = lens; o = bpy.data.objects.new('c', d); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if focus: d.dof.use_dof = True; d.dof.focus_distance = focus; d.dof.aperture_fstop = fstop
    return o

# ---------- KARAKTER (menghadap -Y) ----------
def lengan(par, side, m, z, pose=(0, 0), L=.34, kulit='kulit'):
    e = empty((side*.24, 0, z), par=par, rot=(pose[0], side*-pose[1], 0))
    cone(m, .085, .06, L, (0, 0, 0), (math.pi, 0, 0), e, bevel=.015); cone('linen', .09, .085, .04, (0, 0, -L+.01), (math.pi, 0, 0), e)
    ball(kulit, .062, (0, 0, -L-.07), par=e); return e
def wajah(h, mood='polos', kulit='kulit'):
    mata = []; mulut = None
    for s in (-1, 1):
        mata += [ball('hitam', .062, (s*.135, -.285, .0), (1, .45, 1.25), par=h), ball('putih', .016, (s*.135-.02, -.316, .032), par=h, seg=12)]
        ball('pipi', .05, (s*.2, -.262, -.105), (1, .25, .7), (0, 0, s*.35), h)
        up = {'polos': 0, 'takut': .035, 'sedih': .045, 'nyanyi': .02}[mood]
        tube('kayu', [(s*.075, -.31, .115+up), (s*.13, -.312, .125+up*.3), (s*.195, -.285, .11-up*.4)], .011, h)
    ball(kulit, .035, (0, -.322, -.05), par=h)
    if mood == 'nyanyi': mulut = ball('hitam', .045, (0, -.29, -.155), (.8, .4, 1.1), par=h)
    else:
        k = {'polos': .008, 'takut': -.012, 'sedih': -.02}[mood]; tube('merah', [(-.05, -.302, -.155+k), (0, -.31, -.16-k), (.05, -.302, -.155+k)], .009, h)
    if mood == 'sedih':
        for s in (-1, 1): ball(mat('air', (.35, .65, .8), .05, var=0, bump=0), .02, (s*.15, -.3, -.12), (1, .6, 1.7), par=h)
    _muka[h.name] = (mata, mulut)
def anak(loc, rz=0, mood='polos', pose=((.2, .25), (.2, .25)), tunduk=0, toleh=0, s=1):
    """Runa"""
    b = empty(loc, rz, s=s)
    for x in (-.09, .09): ball('kayu', .085, (x, -.04, .06), (.9, 1.35, .75), par=b)
    lathe('gaun', [(.34, .08), (.31, .25), (.23, .5), (.19, .68), (.17, .8), (.1, .84)], par=b, fold=.07)
    lathe('merah', [(.345, .1), (.337, .15)], par=b, fold=.07); lathe('emas', [(.198, .5+.13), (.196, .665)], par=b)
    # celemek linen dengan sulaman wajik
    for i in range(5):
        z = .2+i*.085; y = -(.362-(z-.1)*.27); box('linen', (.23-.012*i, .02, .1), (0, y, z), (-.23, 0, 0), b, .005)
    for i in range(-2, 3): box('merah', (.03, .012, .03), (i*.045, -.35, .2), (0, math.pi/4, 0), b, 0)
    ll = lengan(b, -1, 'gaun', .74, pose[0]); lr = lengan(b, 1, 'gaun', .74, pose[1])
    lathe('merah', [(.27, .69), (.24, .78), (.14, .86), (.1, .88)], par=b, fold=.05); ball('emas', .035, (0, -.235, .775), (1, .5, 1), par=b)
    h = empty((0, 0, 1.13), par=b, rot=(tunduk, 0, toleh)); box('kulit', (.6, .56, .56), par=h, bevel=.17)
    # rambut: tempurung + poni + kepang
    ball('rambut', .345, (0, .085, .075), (1.02, .92, .92), par=h); ball('rambut', .33, (0, .1, -.07), (1, .8, .85), par=h)
    for i in range(-4, 5): ball('rambut', .085, (i*.062, -.262+abs(i)*.012, .225-abs(i)*.012), (.62, .6, 1.15), (0, i*-.1, 0), h)
    for sd in (-1, 1):
        for i in range(7): ball('rambut', .083-.005*i, (sd*(.315+.012*math.sin(i)), -.05-.02*i, -.08-.085*i), (1, .9, .8), (0, 0, (i % 2-.5)*1), h)
        ball('merah', .055, (sd*.315, -.18, -.665), (1.1, 1, .6), par=h); cone('rambut', .025, .055, .09, (sd*.315, -.18, -.775), par=h)
    # mahkota rowan
    for i in range(16):
        a = i/16*2*math.pi; ball('merah' if i % 2 else 'cemara', .034, (.325*math.cos(a), .03+.325*math.sin(a), .235), (1, 1, 1 if i % 2 else .6), par=h, seg=12)
    wajah(h, mood); SENDI[b.name] = dict(h=h, l=ll, r=lr, mata=_muka[h.name][0], mulut=_muka[h.name][1]); return b
def warga(loc, rz=0, warna='merah', kepala='tudung', mood='polos', s=1.25, pose=((.1, .2), (.1, .2)), tunduk=0):
    b = empty(loc, rz, s=s); lathe(warna, [(.33, 0), (.3, .25), (.24, .55), (.2, .78), (.1, .84)], par=b, fold=.08)
    lathe('kayu', [(.232, .52), (.225, .57)], par=b); ll = lengan(b, -1, warna, .74, pose[0], kulit='kulit2'); lr = lengan(b, 1, warna, .74, pose[1], kulit='kulit2')
    h = empty((0, 0, 1.12), par=b, rot=(tunduk, 0, 0)); box('kulit2', (.56, .53, .55), par=h, bevel=.16)
    if kepala == 'tudung':
        ball('linen', .36, (0, .07, .05), (1, .92, 1.02), par=h); lathe('linen', [(.3, -.42), (.27, -.3), (.24, -.2)], par=h, fold=.05)
    elif kepala == 'topi':
        ball('kayu', .32, (0, .1, .04), (1, .95, .95), par=h); cone('kayu', .46, .44, .035, (0, 0, .2), par=h); cone('kayu', .29, .2, .26, (0, 0, .22), par=h, bevel=.03); lathe('merah', [(.295, .235), (.285, .285)], par=h)
    else: cone('merah', .33, .02, .62, (0, .06, .1), (-.35, 0, 0), h); ball('kayu', .31, (0, .06, .02), par=h)
    wajah(h, mood, 'kulit2'); SENDI[b.name] = dict(h=h, l=ll, r=lr, mata=_muka[h.name][0], mulut=_muka[h.name][1]); return b
def lilin(loc, par=None, h=.14, r=.03, cahaya=0):
    cone('lilin', r, r*.9, h, loc, par=par, seg=12); ball('api', r*.62, (loc[0], loc[1], loc[2]+h+r*1.2), (1, 1, 2), par=par, seg=12)
    if cahaya: light('POINT', (loc[0], loc[1], loc[2]+h+.12), cahaya, (1, .52, .2), .05, par=par)
def toples(loc, par=None, s=1, nyala=True, cahaya=0):
    """kenangan: inti arwah di dalam kaca"""
    e = empty(loc, R.random()*6, par, s); g = mat('kaca', (.5, .8, .7), .05, var=0, bump=0); b = g.node_tree.nodes.get('Principled BSDF') or [x for x in g.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'][0]
    b.inputs['Alpha'].default_value = .16
    lathe(g, [(.09, 0), (.115, .03), (.12, .2), (.075, .27), (.075, .3)], par=e, seg=20); cone('kayu_m', .07, .085, .055, (0, 0, .285), par=e, seg=16)
    lathe('emas', [(.08, .265), (.08, .285)], par=e, seg=16)
    if nyala:
        ball('arwah', .042, (0, 0, .13), (1, 1, 1.25), par=e, seg=12); tube('arwah_j', [(0, 0, .13), (.05, .03, .1), (.05, -.04, .06), (-.04, -.04, .05), (-.05, .03, .1), (0, .02, .2)], .009, e, .002)
    if cahaya: light('POINT', (0, 0, .15), cahaya, (.2, 1, .65), .08, par=e)
    return e
def penukar(loc, rz=0, s=1, condong=.12, toples_tangan=True):
    """Sang Penukar: topeng kayu pucat, tanduk rusa berlilin, jubah penuh kunci & toples"""
    b = empty(loc, rz, s=s); lathe('jubah', [(.95, 0), (.75, .3), (.55, 1), (.47, 1.6), (.5, 2), (.42, 2.2), (.18, 2.32)], par=b, seg=88, fold=.1, nf=13)
    for i in range(26):  # kerah bulu gagak
        a = i/26*2*math.pi; cone('jubah', .1, .005, .5, (.3*math.cos(a), .3*math.sin(a), 2.28), (0, 2.25+.15*(i % 3), a), b, seg=6)
    tube('emas', [(-.42, -.28, 2.0), (-.2, -.56, 1.72), (.2, -.56, 1.72), (.42, -.28, 2.0)], .014, b)
    for i in range(5):
        x = -.24+.12*i
        if i % 2: ball('arwah', .038, (x, -.55, 1.56), par=b); lathe('emas', [(.045, 1.6), (.03, 1.64)], (x, -.55, 0), par=b, seg=12)
        else: tube('emas', [(x, -.55, 1.7), (x, -.56, 1.5)], .011, b); box('emas', (.05, .012, .035), (x+.02, -.56, 1.5), par=b, bevel=.004)
    h = empty((0, -.1, 2.5), par=b, rot=(condong, 0, 0)); SENDI[b.name] = dict(h=h); ball('jubah', .36, (0, .13, .1), (1, 1, 1.15), par=h)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1)
    for v in bm.verts:
        t = v.co.z; k = 1 if t > 0 else 1+.55*t; v.co = Vector((v.co.x*.27*k, v.co.y*.2-.17-(.05*max(0, -t)), t*.43))
    _obj(bm, 'topeng', par=h)
    for sd in (-1, 1):
        ball('hitam', .085, (sd*.11, -.335, .06), (1.05, .4, .72), (0, sd*.3, 0), h); ball('arwah', .02, (sd*.105, -.372, .055), par=h, seg=12)
        tube('topeng', [(sd*.03, -.385, .1), (sd*.11, -.385, .155), (sd*.21, -.32, .15)], .02, h); tube('merah', [(sd*.12, -.352, -.01), (sd*.115, -.35, -.1), (sd*.09, -.345, -.19)], .009, h, .003)
        T = [(sd*.13, -.08, .36), (sd*.32, -.04, .62), (sd*.62, -.05, .78), (sd*.7, -.1, 1.15)]; tube('tulang', T, .045, h, .018)
        for a, c in (((sd*.27, -.05, .57), (sd*.2, -.16, .92)), ((sd*.49, -.05, .73), (sd*.45, -.14, 1.1)), ((sd*.62, -.06, .86), (sd*.92, -.1, 1.02))):
            tube('tulang', [a, ((a[0]+c[0])/2+sd*.05, a[1], (a[2]+c[2])/2-.03), c], .03, h, .014); lilin(c, h, .11, .026)
        lilin(T[-1], h, .11, .026)
    cone('topeng', .045, .02, .2, (0, -.38, -.1), (.12, 0, 0), h, seg=4)
    tube('hitam', [(-.1, -.345, -.2), (0, -.375, -.235), (.1, -.345, -.2)], .012, h)
    for i in range(-2, 3): box('hitam', (.006, .012, .04), (i*.035, -.36, -.225+abs(i)*.008), par=h, bevel=0)
    light('POINT', (0, -.5, .95), 28, (1, .5, .18), .3, par=h)
    for sd in (-1, 1):  # tangan kayu panjang
        S, E_, H = Vector((sd*.42, -.1, 2.02)), Vector((sd*.66, -.55, 1.5)), Vector((sd*.24, -1.02, 1.42))
        tube('jubah', [S, S.lerp(E_, .5), E_], .13, b, .15); tube('topeng', [E_, H], .04, b, .032); ball('topeng', .065, H, (1.1, 1.2, .5), par=b)
        for f in range(4):
            q = H+Vector((-sd*(.0+.02*f), -.02-.035*f+.06, 0)); tube('topeng', [q, q+Vector((-sd*.1, -.04, .055)), q+Vector((-sd*.15, -.05, .16))], .015, b, .008)
    if toples_tangan: toples((0, -1.1, 1.42), b, 1.35, cahaya=22)
    return b

# ---------- DUNIA ----------
def rumah(loc, rz=0, w=3, d=3, t=2, lt=2.2, miring=0, nyala=.7, s=1, jendela='jendela'):
    b = empty(loc, s=s, rot=(miring*.6, miring, rz)); box('batu', (w, d, t), (0, 0, t/2), par=b, bevel=.05)
    W, D = w+.5, d+.5; box('plester', (W, D, lt), (0, 0, t+lt/2), par=b, bevel=.02)
    for z in (t, t+lt*.52, t+lt):
        for y in (-1, 1): box('kayu', (W+.12, .14, .16), (0, y*D/2, z), par=b)
        for x in (-1, 1): box('kayu', (.14, D+.12, .16), (x*W/2, 0, z), par=b)
    n = 4
    for i in range(n+1):
        for y in (-1, 1): box('kayu', (.13, .12, lt), (-W/2+W*i/n, y*D/2, t+lt/2), par=b)
        for x in (-1, 1): box('kayu', (.12, .13, lt), (x*W/2, -D/2+D*i/n, t+lt/2), par=b)
    for s_ in (-1, 1): box('kayu', (.11, .1, lt*.68), (s_*W*.375, -D/2-.01, t+lt*.27), (0, s_*.75, 0), b)
    H = W*.92; z0 = t+lt
    bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-W/2, -D/2, z0), (W/2, -D/2, z0), (0, -D/2, z0+H), (-W/2, D/2, z0), (W/2, D/2, z0), (0, D/2, z0+H))]
    for f in ((0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2)): bm.faces.new([v[i] for i in f])
    _obj(bm, 'plester', par=b, smooth=False)
    ang = math.atan2(H, W/2); L = math.hypot(H, W/2)+.35; rows = 9
    for sd in (-1, 1):  # sirap berjajar
        for r in range(rows):
            u = (r+.5)/rows; x = sd*(W/2+.2)*(1-u); z = z0-.32+(H+.4)*u
            for k in range(6): box('atap', (L/rows*1.35, (D+.7)/6*.97, .07), (x+R.uniform(-.02, .02), -(D+.7)/2+(D+.7)/6*(k+.5), z+.09+R.uniform(-.015, .015)), (0, sd*(ang)+R.uniform(-.04, .04)+(-sd*.07), 0), b, .012)
    for sd in (-1, 1): box('kayu', (math.hypot(H, W/2)+.3, .1, .17), (sd*W/4, -D/2-.32, z0+H/2-.02), (0, sd*ang, 0), b)
    box('batu', (.45, .45, 1.6), (W*.27, D*.1, z0+H*.75), par=b)
    def win(x, z, ww=.5, hh=.72):
        on = R.random() < nyala; box(jendela if on else 'hitam', (ww, .05, hh), (x, -D/2-.03, z), par=b, bevel=0)
        for dx in (-ww/2, 0, ww/2): box('kayu', (.055, .09, hh+.08), (x+dx, -D/2-.05, z), par=b, bevel=.008)
        for dz in (-hh/2, 0, hh/2): box('kayu', (ww+.1, .09, .055), (x, -D/2-.05, z+dz), par=b, bevel=.008)
        if on: light('POINT', (x, -D/2-.45, z), 9, (1, .5, .16) if jendela == 'jendela' else (.2, 1, .6), .2, par=b)
    win(-W*.25+.02, t+lt*.55); win(W*.25, t+lt*.55); win(0, z0+H*.3, .42, .6)
    box('kayu_m', (.85, .1, 1.55), (-w*.2, -d/2-.03, .78), par=b); lathe('emas', [(.04, 0), (.04, .03)], (-w*.2+.3, -d/2-.12, .8), (math.pi/2, 0, 0), b, 12)
    return b
def gereja(loc, s=1):
    b = empty(loc, s=s); box('batu', (4, 4, 11), (0, 0, 5.5), par=b); cone('atap', 3.1, 0, 10, (0, 0, 11), (0, 0, math.pi/4), b, 4, smooth=False); box('batu', (5, 9, 6), (0, 5, 3), par=b)
    for x in (-1.8, 1.8):
        for y in (-1.8, 1.8): cone('atap', .55, 0, 3.4, (x, y, 11), par=b, seg=6, smooth=False)
    box('jendela', (.8, .1, 2.2), (0, -2.02, 8), par=b, bevel=0); cone('jendela', .56, 0, .9, (0, -2.0, 9.1), (0, 0, math.pi/4), b, 4)
    box('emas', (.1, .1, 1.5), (0, 0, 21.4), par=b); box('emas', (.8, .1, .1), (0, 0, 21.7), par=b)
def cemara(loc, h=6):
    cone('kayu', .16, .1, h*.3, loc, seg=8)
    for i in range(5): u = i/5; cone('cemara', h*.24*(1-u*.8), .03, h*.36, (loc[0]+R.uniform(-.05, .05), loc[1], loc[2]+h*(.15+u*.68)), (R.uniform(-.06, .06), R.uniform(-.06, .06), R.random()*3), seg=11, smooth=False)
def pohon_mati(loc, h=6, seed=1):
    r = random.Random(seed)
    def cab(p, d, L, rad, n):
        q = p+d*L; mid = p.lerp(q, .5)+Vector((r.uniform(-1, 1), r.uniform(-1, 1), 0))*L*.14; tube('kayu', [p, mid, q], rad, r2=rad*.55)
        if n:
            for _ in range(3 if n > 1 else 2): cab(q if r.random() < .6 else mid, (d+Vector((r.uniform(-1, 1), r.uniform(-.8, .8), r.uniform(-.25, .5)))).normalized(), L*r.uniform(.55, .75), rad*.55, n-1)
    cab(Vector(loc), Vector((.08, 0, 1)), h*.42, h*.04, 4)

def dunia_langit(col=(.012, .028, .042), kuat=1):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    b = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND') if any(n.type == 'BACKGROUND' for n in w.node_tree.nodes) else None
    b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = kuat
def atur_render(samples=40, pct=100):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = samples; c.use_denoising = True; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 8
    c.sample_clamp_indirect = 3; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; s.render.resolution_x = 1080; s.render.resolution_y = 1920; s.render.resolution_percentage = pct
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .5
def render(path, samples=40, pct=100):
    atur_render(samples, pct); bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)
