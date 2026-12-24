"""Carousel @gravel_cindul (gaya KCIC) - builder HTML.

Pakai dari build script per carousel:
    import sys; sys.path.insert(0, '<skill>/scripts'); from gravel_lib import build
    build(slides, 'carousel.html', fonts_dir='<skill>/fonts')
lalu: node <skill>/scripts/render.js carousel.html <outdir> <n>

Semua slide 1080x1350 dijejer horizontal dalam satu halaman, supaya garis
doodle lime nyambung mulus dari slide 1 sampai terakhir.

Field per slide (dict), semua opsional kecuali bg:
  bg          path foto latar (relatif ke file html)
  pos         object-position, default '50% 50%'
  blur        True = latar diblur + digelapkan (buat slide data / penutup)
  tag         label kecil lime letter-spaced di atas judul
  title       judul Luckiest Guy lime (boleh <br>)
  size        ukuran judul px (default 180; 2 kata panjang ~140)
  title2      baris judul kedua warna putih
  size2       ukuran title2 (default size*0.55)
  desc        deskripsi putih Inter 800 (boleh <br>)
  top         posisi atas blok judul (default 110)
  icons       [(kind, x, y, scale)]  kind: star bolt sun flag pin drops coffee camera
  stickers    [dict(text, x, y, rot=-4, style='lime'|'white'|'red', size=44)]
  photos      [dict(src, x, y, w, h, rot=0)]   foto tempel: frame putih + outline hitam
  cuts        [dict(src, x, y, w, rot=0)]      cut-out PNG transparan: outline putih+hitam
  swipe       True = tulisan "SWIPE ->" kanan bawah (cover)
  route       dict(points=[[lat,lon],...], x, y, w, h, rot=0, sw=12)  rute GPX jadi doodle lime
              (titik start putih, finish lime). points dari load_gpx().
  html        HTML bebas tambahan (koordinat relatif slide)
"""
import math
import random

W, H = 1080, 1350
LIME = '#C8F031'


def _wob(points, j, rnd):
    return 'M' + ' L'.join(f'{x + rnd.uniform(-j, j):.0f},{y + rnd.uniform(-j, j):.0f}' for x, y in points)


def route_path(n, base=1200, seed=7):
    """Garis doodle bergelombang sepanjang n slide."""
    rnd = random.Random(seed)
    pts, x = [], -40
    while x < W * n + 40:
        pts.append((x, base - 25 * math.sin(x / 380) - 14 * math.sin(x / 140 + 2)))
        x += 26
    return _wob(pts, 7, rnd)


def doodle(d, sw=12):
    """Path lime dengan outline hitam tebal + bayangan hitam offset."""
    blk = f'fill="none" stroke="#000" stroke-width="{sw + 14}" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{d}" {blk} transform="translate(7,7)"/><path d="{d}" {blk}/>'
            f'<path d="{d}" fill="none" stroke="{LIME}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def icon(kind, cx, cy, s=1.0):
    st = 'stroke="#000" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
    if kind == 'coffee':
        body = (f'<path d="M-45,-30 L45,-30 L35,45 L-35,45 Z" fill="{LIME}" {st}/><path d="M45,-10 q35,0 30,25 q-5,22 -35,18" fill="none" {st}/>'
                f'<path d="M-20,-50 q-10,-15 0,-30 M5,-50 q-10,-15 0,-30" fill="none" {st}/>')
    elif kind == 'camera':
        body = (f'<rect x="-60" y="-35" width="120" height="80" rx="14" fill="{LIME}" {st}/><rect x="-25" y="-52" width="50" height="22" rx="6" fill="{LIME}" {st}/>'
                f'<circle cx="0" cy="5" r="24" fill="#fff" {st}/>')
    elif kind == 'star':
        p = []
        for i in range(10):
            r = 50 if i % 2 == 0 else 20
            a = math.pi / 5 * i - math.pi / 2
            p.append(f'{r * math.cos(a):.0f},{r * math.sin(a):.0f}')
        body = f'<polygon points="{" ".join(p)}" fill="{LIME}" {st}/>'
    elif kind == 'bolt':
        body = f'<polygon points="10,-60 -30,5 0,5 -12,60 32,-10 2,-10" fill="{LIME}" {st}/>'
    elif kind == 'sun':
        rays = ''.join(f'<path d="M{48 * math.cos(a):.0f},{48 * math.sin(a):.0f} L{75 * math.cos(a):.0f},{75 * math.sin(a):.0f}" {st}/>'
                       for a in [i * math.pi / 4 for i in range(8)])
        body = (f'{rays}<circle r="38" fill="{LIME}" {st}/><circle cx="-12" cy="-6" r="4" fill="#000"/><circle cx="12" cy="-6" r="4" fill="#000"/>'
                f'<path d="M-14,10 q14,14 28,0" fill="none" {st}/>')
    elif kind == 'flag':
        body = f'<path d="M-30,60 L-30,-60" fill="none" {st}/><path d="M-30,-60 L45,-45 L-30,-15 Z" fill="{LIME}" {st}/>'
    elif kind == 'pin':
        body = f'<path d="M0,60 C-50,0 -45,-55 0,-55 C45,-55 50,0 0,60 Z" fill="{LIME}" {st}/><circle cx="0" cy="-15" r="14" fill="#fff" {st}/>'
    elif kind == 'drops':
        body = ''.join(f'<path d="M{dx},-25 q-14,22 0,30 q14,-8 0,-30 Z" fill="{LIME}" {st}/>' for dx in (-25, 0, 25))
    else:
        raise ValueError(kind)
    shadow = body.replace(LIME, '#000').replace('#fff', '#000')
    return f'<g transform="translate({cx},{cy}) scale({s})"><g transform="translate(6,6)">{shadow}</g>{body}</g>'


def load_gpx(path, n=1500):
    """Baca .gpx (urutan time/ele bebas) -> list [lat, lon] yang sudah dijarangkan."""
    import re
    t = open(path).read()
    pts = [(float(a), float(b)) for a, b in re.findall(r'<trkpt lat="([-\d.]+)" lon="([-\d.]+)"', t)]
    step = max(1, len(pts) // n)
    return pts[::step] + [pts[-1]]


def route_svg(r, ox=0):
    """Rute GPX dipas ke kotak (x,y,w,h) slide, proporsi dijaga, bisa diputar."""
    pts = r['points']
    lat0 = math.radians(sum(p[0] for p in pts) / len(pts))
    xy = [(p[1] * math.cos(lat0), -p[0]) for p in pts]
    a = math.radians(r.get('rot', 0))
    xy = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in xy]
    xs, ys = [p[0] for p in xy], [p[1] for p in xy]
    sc = min(r['w'] / (max(xs) - min(xs)), r['h'] / (max(ys) - min(ys)))
    cx = r['x'] + (r['w'] - (max(xs) - min(xs)) * sc) / 2
    cy = r['y'] + (r['h'] - (max(ys) - min(ys)) * sc) / 2
    q = [(ox + cx + (x - min(xs)) * sc, cy + (y - min(ys)) * sc) for x, y in xy]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in q)
    (sx, sy), (ex, ey) = q[0], q[-1]
    dot = lambda x, y, c: (f'<circle cx="{x + 6:.0f}" cy="{y + 6:.0f}" r="22" fill="#000"/>'
                           f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{c}" stroke="#000" stroke-width="8"/>')
    return doodle(d, r.get('sw', 12)) + dot(ex, ey, LIME) + dot(sx, sy, '#fff')


def css(fonts_dir):
    return f"""
@font-face{{font-family:Lucky;src:url({fonts_dir}/LuckiestGuy.ttf)}}
@font-face{{font-family:InterV;src:url({fonts_dir}/Inter.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{height:{H}px;background:#111;position:relative;overflow:hidden;font-family:InterV,Inter,sans-serif}}
.abs{{position:absolute}}
.bg{{position:absolute;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.bg img{{width:100%;height:100%;object-fit:cover;display:block}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.1) 42%,rgba(0,0,0,.08) 60%,rgba(0,0,0,.55) 100%)}}
.tag{{font-size:30px;font-weight:800;letter-spacing:6px;color:{LIME};text-shadow:0 2px 10px rgba(0,0,0,.9)}}
.big{{font-family:Lucky;color:{LIME};line-height:.92;-webkit-text-stroke:12px #000;paint-order:stroke fill;text-shadow:9px 9px 0 #000}}
.desc{{font-size:46px;font-weight:800;color:#fff;line-height:1.2;text-shadow:0 3px 14px rgba(0,0,0,.95),0 0 3px rgba(0,0,0,.7)}}
.foot{{font-size:32px;font-weight:800;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.9)}}
.stk{{position:absolute;font-family:Lucky;padding:14px 26px 6px;border:6px solid #000;box-shadow:8px 8px 0 #000;white-space:nowrap;line-height:1}}
.stk.lime{{background:{LIME};color:#000}}.stk.white{{background:#fff;color:#000}}.stk.red{{background:#E8392B;color:#fff}}
.photo{{position:absolute;border:12px solid #fff;outline:6px solid #000;box-shadow:12px 12px 0 #000;object-fit:cover}}
.cut{{position:absolute;filter:drop-shadow(6px 0 0 #fff) drop-shadow(-6px 0 0 #fff) drop-shadow(0 6px 0 #fff) drop-shadow(0 -6px 0 #fff)
      drop-shadow(4px 0 0 #000) drop-shadow(-4px 0 0 #000) drop-shadow(0 4px 0 #000) drop-shadow(0 -4px 0 #000) drop-shadow(9px 9px 0 #000)}}
"""


def build(slides, out_html, fonts_dir='fonts', handle='@gravel_cindul', seed=7, line=True):
    n = len(slides)
    h = [f'<html><head><meta charset="utf-8"><style>{css(fonts_dir)}body{{width:{W * n}px}}</style></head><body>']
    for i, s in enumerate(slides):
        extra = 'filter:blur(24px) brightness(.45);transform:scale(1.15)' if s.get('blur') else ''
        h.append(f'<div class="bg" style="left:{i * W}px"><img src="{s["bg"]}" style="object-position:{s.get("pos", "50% 50%")};{extra}"><div class="shade"></div></div>')
    h.append(f'<svg class="abs" style="left:0;top:0;opacity:.16;mix-blend-mode:overlay" width="{W * n}" height="{H}"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>')
    # gambar dulu (di bawah teks)
    for i, s in enumerate(slides):
        ox = i * W
        for p in s.get('photos', []):
            h.append(f'<img class="photo" src="{p["src"]}" style="left:{ox + p["x"]}px;top:{p["y"]}px;width:{p["w"]}px;height:{p["h"]}px;transform:rotate({p.get("rot", 0)}deg)">')
        for c in s.get('cuts', []):
            h.append(f'<img class="cut" src="{c["src"]}" style="left:{ox + c["x"]}px;top:{c["y"]}px;width:{c["w"]}px;transform:rotate({c.get("rot", 0)}deg)">')
    svg = [f'<svg class="abs" style="left:0;top:0" width="{W * n}" height="{H}">']
    if line:
        svg.append(doodle(route_path(n, seed=seed)))
    for i, s in enumerate(slides):
        if s.get('route'):
            svg.append(route_svg(s['route'], i * W))
    for i, s in enumerate(slides):
        for kind, x, y, sc in s.get('icons', []):
            svg.append(icon(kind, i * W + x, y, sc))
    svg.append('</svg>')
    h += svg
    for i, s in enumerate(slides):
        ox = i * W
        size = s.get('size', 180)
        blk = f'<div class="abs" style="left:{ox + 100}px;top:{s.get("top", 110)}px;width:{W - 160}px">'
        if s.get('tag'):
            blk += f'<div class="tag">{s["tag"]}</div>'
        if s.get('title'):
            blk += f'<div class="big" style="font-size:{size}px;margin-top:22px">{s["title"]}</div>'
        if s.get('title2'):
            blk += f'<div class="big" style="font-size:{s.get("size2", int(size * .55))}px;color:#fff;margin-top:14px">{s["title2"]}</div>'
        if s.get('desc'):
            blk += f'<div class="desc" style="margin-top:26px">{s["desc"]}</div>'
        h.append(blk + '</div>')
        for k in s.get('stickers', []):
            h.append(f'<div class="stk {k.get("style", "lime")}" style="left:{ox + k["x"]}px;top:{k["y"]}px;font-size:{k.get("size", 44)}px;transform:rotate({k.get("rot", -4)}deg)">{k["text"]}</div>')
        if s.get('swipe'):
            h.append(f'<div class="abs big" style="left:{ox + W - 330}px;top:1080px;font-size:54px;color:#fff;-webkit-text-stroke:9px #000;text-shadow:6px 6px 0 #000">SWIPE →</div>')
        if s.get('html'):
            h.append(f'<div class="abs" style="left:{ox}px;top:0;width:{W}px;height:{H}px">{s["html"]}</div>')
        h.append(f'<div class="abs foot" style="left:{ox + 100}px;top:1262px">{handle}</div>'
                 f'<div class="abs foot" style="left:{ox + W - 190}px;top:1262px;width:90px;text-align:right">{i + 1}/{n}</div>')
    h.append('</body></html>')
    open(out_html, 'w').write('\n'.join(h))
    return n
