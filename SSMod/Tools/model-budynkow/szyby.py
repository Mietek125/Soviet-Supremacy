"""Budynek z czterema szklanymi segmentami (USA, beta), szosty screen Mietka (kierunek 1). x = os, y = glebokosc, przod na -y.
blender.exe -b --factory-startup --python szyby.py -- <katalog> [zapisz.blend]. Dol przodu, boki i tyl sa dopowiedziane."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); OB = obrot(60)
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, OB, f)
rama = material('rama', C(150, 154, 162), .35, .12, None, .15, .45); biel = material('rama_biala', C(226, 226, 232), .15, .2); ciem = material('ciemny', C(26, 30, 40), .35, .25); szyb = material('szyba', C(148, 182, 232), .12, .1, None, 0, .3); szy2 = material('szyba_siatka', C(104, 190, 232), .15, .2, None, 0, .3)
gleb = material('szyba_dol', C(84, 120, 172), .15, .2, None, 0, .35); okno = material('okno', C(92, 138, 192), .15, .15, None, 0, .3); cyj = material('obwodka', C(188, 226, 236), .1, .2); lin = material('linie', C(38, 60, 92), .2, .3); mur = material('mur', C(78, 82, 90), .4, .15, (3, 3, .6)); strona = material('ow_side', C(30, 60, 220), .1, .4)
YS = [(-27, 46), (-1, 51), (0, 52), (23, 50)]      # profil dachu
def plat(n, x0, x1, y0, z0, y1, z1, gr, m):      # pochyla plyta
    v = [(x, y, z-g) for g in (gr, 0) for x, y, z in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1))]; siatka(n, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, OB)
wz = lambda y, y0, z0, y1, z1: z0+(z1-z0)*(y-y0)/(y1-y0)
for b in range(4):
    x = -66.2+b*33.3; X = x+32; n = 's%d_' % b
    B(n+'bryla', x+1, X-1, -26, 26, 0, 43, mur); B(n+'pod', x+4, X-4, -25, 24, 42, 46, ciem)
    plat(n+'szyba', x+7.5, X-7, -24, 48, -1.5, 52, 1, szyb); plat(n+'obw_p', x+7.5, X-7, -26.8, 47.6, -23.6, 48.2, 1.2, cyj); plat(n+'obw_g', x+7.5, X-7, -2.2, 52.1, -.6, 52.3, 1, cyj); plat(n+'obw_b', X-7.4, X-5.6, -26.8, 47.8, -.6, 52.4, 1, cyj)
    plat(n+'siatka_d', x+8.5, X-8, 0, 52, 9.5, 51.6, 1, gleb); plat(n+'siatka_g', x+8.5, X-8, 9.5, 51.6, 23, 50, 1, szy2); plat(n+'pas_g', x+8, X-7, 23, 50, 29, 48, 1, cyj)
    for i in range(6): xx = x+8.4+i*3.1; plat(n+'lin%d' % i, xx, xx+.55, 0, 52.4, 9.5, 52, .6, lin); plat(n+'ling%d' % i, xx, xx+.55, 9.5, 52, 23, 50.4, .6, lin)
    for i, y in enumerate((12.5, 15.7, 19)): z = wz(y, 9.5, 52, 23, 50.4); plat(n+'poz%d' % i, x+8.5, X-8, y, z, y+1, z-.1, .5, cyj)
    for s, (x0, x1) in enumerate(((x+1.5, x+6.6), (X-6.2, X-1))):
        B(n+'belka%d' % s, x0, x1, -28, 27, 0, 47, rama, .8); plat(n+'bel_g%d' % s, x0, x1, -28, 49.5, 0, 54, 3.5, rama); plat(n+'bel_t%d' % s, x0, x1, 0, 54, 27, 51.5, 3.5, rama); plat(n+'biala%d' % s, x0+.4, x1-.8, -27, 50.6, -6, 54, 1, biel)
        side = (b, s) in ((0, 0), (1, 1), (3, 1)); plat(('ow_' if side else 'ciemna_')+n+str(s), x0+.3, x1-.3, 6, 55, 20, 53.6, 1.6, strona if side else lin); B(n+'slupek%d' % s, x0, x1, 25.5, 30, 0, 56, ciem, .6)
    B(n+'belka_t', x+1, X-1, 27.6, 30, 44, 51.5, ciem, .5); B(n+'parapet', x+1.5, X-1, -31, -26.5, 41, 47.4, rama, 1.2); B(n+'cien', x+1, X-1, -29.6, -26, 37, 41, ciem)
    B(n+'okno', x+7.5, X-7, -28, -25.8, 20, 37, okno); B(n+'okno_r', x+7.5, X-7, -28.4, -26, 18.6, 20.2, cyj); B(n+'krata', x+7.5, X-7, -27, -25.9, 2, 18.6, ciem)
    for i in range(5): B(n+'kr_p%d' % i, x+7.5, X-7, -27.8, -26.8, 3+i*3.3, 4+i*3.3, rama)
    for i in range(6): B(n+'kr_v%d' % i, x+8+i*3.2, x+8.8+i*3.2, -27.8, -26.8, 2, 18.6, rama)
    for i in range(6): B(n+'tyl_z%d' % i, x+7, X-7, 26, 28.4, 6+i*6, 9+i*6, rama, .5)
    B(n+'tyl', x+6, X-6, 25, 26.6, 3, 42, ciem)
B('rdzen', -64, 65, -23, 22, 0, 40, mur)
for s, x in ((-1, -66), (1, 66)):      # sciany szczytowe z przyporami
    q = lambda p, r: sorted((x+s*p, x+s*r)); B('szczyt%d' % s, *q(-1, 1), -25, 25, 0, 45, mur)
    for i, y in enumerate((-22, -8, 8, 22)): B('przyp%d_%d' % (s, i), *q(0, 2.4), y-2.4, y+2.4, 0, 42, rama, .8)
    B('gzyms%d' % s, *q(0, 3), -26, 24, 38, 43, rama, 1); B('drzwi%d' % s, *q(.5, 1.8), -5, 5, 0, 24, ciem); [B('okn%d_%d' % (s, i), *q(.6, 1.9), y-3.6, y+3.6, 20, 36, okno) for i, y in enumerate((-15, 15))]; pret('zacisk%d' % s, OB @ V((x+s*2, -27, 44)), OB @ V((x+s*7, -27, 44)), 2, rama, 10)
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
