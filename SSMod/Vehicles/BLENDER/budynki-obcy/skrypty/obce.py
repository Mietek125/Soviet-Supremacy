"""obce.py: wspolne czesci budynkow obcej rasy (granat, swiecace szczeliny). Kamera, swiatlo i materialy z ../../budynki/skrypty/scena.py.
Uklad modelu: x = os budynku (przod na -x), y = szerokosc, z = wysokosc; te same wymiary co w amerykanskich oryginalach (1 = piksel gry)."""
import sys, os, random; T_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T_); sys.path.insert(1, os.path.join(T_, '..', '..', 'budynki', 'skrypty'))
from scena import *
import bmesh, scena; scena.AY = 140      # nizej niz w scena.py: dlugie budynki nie mieszcza sie pod punktem zaczepienia
OB = obrot(60); R = random.Random(5); pi = math.pi
def materialy(swiatlo=(90, 225, 255), jasny=(112, 140, 190)):
    m = lambda n, k, z=.25, sk=.25, rysy=None, me=.1, sz=.42, wy=.2, sw=.05: material(n, C(*k), z, sk, rysy, me, sz, wy, sw)
    return dict(g1=m('granat1', (41, 58, 114), .4, .5, (12, 1.6, .28)), g2=m('granat2', (55, 76, 140), .4, .5, (12, 1.6, .28)), g3=m('granat3', (36, 50, 102), .4, .5), ciem=m('ciemny', (24, 30, 54), .4, .4, sw=.12), jas=m('jasny', jasny, .2, .2), stal=m('stal', (80, 98, 140), .4, .5), sreb=m('srebro', (176, 194, 222), .15, .2),
                sw=m('swiatlo', swiatlo, .06, .2, None, 0, .5, 0, 1.5), sw2=m('swiatlo_slabe', tuple(int(q*.62) for q in swiatlo), .12, .2, None, 0, .5, 0, .7), szk=m('szklo', (46, 96, 156), .3, .1, None, .1, .2, .05, .22), szj=m('szklo_jasne', (120, 178, 226), .25, .12, None, .1, .2, .05, .3), strona=m('ow_side', (200, 40, 40), .15, .4))
def obj(n, v, f, m, gladko=False, faza=0):
    o = siatka(n, v, f, m, OB, faza); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    if gladko:
        for p in o.data.polygons: p.use_smooth = True
    return o
def B(n, x0, x1, y0, y1, z0, z1, m, f=0): return klocek(n, min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1, m, OB, f)
def G(n, pts, z0, z1, m, f=0): v = [(x, y, z) for z in (z0, z1) for x, y in pts]; k = len(pts); return obj(n, v, [tuple(range(k)), tuple(range(k, 2*k))]+[(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)], m, False, f)
def P(n, p, q, r, m, k=8): return pret(n, OB @ V(p), OB @ V(q), r, m, k)
def loft(n, sek, m, gladko=False, faza=0, dekle=True, zamk=True):      # sek = lista przekrojow o tej samej liczbie punktow
    k = len(sek[0]); e = k if zamk else k-1; f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(sek)-1) for i in range(e)]
    if dekle: f += [tuple(range(k)), tuple(range((len(sek)-1)*k, len(sek)*k))]
    return obj(n, [p for s in sek for p in s], f, m, gladko, faza)
def pole(n, q, u0, u1, v0, v1, gr, m, faza=.4, od=None, zapas=0):      # plytka na czworokacie q (a, b, c, d): u wzdluz a-b, v wzdluz a-d; od = punkt wewnatrz bryly
    a, b, c, d = map(V, q); pt = lambda u, v: a.lerp(b, u).lerp(d.lerp(c, u), v); w = [pt(u0, v0), pt(u1, v0), pt(u1, v1), pt(u0, v1)]; nr = (c-a).cross(b-d)
    if nr.length < 1e-6: return
    nr.normalize(); s = (a+b+c+d)/4; nr = nr if (s-V(od if od else (s.x, 0, 20))).dot(nr) > 0 else -nr
    return obj(n, [p+nr*(zapas-.4) for p in w]+[p+nr*(zapas+gr) for p in w], [(0, 1, 2, 3), (4, 5, 6, 7)]+[(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], m, False, faza)
def poszycie(n, sek, mats, nx=2, nv=1, gr=1.1, odst=.04, boki=None, od=None):      # plytki pancerza na wszystkich scianach loftu
    k = len(sek[0])
    for j in range(len(sek)-1):
        for i in (range(k-1) if boki is None else boki):
            q = (sek[j][i], sek[j+1][i], sek[j+1][(i+1) % k], sek[j][(i+1) % k]); L = (V(q[0])-V(q[1])).length; nn = nx if L > 20 else 1
            for a in range(nn):
                for b in range(nv): pole(n, q, a/nn+odst, (a+1)/nn-odst, b/nv+.05, (b+1)/nv-.05, gr*R.uniform(.7, 1.2), R.choice(mats), .45, od)
def krawedzie(n, sek, idx, r, m):
    for i in idx: [P(n, sek[j][i], sek[j+1][i], r, m, 6) for j in range(len(sek)-1)]
def obrys(n, s, r, m): [P(n, s[i], s[i+1], r, m, 6) for i in range(len(s)-1)]
def rura(n, pts, r, m, k=10):      # gladka rura po lamanej, r = liczba albo lista promieni
    pts = [V(p) for p in pts]; r = [r]*len(pts) if isinstance(r, (int, float)) else r; s = []; up = V((0, 0, 1)); t0 = (pts[1]-pts[0]).normalized(); a = t0.cross(up); a = a.normalized() if a.length > .1 else V((1, 0, 0))
    for i, p in enumerate(pts):
        t = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); a = (a-t*a.dot(t)).normalized(); b = t.cross(a); s.append([p+(a*math.cos(2*pi*j/k)+b*math.sin(2*pi*j/k))*r[i] for j in range(k)])
    return loft(n, s, m, True)
def elipsa(n, c, r, m, k=24, h=12, dol=-1.):      # elipsoida, dol = od jakiego sinusa (-1 cala, 0 polowa)
    a0 = math.asin(dol); s = [[(c[0]+r[0]*math.cos(a)*math.cos(2*pi*i/k), c[1]+r[1]*math.cos(a)*math.sin(2*pi*i/k), c[2]+r[2]*math.sin(a)) for i in range(k)] for a in [a0+(pi/2*.985-a0)*j/h for j in range(h+1)]]; return loft(n, s, m, True)
def walec(n, x, y, r, z0, z1, m, k=24, r2=None): r2 = r if r2 is None else r2; return loft(n, [[(x+q*math.cos(2*pi*i/k), y+q*math.sin(2*pi*i/k), z) for i in range(k)] for q, z in ((r, z0), (r2, z1))], m)
sg = lambda v, e: math.copysign(abs(v)**e, v)
def sklep(w, h, e=.8, z0=0, k=28, t0=0., t1=1.):      # sklepienie: punkty (y, z) od +y do -y, e = kanciastosc
    return [(w*sg(math.cos(pi*(t0+(t1-t0)*i/k)), e), z0+(h-z0)*abs(math.sin(pi*(t0+(t1-t0)*i/k)))**e) for i in range(k+1)]
def YZ(x, p, s=1., sz=None): sz = s if sz is None else sz; return [(x, y*s, z*sz) for y, z in p]
def pas_skl(n, x0, x1, w, h, t0, t1, d0, d1, m, e=.8, k=14, gladko=True, w1=None, h1=None):      # pas sklepienia o grubosci d1-d0 miedzy katami t0-t1; w1, h1 = wymiary na koncu x1
    w1 = w if w1 is None else w1; h1 = h if h1 is None else h1; s = []
    for i in range(k+1):
        t = pi*(t0+(t1-t0)*i/k); c, u = sg(math.cos(t), e), abs(math.sin(t))**e; s.append([(x0, (w+d0)*c, (h+d0)*u), (x1, (w1+d0)*c, (h1+d0)*u), (x1, (w1+d1)*c, (h1+d1)*u), (x0, (w+d1)*c, (h+d1)*u)])
    o = loft(n, s, m)
    if gladko:
        for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4 and abs(p.normal.x) < .6
    return o
