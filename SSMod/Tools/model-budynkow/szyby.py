"""Budynek ze szklanym dachem (USA, beta): cztery szklane segmenty ze szostego screena Mietka, na jego zyczenie przebudowany na wiekszy i w stylu amerykanskich laboratoriow (luk dachu, zebra, cokol, przypory, schody). x = os, y = glebokosc, przod na -y.
blender.exe -b --factory-startup --python szyby.py -- <katalog> [zapisz.blend]. Pierwsza wersja (wierna screenowi): kopie/0_przed_przebudowa_szyb i commit bc0e1952."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); OB = obrot(60); random.seed(4); Tr = M.Translation
q = open(os.path.dirname(os.path.abspath(__file__))+'/lab_chemiczny.py', encoding='utf-8').read(); exec(q[q.index('def mat('):q.index('def arabska')])
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, OB, f)
rama = mat('rama', (128, 137, 150), .35, .2, .15, .05, .2, None, .42, .35); jasna = mat('rama_jasna', (186, 194, 204), .25, .2, .1, .06, .15, None, .4, .3); mur = mat('mur', (88, 97, 108), .4, .2, 0, .06, .3, (3, 3, .4), .5, .4); ciem = mat('ciemny', (28, 33, 42), .3, .3); stal = mat('stal', (108, 116, 126), .4, .25, .1, .04, .3)
szyb = mat('szyba', (96, 134, 182), .25, .12, .25, .10, .06, None, .2, .15); szy2 = mat('szyba_tyl', (66, 112, 154), .28, .12, .25, .08, .06, None, .22, .15); sz_j = mat('szyba_odbicie', (150, 182, 214), .25, .12, .2, .12, .06, None, .2, .15); okno = mat('okno', (70, 106, 156), .3, .2, .1, .16, .1, None, .3, .2); cyj = mat('obwodka', (164, 206, 222), .2, .2, 0, .08, .1, None, .4, .2)
LX, WY, Z0, HD = 71., 32., 42., 25.      # pol dlugosci, pol glebokosci, wysokosc sciany, wysokosc luku dachu
sg = lambda v, e: math.copysign(abs(v)**e, v)
def PK(t, d=0): return ((WY+d)*sg(math.cos(t), .72), Z0+(HD+d)*abs(math.sin(t))**.8)      # t: 0 = tyl, pi = przod
def luk_d(n, x0, x1, t0, t1, d0, d1, m, k=14):      # pas dachu miedzy katami t0-t1, grubosc od d0 do d1
    v = [(x, *PK(t0+(t1-t0)*i/k, d)) for i in range(k+1) for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1))]
    f = [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(k) for j in range(4)]+[(3, 2, 1, 0), (k*4, k*4+1, k*4+2, k*4+3)]; return siatka(n, v, f, m, OB)
def profil(d): return [(-WY-d, 0)]+[PK(math.pi-math.pi*i/24, d) for i in range(25)][0:]+[(WY+d, 0)]
def scianka(n, x0, x1, d, m):      # pelny przekroj budynku
    p = profil(d); k = len(p); return siatka(n, [(x0, *q_) for q_ in p]+[(x1, *q_) for q_ in p], [tuple(range(k)), tuple(range(k, 2*k))[::-1]]+[(i, i+k, (i+1) % k+k, (i+1) % k) for i in range(k)], m, OB)
pi = math.pi
B('cokol', -LX-3, LX+3, -WY-4, WY+4, 0, 3.4, stal, 1); scianka('wnetrze', -LX+1, LX-1, -2.6, ciem)
for b in range(4):
    x = -LX+3+b*(2*LX-6)/4; X = x+(2*LX-6)/4; n = 's%d_' % b; g0, g1 = x+4.6, X-4.6
    # dach: duza szyba od frontu, kalenica, z tylu szyba z krata
    luk_d(n+'szyba', g0, g1, .60*pi, .965*pi, -2, -.2, szyb); luk_d(n+'odb1', g0+1, (g0+g1)/2, .60*pi, .70*pi, -1, 0, sz_j, 4); luk_d(n+'odb2', (g0+g1)/2, g1-1, .60*pi, .655*pi, -1, 0, sz_j, 3); luk_d(n+'odb3', g0+1, g0+7, .79*pi, .85*pi, -1, 0, sz_j, 3); luk_d(n+'tyl_szyba', g0, g1, .05*pi, .43*pi, -2, -.4, szy2); luk_d(n+'kalenica', g0-1, g1+1, .43*pi, .60*pi, -2, .7, rama, 5)
    for i, t in enumerate((.60, .78, .955)): luk_d(n+'obw%d' % i, g0, g1, t*pi, (t+.014)*pi, -1, .3, cyj, 1)
    for i, xx in enumerate((g0, g1-1)): luk_d(n+'obw_b%d' % i, xx, xx+1, .60*pi, .965*pi, -1, .3, cyj)
    luk_d(n+'podzial', (g0+g1)/2-.4, (g0+g1)/2+.4, .61*pi, .95*pi, -1, .1, cyj)
    for i in range(1, 6): xx = g0+(g1-g0)*i/6; luk_d(n+'kr_x%d' % i, xx-.4, xx+.4, .05*pi, .43*pi, -1, .3, cyj)
    for i in range(6): t = .07+i*.065; luk_d(n+'kr_t%d' % i, g0, g1, t*pi, (t+.012)*pi, -1, .3, cyj, 1)
    if b in (1, 2): luk_d('ow_'+n, g0+2, g1-2, .455*pi, .575*pi, .5, 1.7, strona, 4)
    else:      # skrzynki wentylacji na kalenicy
        c = (g0+g1)/2; B(n+'went', c-6, c+6, -5.5, 5, Z0+HD-1, Z0+HD+5.5, stal, .8); B(n+'went_g', c-6.8, c+6.8, -6.3, 5.8, Z0+HD+5, Z0+HD+6.8, rama, .5); [B(n+'went_o%d' % i, c-5+i*2.7, c-3.4+i*2.7, -4.6, 4.2, Z0+HD+6.6, Z0+HD+7.1, ciem) for i in range(4)]
    for s in (-1, 1):      # sciany: jasny gzyms, okna, zebrowane panele
        Y = lambda p, r: sorted((s*p, s*r))
        B(n+'sciana%d' % s, x, X, *Y(WY-3, WY-1), 0, Z0, mur); B(n+'gzyms%d' % s, x+3, X-3, *Y(WY-2, WY+2.4), Z0-3.4, Z0+1.4, jasna, 1.1); B(n+'gz_c%d' % s, x+3, X-3, *Y(WY-2, WY-.2), Z0-6, Z0-3.4, ciem)
        B(n+'okno%d' % s, g0+.5, g1-.5, *Y(WY-2, WY-.4), 21.5, 35.4, okno); B(n+'okno_d%d' % s, g0-.5, g1+.5, *Y(WY-2, WY+1), 19.6, 21.6, rama, .5); [B(n+'okno_p%d_%d' % (s, i), g0+(g1-g0)*i/3-.6, g0+(g1-g0)*i/3+.6, *Y(WY-2, WY+.3), 21, 36, rama) for i in (1, 2)]
        B(n+'panel%d' % s, g0, g1, *Y(WY-2, WY-.4), 3, 19.6, stal); [B(n+'zeb%d_%d' % (s, i), g0+.6+i*3.6, g0+2.6+i*3.6, *Y(WY-1, WY+.9), 3.4, 18.6, rama, .7) for i in range(int((g1-g0)/3.6))]
        B(n+'listwa%d' % s, g0, g1, *Y(WY-1, WY+1.2), 10.2, 11.8, stal, .4)
for i in range(5):      # piec zeber od ziemi do ziemi
    c = -LX+3+i*(2*LX-6)/4; g = 3.6; n = 'zebro%d_' % i
    luk_d(n+'dach', c-g, c+g, 0, pi, -2, 2.6, rama, 26); luk_d(n+'dach_j', c-g+1.3, c+g-1.3, .03*pi, .97*pi, 2, 3.7, jasna if i % 2 == 0 else stal, 26)
    for j in range(11): t = .06+j*.088; luk_d(n+'klamra%d' % j, c-g-.5, c+g+.5, (t-.008)*pi, (t+.008)*pi, 1, 4.2, stal, 1)
    for s in (-1, 1):
        Y = lambda p, r: sorted((s*p, s*r)); B(n+'filar%d' % s, c-g, c+g, *Y(WY-3, WY+2.7), 0, Z0+2, rama, .9); B(n+'filar_w%d' % s, c-1.3, c+1.3, *Y(WY, WY+3.1), 6, Z0-4, ciem); B(n+'stopa%d' % s, c-g-1, c+g+1, *Y(WY-2, WY+5.6), 0, 7, stal, 1.4); B(n+'glowica%d' % s, c-g-.8, c+g+.8, *Y(WY-2, WY+4.2), Z0-4.6, Z0+2.4, jasna, 1.2)
for s in (-1, 1):      # sciany szczytowe: przypory, okna, portal i schody
    XX = lambda p, r: sorted((s*(LX+p), s*(LX+r))); scianka('szczyt%d' % s, *XX(-1, .6), -1, mur); [B('szcz_o%d_%d' % (s, i), *XX(.3, 1.2), y-5, y+5, 25, 44, okno, .3) for i, y in enumerate((-18.5, 18.5))]; [B('szcz_r%d_%d' % (s, i), *XX(.3, 1.9), y-5.6, y+5.6, z, z+1.5, rama, .4) for i, (y, z) in enumerate(((-18.5, 23.6), (18.5, 23.6), (-18.5, 34), (18.5, 34)))]
    B('szcz_g%d' % s, *XX(.3, 1.2), -8, 8, 40, 58, okno, .3); [B('szcz_gp%d_%d' % (s, i), *XX(.3, 1.9), -8.6, 8.6, z, z+1.4, rama, .4) for i, z in enumerate((39, 48, 57))]
    for i, y in enumerate((-27.5, -10.5, 10.5, 27.5)): h = 40 if i in (0, 3) else 60; o = siatka('przyp%d_%d' % (s, i), [(s*(LX-1), y+w, z) for w in (-2.4, 2.4) for z in (0, h)]+[(s*(LX+d), y+w, z) for w in (-2.4, 2.4) for d, z in ((7, 0), (2.2, h))], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)], rama, OB, .7)
    B('szcz_pan%d' % s, *XX(.2, 1.6), -25, 25, 3, 20, stal); [B('szcz_z%d_%d' % (s, i), *XX(1, 2.6), y-1, y+1, 4, 19, rama, .5) for i, y in enumerate((-22, -18.5, -15, 15, 18.5, 22))]
    B('portal%d' % s, *XX(0, 6), -8.6, 8.6, 0, 25, stal, 1); B('portal_g%d' % s, *XX(0, 7.2), -9.6, 9.6, 23.4, 26.4, jasna, .8); B('drzwi%d' % s, *XX(5, 6.3), -5.4, 5.4, 4, 20.5, ciem); B('ow_portal%d' % s, *XX(5.4, 7), -7.4, 7.4, 20.6, 23, strona, .4); [B('schod%d_%d' % (s, i), *XX(5, 8.6+i*2.2), -7, 7, 0, 4.4-i*1.4, rama, .3) for i in range(3)]
bpy.context.view_layer.update()
for o in SC.objects:
    if o.type == 'MESH': o.matrix_world = M.Diagonal((.92, .92, .98, 1)) @ o.matrix_world
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
