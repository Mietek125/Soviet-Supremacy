"""Silnik Tesli do rosyjskich pojazdow. blender -b --factory-startup --python silnik.py -- <katalog> <srednie|ciezkie> [plik.blend]
Pojazd patrzy w +X, silnik siedzi z tylu. Klatki 0-35: obrot 60-10*i; 36-71: 6 kierunkow co 60 st. na pochylosciach (zmierzone z e-r-*-siber). OD/DO ograniczaja klatki, DUZY=1 zblizenia."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); TYP = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto()
panc = material('pancerz', C(116, 122, 96), .4, .3, (8., 1.6, .3), .2, .5, .3); panc2 = material('pancerz_ciemny', C(104, 108, 82), .45, .3, (7., 1.6, .4), .2, .55, .35); stal = material('stal', C(128, 130, 126), .35, .35, None, .5, .3, .2)
miedz = material('miedz', C(196, 104, 50), .3, .5, None, .35, .35, .2); cer = material('ceramika', C(190, 184, 162), .2, .5, None, 0, .35, .1); cie = material('ciemny', C(24, 25, 26), .4, .5); kab = material('kabel', C(44, 44, 42), .3, .6, None, 0, .5); blask = swieci('blask', C(60, 150, 255), 1.5); blask2 = swieci('blask_jasny', C(170, 220, 255), 2.)
def skrzynia(n, x0, x1, y, z0, z1, sc, mat, faza=.5, zw=0):      # klocek ze scietymi rogami, zwezany do gory
    d = lambda q: [(x0+q, -y+sc), (x0+sc+q, -y+q), (x1-sc-q, -y+q), (x1-q, -y+sc), (x1-q, y-sc), (x1-sc-q, y-q), (x0+sc+q, y-q), (x0+q, y-sc)]
    v = [(*p, z0) for p in d(0)]+[(*p, z1) for p in d(zw)]; return siatka(n, v, [tuple(range(8))[::-1], tuple(range(8, 16))]+[(i, (i+1) % 8, (i+1) % 8+8, i+8) for i in range(8)], mat, None, faza)
skrzynia('Kadlub', -36, -24, 12.5, 2, 24, 2.5, panc2); skrzynia('Rama', -38, -23, 13.6, 1.6, 4.6, 2.5, stal, .4)
skrzynia('Oslona_dol', -38, -21.5, 15.6, 23.5, 27, 4, panc, .5); skrzynia('Oslona', -37.4, -21, 15, 27, 32, 4, panc, .6, 1.4); skrzynia('Oslona_gora', -35.6, -22.6, 13, 32, 35.4, 4, panc, .6, 2.4)
skrzynia('Wneka', -36.8, -35, 9.6, 5, 23, 1, cie, .2)
for i, y in enumerate((-6.2, 6.2)):              # dwie cewki w tylnej wnece
    m = M.Translation((-38.2, y, 0)); toczony('Cewka%d' % i, [(2.9, 5), (2.9, 18)], miedz, 16, mtx=m)
    for k in range(5): torus('Cewka%d_zwoj%d' % (i, k), 3.0, .75, 6.6+k*2.5, miedz, m, 16, 6)
    toczony('Cewka%d_izol' % i, [(3.6, 17.6), (3.8, 18.6), (2.2, 19.4), (3.2, 20.6), (2, 21.6), (0, 21.8)], cer, 14, mtx=m); toczony('Cewka%d_stopa' % i, [(4.2, 3.4), (4.2, 5), (2.8, 5.4)], cer, 14, mtx=m)
rura('Luk', [(-38.4, -4.4, 20), (-39.4, -2.4, 17.2), (-38.6, -.6, 20.4), (-39.6, 1.4, 16.8), (-38.6, 2.8, 19.6), (-38.4, 4.6, 19)], .75, blask2); kula('Rdzen', (-37.4, 0, 12), 3.3, blask)
klocek('Porecz', -42.4, -41, -10.5, 10.5, 9.4, 10.8, stal, None, .3)
for y in (-10, 10): rura('Porecz_wsp%d' % y, [(-41.7, y, 10), (-38, y, 10), (-35, y, 10)], .7, stal)
# mala cewka Tesli na pokrywie
g = M.Translation((-29.4, 0, 0)); toczony('Baza', [(5.6, 34.8), (5.6, 36.2), (4, 37)], cer, 18, mtx=g); toczony('Kolumna', [(3, 36), (3, 43)], miedz, 16, mtx=g)
for k in range(3): torus('Kolumna_zwoj%d' % k, 3.1, .8, 37.8+k*2, miedz, g, 18, 6)
torus('Toroid', 5.2, 2.2, 44.6, stal, g, 24, 10); toczony('Toroid_srodek', [(4.4, 44.6), (3, 45.6), (0, 46)], blask, 16, mtx=g)
for s in (-1, 1):                                 # kondensatory po bokach i kable
    m = M.Translation((-29.5, s*15.6, 0)); toczony('Kond%d' % s, [(0, 8), (3.4, 8.2), (3.6, 9), (3.6, 20), (3.2, 21.4), (1.2, 22), (1.2, 23.6), (0, 23.8)], stal, 16, mtx=m); toczony('Kond%d_pas' % s, [(3.8, 12), (3.9, 12.4), (3.9, 14.6), (3.8, 15)], cie, 16, mtx=m)
    rura('Kabel%d' % s, [(-29.5, s*15.6, 23.4), (-31, s*17.4, 28), (-31, s*13, 35), (-30, s*8, 37), (-29.6, s*5, 36)], .8, kab)
for i in range(4): klocek('Zeberko%d' % i, -23.9, -22.8, -9+i*5, -6+i*5, 8, 21, panc, None, .2)
if TYP == 'ciezkie':
    for o in list(SC.objects): o.location.x -= 29
cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', 3.3)), .12, .05); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5; root = wieszak(); root.rotation_mode = 'XYZ'
if len(a) > 2: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[2]))
if os.environ.get('DUZY'):
    root.rotation_euler.z = math.radians(125); root.location = (-17, 24, 0); zblizenie(OUT, cam, 24, 62); sys.exit()
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def ustaw(i): k, p = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); root.rotation_euler = (0, math.radians(p), math.radians(k))
przebiegi(OUT, TYP, [('s%02d' % i, i) for i in range(int(os.environ.get('OD', 0)), int(os.environ.get('DO', 72)), int(os.environ.get('CO', 1)))], ustaw, cien=False)
