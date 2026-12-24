"""Stary magazyn amerykanski (USA) wg screena Mietka z 24.12.2026; zastepuje obrazek budynku 2 (u-warehouse). x = os budynku (wjazd na +x), y = szerokosc.
blender.exe -b --factory-startup --python magazyn.py -- <katalog> [zapisz.blend]. Tyl i prawy bok sa dopowiedziane."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); OB = obrot(60) @ M.Translation((-12, 0, 0)); ETAP = os.environ.get('ETAP') or 'M1'
rama = material('rama', C(142, 139, 158), .4, .12, None, .1, .5, .25, .05); noga = material('noga', C(124, 122, 138), .4, .2, (3, 2.4, .3), .1, .5, .25, .05); wneka = material('wneka', C(82, 80, 94), .4, .3); jasna = material('krawedz', C(178, 186, 196), .3, .3, None, .2, .45)
szklo = material('szklo', C(104, 130, 148), .5, .1, None, .2, .3, .25, .1); zebro = material('zebro_dachu', C(166, 190, 204), .25, .4, None, .1, .4); listwa = material('listwa', C(112, 106, 110), .35, .3); strona = material('ow_side', C(30, 60, 220), .15, .4)
sciana = material('sciana', C(104, 102, 112), .4, .2, (3, 1.2, .4)); klin = material('klin', C(128, 150, 158), .3, .15); ciemny = material('ciemny', C(26, 26, 32), .4, .4); krata = material('krata', C(150, 184, 208), .3, .4, None, .1, .4, .25, .42); szczel = material('szczeliny', C(142, 160, 166), .35, .5)
skrz = material('skrzynia', C(158, 170, 180), .35, .25, None, .1, .5, .25, .38); wneg = material('wnetrze', C(72, 84, 98), .4, .3, (2, 6, .4), 0, .6, .25, .22); zolty = material('zolty', C(206, 170, 60), .3, .4); lampa = material('lampa', C(150, 150, 168) if ETAP[0] == 'M' and ETAP != 'M3' else C(70, 70, 82), .05, .3, None, 0, .5, .1, 1.)
B = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, OB, f)
XR = (-54, 0, 54); H_ = 80.
# obrys ramy (y, z) od srodka dachu do ziemi, z prawej strony; lewa jest odbiciem
ZEW = [(0, H_), (20.5, H_), (26.4, 72.5), (28.6, 60), (34, 0)]; WEW = [(0, 65), (15, 65), (20, 60), (21.4, 54), (25.5, 0)]
gr = lambda z: 12+4*(1-z/H_)          # polowa grubosci ramy: przy ziemi szersza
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
    us = sorted({u0, u1} | {s*q for s in (-1, 1) for q in ZAL if min(u0, u1) < s*q < max(u0, u1)}); k = len(us); v = []
    for x in (x0, x1):
        for g in (-wgl, d): v += [(x, c[0]+w[0]*g, c[1]+w[1]*g) for c, w in map(kont, us)]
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
for i, x in enumerate(XR):
    n = 'rama%d_' % i; rama_(n+'luk', x)
    for s in (-1, 1):
        q = lambda z: s*uz(z)
        nakl(n+'noga', x-10.5, x+10.5, q(50), q(2), .8, noga); nakl(n+'pas', x-6.5, x+6.5, q(46), q(5), 1.2, wneka)
        for j in range(5): nakl(n+'zal%d' % j, x-6, x+6, q(8+j*5.2), q(11+j*5.2), 2., noga, .2)
        for j in (0, 1): nakl(n+'swiatlo%d' % j, x-4+j*4, x-1.5+j*4, q(38), q(41.5), 2., szczel, .1)
        nakl(n+'stopa', x-15.5, x+15.5, q(4), q(0), 1.8, noga, .5)
        nakl(n+'lampa_a', x-6, x+6, s*8, s*16, .7, lampa, .2); nakl(n+'lampa_b', x-6, x+6, s*21, s*28.5, .7, lampa, .2)      # reflektory na dachu i na skosie
        for c0, c1 in ((8, 16), (21, 28.5)): nakl(n+'kreska', x-6, x+6, s*((c0+c1)/2-.3), s*((c0+c1)/2+.3), 1., rama, 0)
        LAMPY += [(x, s*12, 80), (x, s*24, 75)]
        if s > 0: B(n+'wywiew', x-5, x+4, 28, 31.5, 60, 68, ciemny, .6); B(n+'wywiew_r', x-5.8, x+4.8, 27, 30.8, 59, 60.6, jasna, .3)
    nakl(n+'grzbiet', x-9.5, x+9.5, -3.5, 3.5, .5, rama)
# pola miedzy ramami: szklany dach, grzbiet z kolorem strony, sciany z klinem i kratka
LD = [(24, 59), (22, 65), (17, 70.5), (9.5, 74), (0, 75.3)]; LD = [(-y, z) for y, z in LD]+LD[-2::-1]
def pas(n, x0, x1, m, pod=0, k0=0, k1=8):
    p = LD[k0:k1+1]; k = len(p); v = [(x, y*(1+(pod-g)*.02), z+pod-g) for x in (x0, x1) for g in (0, 1.6) for y, z in p]
    f = [(i, i+1, 2*k+i+1, 2*k+i) for i in range(k-1)]+[(k+i+1, k+i, 3*k+i, 3*k+i+1) for i in range(k-1)]+[(i, k+i, k+i+1, i+1) for i in range(k-1)]+[(2*k+i, 2*k+i+1, 3*k+i+1, 3*k+i) for i in range(k-1)]+[(0, 2*k, 3*k, k), (k-1, 2*k-1, 4*k-1, 3*k-1)]; norm(siatka(n, v, f, m, OB))
for i, (x0, x1) in enumerate(((-42.5, -11.5), (11.5, 42.5))):
    n = 'pole%d_' % i; pas(n+'szklo', x0, x1, szklo); [pas(n+'zebro%d' % j, x0+4+j*7.2, x0+5.1+j*7.2, zebro, .7) for j in range(4)]
    for s in (-1, 1): B(n+'podluznica', x0, x1, *sorted((s*22.6, s*25.4)), 57.5, 61, jasna, .4)
    B(n+'grzbiet', x0, x1, -6.5, 6.5, 74, 77.2, listwa, .4); [B(n+'gr_kreska%d' % j, x0, x1, y-.3, y+.3, 77, 77.6, wneka) for j, y in enumerate((0,))]; [B(n+'gr_pop%d' % j, x0+10+j*8, x0+10.5+j*8, -6.5, 6.5, 77, 77.6, wneka) for j in range(2)]
    B(n+'ow_tyl', x0+.5, x0+7, -7, 7, 75, 78.4, strona, .4); B(n+'ow_przod', x1-5, x1-.5, -7, 7, 75, 78.4, strona, .4)
    for s in (-1, 1):
        y = lambda z, d=0: s*(24.6+(60-z)*.075+d)      # sciana lekko pochylona, cofnieta wzgledem ram
        def pl(nn, pts, d, m, g=2.):      # plyta na scianie: pts = (x, z)
            k = len(pts); v = [(px, y(pz, dd), pz) for dd in (d-g, d) for px, pz in pts]; norm(siatka(n+nn, v, [tuple(range(k)), tuple(range(k, 2*k))]+[(j, (j+1) % k, (j+1) % k+k, j+k) for j in range(k)], m, OB))
        pl('sciana', [(x0, 0), (x1, 0), (x1, 60), (x0, 60)], 0, sciana); pl('gzyms', [(x0, 37), (x1, 37), (x1, 39.5), (x0, 39.5)], 1.6, noga)
        pl('klin', [(x0+1, 0), (x0+14, 0), (x0+2.5, 41), (x0+1, 41)], 5.6, klin, 6.)
        for j in range(7):
            z = 5+j*4.6; xs = x0+15.5-z*.27; pl('kr_tlo%d' % j, [(xs, z-.6), (x1-2, z-.6), (x1-2, z+2.8), (xs, z+2.8)], .5, wneka)
            m_ = 5; dx = (x1-3-xs)/m_; [pl('kr%d_%d' % (j, t), [(xs+t*dx+.7, z), (xs+t*dx+dx-.7, z), (xs+t*dx+dx-.7, z+1.5), (xs+t*dx+.7, z+1.5)], 1.2, szczel) for t in range(m_)]
# srodek: podloga z krata, sciany wnetrza, skrzynie
B('podloga', -62, 70, -25, 25, 0, 2, ciemny); [B('krata_x%d' % i, 24+i*5.6, 25.6+i*5.6, -24.5, 24.5, 2, 3, krata) for i in range(8)]; [B('krata_y%d' % i, 22, 70, -24+i*4-.45, -24+i*4+.45, 2, 3.3, krata) for i in range(13)]
B('prog', 67.5, 71, -25.5, 25.5, 0, 3.6, krata, .4); [B('prog_z%d' % i, 68, 70.6, -23+i*6.4, -21+i*6.4, 3.4, 4.1, zolty if i % 4 == 1 else wneka) for i in range(8)]; B('szyna', 24, 70, -3.4, -1.8, 2, 4.2, jasna, .2)
for s in (-1, 1):
    B('wn_sciana', -60, 66, *sorted((s*23.4, s*25)), 2, 58, wneg)
    for i, x in enumerate((20, 34, 46, 64)): B('wn_slup%d' % i, x, x+3, *sorted((s*19.6, s*23.6)), 2, 60, klin if i % 2 else wneg, .4)
B('wn_koniec', 12, 14, -25, 25, 2, 62, ciemny); B('nadproze', 60, 63, -20, 20, 57, 60, jasna, .4); [B('zab%d' % i, 60, 63.5, -18+i*4.6, -15.6+i*4.6, 60, 64, wneka) for i in range(9)]
def paka(n, x, y, z, a, b, h):
    B(n, x-a, x+a, y-b, y+b, z, z+h, skrz, .7); B(n+'_w', x+a, x+a+.4, y-b+2, y+b-2, z+2, z+h-2, noga, .2); [B(n+'_l%d' % i, x+a, x+a+.9, y-b+2, y+b-2, z+3+i*(h-5)/3, z+4+i*(h-5)/3, skrz) for i in range(3)]; B(n+'_wb', x-a+2, x+a-2, y-b-.4, y-b, z+2, z+h-2, wneka, .2)
paka('paka0', 54, 9, 3, 6, 9, 15); paka('paka1', 53, 6, 18, 4.5, 5, 14); paka('paka2', 34, 14, 3, 7, 7, 17); paka('paka3', 34, -14, 3, 6, 6, 12)
# tyl: zamknieta brama
B('tyl', -65, -62, -26, 26, 0, 62, sciana); B('tyl_brama', -66.4, -65, -15, 15, 2, 46, wneka, .3); [B('tyl_l%d' % i, -67.4, -66, -14.5, 14.5, 3.5+i*6, 8+i*6, noga, .4) for i in range(7)]; B('tyl_ow', -67.6, -65, -12, 12, 50, 55, strona, .5)
for s in (-1, 1): B('tyl_slup', -67.6, -64, *sorted((s*15, s*18)), 0, 50, klin, .5)
# poswiata reflektorow: fioletowobiala plama na ramie dookola lamp
SW = {'M1': 1., 'M1W': 1.25, 'M2': .55, 'M2W': .7}.get(ETAP, 0.); zyje = [l for i, l in enumerate(LAMPY) if ETAP[:2] != 'M2' or i % 5 not in (1, 4)]
def poswiata(m, sila, prom):
    t = m.node_tree; N = t.nodes; L = t.links; tc = N.new('ShaderNodeTexCoord'); D = None
    for c in zyje:
        v = N.new('ShaderNodeVectorMath'); v.operation = 'DISTANCE'; L.new(tc.outputs['Object'], v.inputs[0]); v.inputs[1].default_value = c
        if D is None: D = v.outputs['Value']
        else: q = N.new('ShaderNodeMath'); q.operation = 'MINIMUM'; L.new(D, q.inputs[0]); L.new(v.outputs['Value'], q.inputs[1]); D = q.outputs[0]
    r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; [setattr(r.inputs[i], 'default_value', x) for i, x in ((1, 3.), (2, prom), (3, sila), (4, 0.))]; L.new(D, r.inputs[0]); b = N['Principled BSDF']
    for l in list(b.inputs['Emission Color'].links): L.remove(l)
    b.inputs['Emission Color'].default_value = C(214, 208, 255); L.new(r.outputs[0], b.inputs['Emission Strength'])
if SW: poswiata(rama, SW*.95, 14.5); poswiata(lampa, SW*1.35, 24.)
else: lampa.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
