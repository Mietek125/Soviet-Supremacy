"""Hangar z niebieskim dachem (USA, beta), pierwszy screen Mietka. x = os budynku (przod na -x), y = szerokosc.
blender.exe -b --factory-startup --python hangar.py -- <katalog> [zapisz.blend]. Boki niewidoczne na screenie sa dopowiedziane."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); OB = obrot(60)
kam = material('kamien', C(150, 152, 150), .4, .3, (2.2, 1.6, .55)); rama = material('rama', C(114, 128, 136), .4, .1, None, .2, .5); jasna = material('krawedz', C(160, 170, 176), .3, .3, None, .2, .45)
fiolet = material('rama_fiolet', C(128, 124, 140), .35, .15, None, .1, .5); ciemny = material('ciemny', C(20, 20, 24), .4, .4); drut = material('drut', C(150, 162, 172), .2, .5, None, .2, .45)
szklo = material('szklo', C(172, 206, 214), .4, .09, None, .1, .35); bialy = material('odblask', C(236, 250, 246), .1, .2); szkla = material('szklo_ciemne', C(70, 110, 145), .4, .15, None, .1, .3); siat = material('siatka_dachu', C(92, 122, 136), .3, .3); braz = material('szyba_przod', C(142, 138, 120), .35, .4, (2, 2, .4)); strona = material('ow_side', C(30, 60, 220), .15, .4); plyta = material('plyta', C(98, 108, 114), .4, .15, (3., 3., .5))
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, OB, f)
P = lambda n, p, z0, z1, m, f=0: graniasto(n, p, z0, z1, m, OB, f)
ZR = 72.
# sciany
B('sciana', -56, 72, -29, 29, 0, 56, kam); P('tyl', [(72, -24), (77, -18), (77, 18), (72, 24)], 0, 60, plyta, .8)
B('brama_tyl', 76.5, 78, -11, 11, 0, 34, ciemny); [B('brama_l%d' % i, 77.5, 78.6, -11, 11, 2+i*5, 5+i*5, plyta, .4) for i in range(6)]
for s in (-1, 1):
    n = 'bok%d_' % s; Y = lambda p, q: sorted((s*p, s*q))
    B(n+'naroze', -58, -49, *Y(24, 34), 0, 58, kam, .8); B(n+'naroze_listwa', -59, -57, *Y(33, 34.6), 0, 58, rama, .5); B(n+'szyba_naroze', -48, -40, *Y(29, 29.8), 20, 48, szkla)
    for i, x in enumerate((-36, -12, 12, 36, 62)):
        B(n+'filar%d' % i, x-3.5, x+3.5, *Y(28, 34), 0, 60, rama, .9); B(n+'stopa%d' % i, x-4.5, x+4.5, *Y(28, 37), 0, 5, plyta, .8)
    for i, x in enumerate((-24, 0, 24, 49)):
        B(n+'wneka%d' % i, x-8, x+8, *Y(28.6, 29.5), 6, 52, ciemny)
        for j in range(4): B(n+'zal%d_%d' % (i, j), x-8, x+8, *Y(29, 30.8), 9+j*5, 11.2+j*5, plyta, .4)
        B(n+'okno%d' % i, x-6.5, x+6.5, *Y(29.2, 30.2), 33, 47, szkla)
    for z, r in ((30, 1.5), (54, 1.8)): pret(n+'rura%d' % z, OB @ V((-48, s*33, z)), OB @ V((70, s*33, z)), r, plyta, 10)
    # belki dachu: plaski wierzch i skos na zewnatrz
    sk = [(-44, s*21), (66, s*21), (66, s*29), (-44, s*29)]; P(n+'belka', sk if s > 0 else sk[::-1], 58, ZR+2, rama, 1)
    v = [(x, s*y, z) for x in (-44, 66) for y, z in ((28, ZR+2), (36, ZR-7), (36, ZR-11), (28, ZR-11))]; f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0), (4, 5, 6, 7)]; siatka(n+'skos', v, f if s < 0 else [q[::-1] for q in f], rama if s < 0 else fiolet, OB)
    for i, (x, w, h) in enumerate(((-53, 8, 1), (-43, 8, 3.5), (-33, 8, 2), (36, 8, 2), (47, 9, 3.5), (58, 9, 2), (69, 9, 4))):      # schodkowe bloki na koncach belek
        B(n+'blok%d' % i, x, x+w, *Y(20, 34), 54, ZR+h, rama, 1.2); B(n+'listwa%d' % i, x-.2, x+1.3, *Y(20.5, 34.4), 56, ZR+h+.7, jasna, .3)
# kolnierz z przodu: dziob
dz = [(-50, 34), (-61, 32), (-78, 5), (-78, -5), (-61, -32), (-50, -34)]; wn = [(-50, 22), (-56, 21), (-70, 2.5), (-70, -2.5), (-56, -21), (-50, -22)]
for i in range(5): P('kolnierz%d' % i, [dz[i], dz[i+1], wn[i+1], wn[i]], ZR-14, ZR+1, rama, .9)
for i in range(1, 4): p, q = dz[i], dz[i+1]; pret('kolnierz_kraw%d' % i, OB @ V((wn[i][0], wn[i][1], ZR+1.3)), OB @ V((wn[i+1][0], wn[i+1][1], ZR+1.3)), .8, jasna)
pol = lambda r0, r1, z0, z1, m, n, ks=1.: P(n, [(-54+r1*math.cos(t)*ks, r1*math.sin(t)) for t in np.radians(np.linspace(90, 270, 19))]+[(-54+r0*math.cos(t)*ks, r0*math.sin(t)) for t in np.radians(np.linspace(270, 90, 19))], z0, z1, m, .5)
pol(18, 27, ZR-21, ZR-13, fiolet, 'podbicie')
# klatka pod dziobem
pol(2, 17.5, 0, ZR-21, ciemny, 'wnetrze')
for i, z in enumerate((0, 15.5, 31, 44.5)): pol(21, 24, z, z+2.6, drut, 'klatka_poz%d' % i)
for i in range(9): t = math.radians(98+i*20.5); x, y = -54+23*math.cos(t), 23*math.sin(t); pret('klatka_pion%d' % i, OB @ V((x, y, 0)), OB @ V((x, y, ZR-18)), 1.25, drut, 8)
# szklany dach: polkolisty, z siatka
luk_y = [(-20, ZR-6), (-13.5, ZR+1.6), (-8, ZR+4), (0, ZR+5), (8, ZR+4), (13.5, ZR+1.6), (20, ZR-6)]
def pas(n, x0, x1, m, pod=0, k0=0, k1=6):
    p = luk_y[k0:k1+1]; k = len(p); v = [(x, y, z+pod-g) for x in (x0, x1) for g in (0, 1.6) for y, z in p]
    f = [(i, i+1, 2*k+i+1, 2*k+i) for i in range(k-1)]+[(k+i+1, k+i, 3*k+i, 3*k+i+1) for i in range(k-1)]+[(i, k+i, k+i+1, i+1) for i in range(k-1)]+[(2*k+i, 2*k+i+1, 3*k+i+1, 3*k+i) for i in range(k-1)]+[(0, 2*k, 3*k, k), (k-1, 2*k-1, 4*k-1, 3*k-1)]; siatka(n, v, [q[::-1] for q in f], m, OB)
B('pod_dachem', -56, 72, -21, 21, 50, ZR-7, ciemny); pas('szklo', -30, 52, szklo)
for i in range(19): pas('szew%d' % i, -29+i*4.4, -28.3+i*4.4, siat, .3)
for j, (y, z) in enumerate([(-18, ZR-2.7), (-12, ZR+2.4), (-7, ZR+4.4), (-2.4, ZR+5), (2.4, ZR+5), (7, ZR+4.4), (12, ZR+2.4), (18, ZR-2.7)]): B('szprych%d' % j, -30, 52, y-.35, y+.35, z-.8, z+.35, siat)
for i, x in enumerate((4, 38)): pas('ow_pas%d' % i, x, x+10, strona, 1.3, 1, 5); pas('oprawa%d' % i, x-1.6, x, rama, .9); pas('opraw%d' % i, x+10, x+11.6, rama, .9)
P('szyba_przod', wn[1:5]+[(-46, -20), (-46, 20)], ZR-12, ZR-4, braz); [B('szyba_prz_x%d' % i, -62+i*4, -61.3+i*4, -13-i*2, 13+i*2, ZR-4.2, ZR-3.6, siat) for i in range(4)]; B('ow_przod', -55, -49, -14, 14, ZR-5, ZR-1.5, strona, .6)
for i, (x0, x1) in enumerate(((-28, 1), (16, 35))): pas('odblask%d' % i, x0, x1, bialy, .5, 5, 6)
# siodla z kominami, miedzy kominami kolor strony
for k, x in enumerate((-38, 60)):
    B('siodlo%d' % k, x-8, x+8, -20, 20, ZR-6, ZR+2, plyta, .8); B('ow_siodlo%d' % k, x-6, x+6, -4, 4, ZR, ZR+3.4, strona, .5)
    for s in (-1, 1):
        yy = s*11.5; h = ZR+10; n = 'komin%d_%d' % (k, s); B(n+'_dno', x-5, x+5, yy-5, yy+5, ZR, ZR+3, ciemny)
        for m, q in enumerate(((x-6.5, x-4.4, yy-6.5, yy+6.5), (x+4.4, x+6.5, yy-6.5, yy+6.5), (x-6.5, x+6.5, yy-6.5, yy-4.4), (x-6.5, x+6.5, yy+4.4, yy+6.5))): B(n+'_sc%d' % m, *q, ZR-2, h, rama, .4); B(n+'_kr%d' % m, *q, h, h+.7, jasna, .2)
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
