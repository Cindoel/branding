"""Foto profil kanal. python profil.py a|b out.png piksel samples"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dunia import *
v, out, px, smp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
reset({'start': 50, 'end': 200}); dunia_langit((.008, .02, .026))
if v == 'a':   # Sang Penukar di depan purnama
    mat('bulan', (.3, .012, .012), emit=.8, fog=False); ball('bulan', 1.36, (0, 3, 2.98), (1, .1, 1), seg=96)
    penukar((0, 0, 0), 0, 1, .06, False); cam((0, -6.2, 2.75), (0, 0, 2.9), 84)
    light('AREA', (-1.8, -2.6, 3.4), 60, (1, .72, .45), 1.2, (0, -.2, 2.6)); light('AREA', (1.8, -1.6, 2), 34, (.15, 1, .62), 1, (0, -.2, 2.5))
else:          # Runa dan toples kenangan
    mat('bulan', (.02, .16, .13), emit=.8, fog=False); ball('bulan', .78, (0, 1.5, 1.12), (1, .1, 1), seg=96)
    anak((0, 0, 0), .1, 'polos', ((-1.05, -.05), (-1.05, -.05)), .1, 0); toples((.03, -.5, .4), s=1.2, cahaya=10); cam((0, -4.4, 1.0), (0, 0, 1.06), 96)
    light('AREA', (-1.6, -2.6, 2.2), 55, (1, .7, .45), 1.2, (0, 0, 1)); light('AREA', (1.5, 1, 2), 60, (.3, .9, .8), 1, (0, 0, 1))
atur_render(smp, 100); s = bpy.context.scene; s.render.resolution_x = s.render.resolution_y = px; s.render.filepath = out; bpy.ops.render.render(write_still=True)
