"""bryly.py: pomocnicze bryly budynkow cywilnych. Kamera, swiatlo i materialy z ../../budynki/skrypty/scena.py (tylko import).
Uklad modelu: x = os budynku, wejscie na +x (heksy ENTRANCES), y = szerokosc, z = wysokosc; 1 = piksel gry. Plotno 280x240, zaczepienie (110, 160)."""
import sys, os, random; T_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T_); sys.path.insert(1, os.path.join(T_, '..', '..', 'budynki', 'skrypty'))
from scena import *
import bmesh, scena; scena.W, scena.H, scena.AX, scena.AY = 280, 240, 110, 160
DX = 8 if 'dom' in sys.argv else 0; OB = obrot(60) @ M.Translation((DX, 0, 0)); R = random.Random(11); pi = math.pi
def norm(o, gladko=False):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    if gladko:
        for p in o.data.polygons: p.use_smooth = True
    return o
def obj(n, v, f, m, gladko=False, faza=0): return norm(siatka(n, v, f, m, OB, faza), gladko)
def B(n, x0, x1, y0, y1, z0, z1, m, f=0): return klocek(n, min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1, m, OB, f)
def G(n, pts, z0, z1, m, f=0): k = len(pts); return obj(n, [(x, y, z) for z in (z0, z1) for x, y in pts], [tuple(range(k)), tuple(range(k, 2*k))]+[(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)], m, False, f)
def P(n, p, q, r, m, k=8): return pret(n, OB @ V(p), OB @ V(q), r, m, k)
def loft(n, sek, m, gladko=False, faza=0, dekle=True):
    k = len(sek[0]); f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(sek)-1) for i in range(k)]
    if dekle: f += [tuple(range(k)), tuple(range((len(sek)-1)*k, len(sek)*k))]
    return obj(n, [p for s in sek for p in s], f, m, gladko, faza)
def rura(n, pts, r, m, k=10):
    pts = [V(p) for p in pts]; r = [r]*len(pts) if isinstance(r, (int, float)) else r; s = []; t0 = (pts[1]-pts[0]).normalized(); a = t0.cross(V((0, 0, 1))); a = a.normalized() if a.length > .1 else V((1, 0, 0))
    for i, p in enumerate(pts): t = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); a = (a-t*a.dot(t)).normalized(); b = t.cross(a); s.append([p+(a*math.cos(2*pi*j/k)+b*math.sin(2*pi*j/k))*r[i] for j in range(k)])
    return loft(n, s, m, True)
def walec(n, x, y, r, z0, z1, m, k=24, r2=None): r2 = r if r2 is None else r2; return loft(n, [[(x+q*math.cos(2*pi*i/k), y+q*math.sin(2*pi*i/k), z) for i in range(k)] for q, z in ((r, z0), (r2, z1))], m)
def obrotowa(n, x, y, prof, m, k=28, gladko=True): return loft(n, [[(x+r*math.cos(2*pi*i/k), y+r*math.sin(2*pi*i/k), z) for i in range(k)] for r, z in prof], m, gladko)      # bryla obrotowa, prof = [(r, z)]
class Paczka:      # wiele prostopadloscianow w jednej siatce (okna, panele): szybciej niz setki obiektow
    def __init__(s): s.d = {}
    def b(s, n, m, x0, x1, y0, y1, z0, z1): s.d.setdefault((n, m.name), (m, []))[1].append((min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1))
    def sc(s, n, m, os_, p, zn, u0, u1, d0, d1, z0, z1):      # klocek na scianie: os_ = 'x'/'y' normalnej, p = polozenie sciany, zn = zwrot, u = wzdluz sciany, d = od sciany na zewnatrz
        a = (p+zn*d0, p+zn*d1); s.b(n, m, *a, u0, u1, z0, z1) if os_ == 'x' else s.b(n, m, u0, u1, *a, z0, z1)
    def koniec(s, faza=0):
        for (n, _), (m, l) in s.d.items():
            v = []; f = []
            for x0, x1, y0, y1, z0, z1 in l:
                k = len(v); v += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; f += [(k+3, k+2, k+1, k), (k+4, k+5, k+6, k+7)]+[(k+i, k+(i+1) % 4, k+(i+1) % 4+4, k+i+4) for i in range(4)]
            siatka(n, v, f, m, OB, faza)
        s.d = {}
def mat(n, k, z=.2, sk=.2, rysy=None, me=.0, sz=.6, wy=.15, sw=.04): return material(n, C(*k), z, sk, rysy, me, sz, wy, sw)
def antena(n, x, y, z0, z1, m, ramiona=((.7, 5), (.85, 3.6))):
    P(n, (x, y, z0), (x, y, z1), .7, m, 6)
    for q, w in ramiona: z = z0+(z1-z0)*q; P(n, (x-w, y, z), (x+w, y, z), .45, m, 5); [P(n, (x+t*w*.6, y-w*.5, z), (x+t*w*.6, y+w*.5, z), .4, m, 5) for t in (-1, 0, 1)]
def talerz(n, p, r, kier, m, m2):      # czasza satelitarna w punkcie p zwrocona w kier
    mt = OB @ M.Translation(p) @ V(kier).to_track_quat('Z', 'Y').to_matrix().to_4x4(); k = 20; prof = [(0.01, 0), (r*.5, r*.09), (r*.85, r*.26), (r, r*.38), (r*1.04, r*.34), (r*.85, r*.2), (r*.5, r*.02), (.01, -r*.08)]
    o = siatka(n, [(a*math.cos(2*pi*i/k), a*math.sin(2*pi*i/k), z) for a, z in prof for i in range(k)], [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(prof)-1) for i in range(k)], m, mt); norm(o, True)
    pret(n+'_r', mt @ V((0, 0, 0)), mt @ V((0, 0, r*.8)), .5, m2, 6); pret(n+'_g', mt @ V((0, 0, r*.72)), mt @ V((0, 0, r*.95)), 1.1, m2, 8)
