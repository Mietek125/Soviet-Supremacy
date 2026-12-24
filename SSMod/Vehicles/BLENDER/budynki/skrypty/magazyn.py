"""Stary magazyn amerykanski (USA) wg screena Mietka z 24.12.2026; zastepuje obrazek budynku 2 (u-warehouse). x = os budynku (wjazd na +x), y = szerokosc.
blender.exe -b --factory-startup --python magazyn.py -- <katalog> [zapisz.blend]. Tyl i prawy bok sa dopowiedziane."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); OB = obrot(60) @ M.Translation((-12, 0, 0)); ETAP = os.environ.get('ETAP') or 'M1'
rama = material('rama', C(150, 150, 166), .13, .06, None, .15, .42, .06, .05); noga = material('noga', C(112, 112, 126), .13, .08, None, .1, .5, .06, .05); wneka = material('wneka', C(70, 70, 82), .12, .1, None, 0, .6, .05); jasna = material('krawedz', C(176, 182, 196), .1, .2, None, .15, .4, .05, .05)
szklo = material('szklo', C(104, 134, 156), .16, .06, None, .2, .28, .05, .12); zebro = material('zebro_dachu', C(172, 196, 210), .1, .4, None, .1, .4, .05, .08); listwa = material('listwa', C(120, 118, 124), .12, .1, None, .1, .5, .05); strona = material('ow_side', C(30, 60, 220), .08, .2, None, 0, .5, .05)
sciana = material('sciana', C(114, 114, 126), .13, .08, None, .1, .5, .06, .05); klin = material('klin', C(134, 156, 166), .1, .08, None, .1, .5, .05, .05); ciemny = material('ciemny', C(26, 26, 32), .2, .2); krata = material('krata', C(138, 170, 194), .12, .1, None, .1, .4, .05, .34); szczel = material('szczeliny', C(150, 166, 174), .1, .3, None, .1, .45, .05, .05)
skrz = material('skrzynia', C(160, 170, 180), .1, .1, None, .1, .5, .05, .32); wneg = material('wnetrze', C(72, 82, 96), .12, .1, None, 0, .6, .05, .2); zolty = material('zolty', C(206, 170, 60), .2, .4); pole = material('skrzynia_pole', C(116, 126, 138), .1, .1, None, 0, .6, .05, .3); lampa = material('lampa', C(150, 150, 168) if ETAP[0] == 'M' and ETAP != 'M3' else C(70, 70, 82), .05, .3, None, 0, .5, .05, 1.)
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, OB, f)
XR = (-54, 0, 54); H_ = 80.
# obrys ramy (y, z) od srodka dachu do ziemi, z prawej strony; lewa jest odbiciem
ZEW = [(0, H_), (20.5, H_), (26.4, 72.5), (28.6, 60), (34, 0)]; WEW = [(0, 65), (15, 65), (20, 60), (21.4, 54), (25.5, 0)]
gr = lambda z: 9.6+3.6*(1-z/H_)          # polowa grubosci ramy: przy ziemi szersza
def kont(u):      # punkt i normalna na obrysie, u = droga od srodka dachu
    s = 1 if u >= 0 else -1; u = abs(u)
    for p, q in zip(ZEW, ZEW[1:]):
        L = math.dist(p, q)
        if u <= L or q is ZEW[-1]: t = u/L; return (s*(p[0]+(q[0]-p[0])*t), p[1]+(q[1]-p[1])*t), (s*(p[1]-q[1])/L, (q[0]-p[0])/L)
        u -= L
ZAL = [0]
for p_, q_ in zip(ZEW, ZEW[1:]): ZAL.append(ZAL[-1]+math.dist(p_, q_))
def uz(z): return ZAL[3]+(60-z)*math.dist(ZEW[3], ZEW[4])/60      # u dla wysokosci z na nodze
def nakl(n, x0, x1, u0, u1, d, m, f=.3, wgl=1.):      # plytka na obrysie ramy, gruba d ponad powierzchnie
    X = [x if callable(x) else (lambda z, x=x: x) for x in (x0, x1)]; us = sorted({u0, u1} | {s*q for s in (-1, 1) for q in ZAL if min(u0, u1) < s*q < max(u0, u1)}); k = len(us); v = []
    for x in X:
        for g in (-wgl, d): v += [(x(c[1]), c[0]+w[0]*g, c[1]+w[1]*g) for c, w in map(kont, us)]
    F = []
    for i in range(k-1): F += [(k+i, 3*k+i, 3*k+i+1, k+i+1), (i, i+1, 2*k+i+1, 2*k+i), (i, k+i, k+i+1, i+1), (2*k+i, 2*k+i+1, 3*k+i+1, 3*k+i)]
    F += [(0, 2*k, 3*k, k), (k-1, 2*k-1, 4*k-1, 3*k-1)]; o = siatka(n, v, F, m, OB, f); norm(o); return o
def norm(o):
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
def rama_(n, x):
    z_, w_ = [[(-y, z) for y, z in q[:0:-1]]+q for q in (ZEW, WEW)]; k = len(z_); v = [(x+s*gr(z), y, z) for s in (-1, 1) for q in (z_, w_) for y, z in q]; F = []
    for i in range(k-1): F += [(i, i+1, 2*k+i+1, 2*k+i), (k+i, 3*k+i, 3*k+i+1, k+i+1), (i, k+i, k+i+1, i+1), (2*k+i, 2*k+i+1, 3*k+i+1, 3*k+i)]
    F += [(0, 2*k, 3*k, k), (k-1, 2*k-1, 4*k-1, 3*k-1)]; o = siatka(n, v, F, rama, OB, .9); norm(o)
LAMPY = []
KON = ZAL[4]-.01
for i, x in enumerate(XR):      # rama: gladki rdzen, dwie wystajace szyny z jasna krawedzia i plytki kanal miedzy nimi (jak w laboratoriach USA)
    n = 'rama%d_' % i; rama_(n+'luk', x); kan = lambda k: (lambda z, x=x: x+k*(gr(z)-3.6))
    nakl(n+'kanal', kan(-1), kan(1), -KON, KON, .3, noga, 0)
    nakl(n+'dach', kan(-1), kan(1), -uz(57), uz(57), .8, rama, 0)      # gora ramy jasna, poswiata przechodzi lagodnie miedzy lampami
    for k in (-1, 1):
        e = [lambda z, x=x, k=k, g=g: x+k*(gr(z)+g) for g in (-3.8, .5)]; nakl(n+'szyna%d' % k, *(e if k > 0 else e[::-1]), -KON, KON, 2., rama, .7)
        e = [lambda z, x=x, k=k, g=g: x+k*(gr(z)+g) for g in (-.6, .8)]; nakl(n+'kraw%d' % k, *(e if k > 0 else e[::-1]), -uz(12), uz(12), 2.35, jasna, .2)
    for s in (-1, 1):
        q = lambda z: s*uz(z)
        nakl(n+'pas', x-6, x+6, q(50), q(7), .7, wneka)
        for j in range(5): nakl(n+'plyta%d' % j, x-5.4, x+5.4, q(8.5+j*6.4), q(13.2+j*6.4), 1.5, noga, .5)
        for j in (0, 1): nakl(n+'swiatlo%d' % j, x-3.6+j*4.4, x-.8+j*4.4, q(43), q(47), 1.5, szczel, .2)
        nakl(n+'stopa', lambda z, x=x: x-gr(z)-1, lambda z, x=x: x+gr(z)+1, q(4.5), s*KON, 2.8, noga, .7)
        for m_, c0, c1 in (('a', 7.5, 16.5), ('b', 21.5, 29)):      # reflektory: oprawa i mleczna szyba z jedna przegroda
            nakl(n+'oprawa_'+m_, x-7, x+7, s*c0, s*c1, 1., rama, .4); nakl(n+'lampa_'+m_, x-5.8, x+5.8, s*(c0+1.1), s*(c1-1.1), 1.4, lampa, .3); nakl(n+'kreska', x-.35, x+.35, s*(c0+1.1), s*(c1-1.1), 1.6, rama, 0)
        LAMPY += [(x, s*12, 80), (x, s*24, 75)]
        nakl(n+'lacznik', kan(-1), kan(1), q(56), q(53), 1.6, rama, .5)
        if s > 0: B(n+'wywiew', x-4.5, x+4.5, 28, 30.8, 61, 67, noga, .8); B(n+'wywiew_r', x-3.4, x+3.4, 30.6, 31, 62.4, 65.6, ciemny, 0)
    nakl(n+'grzbiet', kan(-1), kan(1), -.5, .5, 1., noga, 0)
# pola miedzy ramami: szklany dach, grzbiet z kolorem strony, sciany z klinem i kratka
LD = [(24, 59), (22, 65), (17, 70.5), (9.5, 74), (0, 75.3)]; LD = [(-y, z) for y, z in LD]+LD[-2::-1]
def pas(n, x0, x1, m, pod=0, k0=0, k1=8):
    p = LD[k0:k1+1]; k = len(p); v = [(x, y*(1+(pod-g)*.02), z+pod-g) for x in (x0, x1) for g in (0, 1.6) for y, z in p]
    f = [(i, i+1, 2*k+i+1, 2*k+i) for i in range(k-1)]+[(k+i+1, k+i, 3*k+i, 3*k+i+1) for i in range(k-1)]+[(i, k+i, k+i+1, i+1) for i in range(k-1)]+[(2*k+i, 2*k+i+1, 3*k+i+1, 3*k+i) for i in range(k-1)]+[(0, 2*k, 3*k, k), (k-1, 2*k-1, 4*k-1, 3*k-1)]; norm(siatka(n, v, f, m, OB))
for i, (x0, x1) in enumerate(((-44.5, -9.5), (9.5, 44.5))):
    n = 'pole%d_' % i; pas(n+'szklo', x0, x1, szklo); [pas(n+'zebro%d' % j, x0+4.5+j*8.2, x0+5.6+j*8.2, zebro, .7) for j in range(4)]
    for s in (-1, 1): B(n+'podluznica', x0, x1, *sorted((s*22.6, s*25.4)), 57.5, 61, jasna, .4)
    B(n+'grzbiet', x0, x1, -6.5, 6.5, 74, 77.2, listwa, .4); [B(n+'gr_kreska%d' % j, x0, x1, y-.3, y+.3, 77, 77.35, noga) for j, y in enumerate((0,))]; [B(n+'gr_pop%d' % j, x0+10+j*8, x0+10.5+j*8, -6.5, 6.5, 77, 77.35, noga) for j in range(2)]
    B(n+'ow_tyl', x0+1, x0+8, -7, 7, 75, 78.4, strona, .4); B(n+'ow_przod', x1-5.5, x1-1, -7, 7, 75, 78.4, strona, .4)
    for s in (-1, 1):
        y = lambda z, d=0: s*(24.6+(60-z)*.075+d)      # sciana lekko pochylona, cofnieta wzgledem ram
        def pl(nn, pts, d, m, g=2.):      # plyta na scianie: pts = (x, z)
            k = len(pts); v = [(px, y(pz, dd), pz) for dd in (d-g, d) for px, pz in pts]; norm(siatka(n+nn, v, [tuple(range(k)), tuple(range(k, 2*k))]+[(j, (j+1) % k, (j+1) % k+k, j+k) for j in range(k)], m, OB))
        pl('sciana', [(x0, 0), (x1, 0), (x1, 60), (x0, 60)], 0, sciana); pl('gzyms', [(x0, 37), (x1, 37), (x1, 39.5), (x0, 39.5)], 1.6, noga)
        pl('klin', [(x0+1, 0), (x0+14, 0), (x0+2.5, 41), (x0+1, 41)], 5.6, klin, 6.)
        for j in range(9):      # zaluzja: spokojne poziome lamele
            z = 4+j*3.6; xs = x0+14.6-z*.27; pl('kr_tlo%d' % j, [(xs, z-.4), (x1-1.5, z-.4), (x1-1.5, z+3.2), (xs, z+3.2)], .5, wneka); pl('kr%d' % j, [(xs+.6, z), (x1-2.2, z), (x1-2.2, z+1.7), (xs+.6, z+1.7)], 1.4, sciana)
# srodek: podloga z krata, sciany wnetrza, skrzynie
B('podloga', -60, 67.5, -25, 25, 0, 2, ciemny); B('krata_plyta', 16, 67.5, -24.8, 24.8, 1.6, 3, krata, .3)      # jasna podloga ze szczelinami, jak na screenie
[B('krata_sz%d_%d' % (i, j), 18+i*12, 27.2+i*12, y-1.5, y+1.5, 2.5, 3.12, wneg) for i in range(4) for j, y in enumerate((-21, -15.6, -10.2, 1.2, 6.6, 12, 17.4))]
B('prog', 65.2, 68.4, -25.5, 25.5, 0, 3.6, krata, .6); [B('prog_z%d' % i, 65.9, 67.7, -20+i*13, -17+i*13, 3.4, 3.8, zolty) for i in range(4)]; B('szyna', 17, 67, -5.6, -3.4, 2, 4.2, jasna, .4)
for s in (-1, 1):
    B('wn_sciana', -58, 62, *sorted((s*23.4, s*25)), 2, 58, wneg)
    for i, x in enumerate((20, 32, 44, 58)): B('wn_slup%d' % i, x, x+3, *sorted((s*19.6, s*23.6)), 2, 60, klin if i % 2 else wneg, .4)
B('wn_koniec', 12, 14, -25, 25, 2, 62, ciemny); B('nadproze', 57, 60, -20, 20, 57, 60, jasna, .4); [B('zab%d' % i, 57, 60.5, -17+i*6, -13+i*6, 60, 64, wneka) for i in range(6)]
def paka(n, x, y, z, a, b, h):      # skrzynia z rama i gladkimi polami
    B(n, x-a, x+a, y-b, y+b, z, z+h, skrz, .9); B(n+'_w', x+a-.2, x+a+.25, y-b+1.8, y+b-1.8, z+2, z+h-2, pole); B(n+'_l', x+a, x+a+.8, y-b+1.8, y+b-1.8, z+h/2-.7, z+h/2+.7, skrz, .2); B(n+'_wb', x-a+1.8, x+a-1.8, y-b-.25, y-b+.2, z+2, z+h-2, pole); B(n+'_wg', x-a+1.8, x+a-1.8, y-b+1.8, y+b-1.8, z+h-.2, z+h+.25, szczel)
paka('paka0', 54, 9, 3, 6, 9, 15); paka('paka1', 53, 6, 18, 4.5, 5, 14); paka('paka2', 34, 14, 3, 7, 7, 17); paka('paka3', 34, -14, 3, 6, 6, 12)
# tyl: zamknieta brama
B('tyl', -62.4, -59.4, -26, 26, 0, 62, sciana); B('tyl_brama', -63.8, -62.4, -15, 15, 2, 46, wneka, .3); [B('tyl_l%d' % i, -64.8, -63.4, -14.5, 14.5, 3.5+i*6, 8+i*6, noga, .4) for i in range(7)]; B('tyl_ow', -65, -62.4, -12, 12, 50, 55, strona, .5)
for s in (-1, 1): B('tyl_slup', -65, -61.4, *sorted((s*15, s*18)), 0, 50, klin, .5)
# poswiata reflektorow: fioletowobiala plama na ramie dookola lamp
SW = {'M1': 1., 'M1W': 1.25, 'M2': .55, 'M2W': .7}.get(ETAP, 0.); zyje = [l for i, l in enumerate(LAMPY) if ETAP[:2] != 'M2' or i % 5 not in (1, 4)]
def poswiata(m, sila, prom):
    t = m.node_tree; N = t.nodes; L = t.links; tc = N.new('ShaderNodeTexCoord'); D = None
    for c in zyje:
        v = N.new('ShaderNodeVectorMath'); v.operation = 'DISTANCE'; L.new(tc.outputs['Object'], v.inputs[0]); v.inputs[1].default_value = c
        if D is None: D = v.outputs['Value']
        else: q = N.new('ShaderNodeMath'); q.operation = 'MINIMUM'; L.new(D, q.inputs[0]); L.new(v.outputs['Value'], q.inputs[1]); D = q.outputs[0]
    r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; [setattr(r.inputs[i], 'default_value', x) for i, x in ((1, 1.), (2, prom), (3, sila), (4, 0.))]; L.new(D, r.inputs[0]); b = N['Principled BSDF']
    for l in list(b.inputs['Emission Color'].links): L.remove(l)
    if m is lampa: b.inputs['Emission Color'].default_value = C(236, 234, 255)
    else:      # poswiata mnozy kolor blachy, wiec krawedzie i cienie pod lampa zostaja widoczne
        v = N.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY'; L.new(b.inputs['Base Color'].links[0].from_socket, v.inputs[0]); v.inputs[1].default_value = (2.35, 2.2, 2.75); L.new(v.outputs[0], b.inputs['Emission Color'])
    L.new(r.outputs[0], b.inputs['Emission Strength'])
if SW: [poswiata(m, SW*1., 19.) for m in (rama, noga)]; poswiata(jasna, SW*.55, 17.); poswiata(lampa, SW*1.2, 24.)
else: lampa.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
