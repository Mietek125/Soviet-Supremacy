"""Wieza cisnien (USA, beta), drugi i trzeci screen Mietka (kierunki 0 i 4). Nowy model, niezalezny od b-u-silo.
blender.exe -b --factory-startup --python wieza_cisnien.py -- <katalog> [zapisz.blend]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); R = 26.
zb = material('zbiornik', C(128, 130, 140), .3, .12, None, .25, .4); zebro = material('zebro', C(44, 45, 50), .3, .3, None, .3, .5); ob = material('obrecz', C(140, 144, 150), .3, .2, None, .5, .38)
kop = material('kopula', C(172, 174, 180), .22, .12, None, .3, .33); noga = material('noga', C(200, 210, 212), .25, .2, None, .15, .4); ciem = material('ciemny', C(14, 14, 18), .3, .3); cien = material('dysk', C(134, 136, 142), .25, .2, None, .2, .45)
krat = material('podest', C(124, 122, 128), .3, .1, (3, .9, .5)); drut = material('drabina', C(108, 118, 128), .2, .4, None, .3, .45); strona = material('ow_side', C(30, 60, 220), .1, .4)
def obrotowa(n, prof, mat, k=48, mtx=None):      # bryla obrotowa z profilu (r, z), gladka
    v = [(r*math.cos(2*math.pi*i/k), r*math.sin(2*math.pi*i/k), z) for r, z in prof for i in range(k)]; m = len(prof)
    f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(m-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((m-1)*k, m*k))]
    o = siatka(n, v, f, mat, mtx); [setattr(q, 'use_smooth', True) for q in o.data.polygons]; o.data.set_sharp_from_angle(angle=math.radians(40)); return o
def rura(n, pts, r, mat, k=14):
    for i in range(len(pts)-1): pret('%s%d' % (n, i), pts[i], pts[i+1], r, mat, k)
    for i, p in enumerate(pts): obrotowa('%s_k%d' % (n, i), [(r*math.sin(t), -r*math.cos(t)) for t in np.linspace(.15, math.pi-.15, 7)], mat, k, M.Translation(p))
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, None, f)
W3 = lambda r, w, z: (r*math.cos(math.radians(w)), r*math.sin(math.radians(w)), z)
graniasto('podest', [(-37, -16), (-26, -16), (-26, -38), (-16, -38), (-16, -49), (8, -49), (8, -38), (22, -38), (22, -16), (32, -16), (32, 16), (22, 16), (22, 38), (8, 38), (8, 49), (-16, 49), (-16, 38), (-26, 38), (-26, 16), (-37, 16)], 0, 1.6, krat)
obrotowa('plaszcz', [(R-3, 50), (R, 52), (R, 98)], zb); obrotowa('dno', [(8, 45), (R-2, 51)], ciem)
for i in range(20): klocek('zebro%d' % i, R-.4, R+.9, -.75, .75, 57, 93, zebro, obrot(i*18+5)); [klocek('wspornik%d_%d' % (i, z), R, R+3.1, -.6, .6, z, z+7, ob, obrot(i*18+5)) for z in (50.5, 92)]
for z in (50, 91.5):
    for g in (0, 5.6): luk('obrecz%d_%d' % (z, g*10), R-.5, R+3, 0, 359.9, z+g, z+g+2.2, ob, 60, .6)
    luk('obrecz_tlo%d' % z, R-.5, R+1.2, 0, 359.9, z, z+7, zebro, 60)
obrotowa('kopula', [(R-1.2, 97)]+[(18.5+6.6*math.cos(t), 100+8.2*math.sin(t)) for t in np.linspace(-.25, math.pi/2, 10)]+[(18, 107.4)], kop, 60)
obrotowa('dysk', [(18.2, 106), (18.2, 107.8), (2, 109.2)], cien, 60); luk('rowek', 17.6, 18.8, 0, 359.9, 107, 108.4, zebro, 60)
for x in np.arange(-15.6, 16, 3.1):
    for y in np.arange(-15.6, 16, 3.1):
        r, w = math.hypot(x, y), math.degrees(math.atan2(abs(y), x))
        if 8.5 < r < 16.6 and 28 < w < 128: B('guz%.0f_%.0f' % (x*10, y*10), x-.85, x+.85, y-.85, y+.85, 107.5, 109.7, kop, .3)
luk('ow_kolnierz', 5.6, 8.6, 75, 330, 108, 110.4, strona, 30, .5)
rura('szyjka', [(0, 0, 108), (0, 0, 111.5), (13, 1, 111), (21, 1.5, 107.5), (27.5, 2, 98), (28.5, 2, 86)], 4.2, kop)
# lej na boku zbiornika
d = V((.69, -.03, .71)).normalized(); mt = M.Translation((17.2, -3.1, 7.8)) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); obrotowa('lej', [(4.5, 0), (11.8, 19.5), (12.7, 19.5), (12.7, 20.6), (11.3, 20.6), (8.6, 12)], zebro, 36, mt); obrotowa('lej_dno', [(6, 11), (8.8, 12.6)], ciem, 24, mt)
# szesc nog: po trzy z kazdej strony, luki na drabine i lej
for i, w in enumerate((-137, -94, -52, 50, 92, 134)):
    t = obrot(w); g, k, s = V((26, 0, 50)), V((41, 0, 32)), V((41, 0, 1)); q = lambda p: tuple(t @ p)
    for y in (-1.6, 1.6): pret('noga%d_g%d' % (i, y), q(g+V((0, y, 0))), q(k+V((0, y, 0))), 1.5, noga); pret('noga%d_d%d' % (i, y), q(k+V((0, y, 0))), q(s+V((0, y, 0))), 1.35, noga)
    klocek('noga%d_kolano' % i, 38.6, 43.4, -3, 3, 29.6, 34.4, noga, t, 1); klocek('noga%d_stopa' % i, 38.4, 43.6, -3, 3, 1, 4.6, noga, t, .8); klocek('noga%d_zacz' % i, 24.5, 29, -3, 3, 47.5, 51.5, noga, t, .8); klocek('noga%d_rdzen' % i, 40.2, 41.8, -1, 1, 4, 30, zebro, t)
# drabina z koszem
pl = [W3(31.5, w, 0) for w in (157, 171, 185, 201)]
for i, (x, y, _) in enumerate(pl): pret('dr_pion%d' % i, (x, y, 32 if i in (0, 3) else 50), (x, y, 103), .6, drut, 6); pret('dr_uchwyt%d' % i, (x, y, 103), W3(23, (157, 171, 185, 201)[i], 104), .6, drut, 6)
for j, z in enumerate((57, 67, 77, 87, 97, 103)): [pret('dr_szczebel%d_%d' % (j, i), (*pl[i][:2], z), (*pl[i+1][:2], z), .55, drut, 6) for i in range(3)]
bpy.context.view_layer.update()
for o in SC.objects: o.matrix_world = obrot(-120) @ o.matrix_world      # drabinka w strone fabryki (w kierunku 0 fabryka jest z prawej u gory, kat 60)
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
