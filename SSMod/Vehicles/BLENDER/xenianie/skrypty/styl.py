"""styl.py: materialy i bryly wspolne dla pojazdow i broni Xenian (granat jak w obcych budynkach, stal AM, mosiadz AR). Przod +X, lewy bok +Y, 1 jednostka = 1 px gry."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *; import pomoc, bmesh
def wygladz(o, st=40):      # gladkie sciany, ostre krawedzie powyzej st stopni
    o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(st)); return o
_toczony = pomoc.toczony
def toczony(*a, **k): return wygladz(_toczony(*a, **k))
def torus(n, R, r, z, mat, mtx=None, seg=36, k=10): return toczony(n, [(R+r*math.cos(2*math.pi*i/k), z+r*math.sin(2*math.pi*i/k)) for i in range(k+1)], mat, seg, mtx=mtx)
def kula(n, p, r, mat): return toczony(n, [(r*math.sin(math.pi*i/10), -r*math.cos(math.pi*i/10)) for i in range(11)], mat, 18, mtx=M.Translation(p))
def materialy(duzy):
    m = lambda n, k, z=.25, sk=.2, r=None, me=.15, sz=.45, wy=.15: material(n, C(*k), z, sk, r, me, sz, wy)
    D = dict(g1=m('granat', (50, 70, 134), .22, .16, (14, 2., .14)), g2=m('granat_jasny', (72, 96, 164), .2, .16, (14, 2., .12)), g3=m('granat_ciemny', (34, 46, 92), .25, .2), stal=m('stal', (120, 136, 160), .22, .25, None, .45, .32), jas=m('stal_jasna', (176, 192, 214), .18, .2, None, .4, .3), lufa=m('stal_lufy', (74, 88, 104), .2, .2, None, .35, .35),
             cie=m('ciemny', (24, 27, 38), .3, .4, None, .1, .6), gum=m('guma', (44, 45, 52), .25, .4, None, 0, .75), braz=m('mosiadz', (188, 150, 92), .3, .35, None, .3, .4), szk=m('szklo', (70, 150, 205), .15, .15, None, .1, .2, .05),
             fio=swieci('swiatlo_fiolet', C(170, 105, 240), .75), cyj=swieci('swiatlo_cyjan', C(100, 225, 240), 1.), las=swieci('laser_granat', C(50, 80, 255), 1.6), rad=swieci('radioaktywny', C(190, 235, 50), .8), zar=swieci('zar', C(255, 150, 50), 1.), syb=swieci('syberyt', C(120, 215, 60), .8),
             str=material('ow_side', C(200, 34, 30) if duzy else C(82, 82, 82), .12, .3, None, 0, .55, .08))
    return D
def bryla(n, sek, mat, faza=.5, gladko=False):      # lista przekrojow (zamkniete wielokaty o tej samej liczbie punktow)
    k = len(sek[0]); v = [p for q in sek for p in q]; f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(sek)-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((len(sek)-1)*k, len(sek)*k))]
    o = siatka(n, v, f, mat, None, faza); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    if gladko: wygladz(o, 38)
    return o
def bok(n, prof, y0, y1, mat, faza=.5): return bryla(n, [[(x, y, z) for x, z in prof] for y in sorted((y0, y1))], mat, faza)
def belka(n, p, q, sz, wy, mat, faza=.3):
    p, q = V(p), V(q); d = q-p; return klocek(n, 0, d.length, -sz/2, sz/2, -wy/2, wy/2, mat, M.Translation(p) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(), faza)
def kl(n, x0, x1, y0, y1, z0, z1, mat, f=.4): return klocek(n, min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), z0, z1, mat, None, f)
def oś(n, prof, mat, x=0, y=0, z=0, seg=18): return toczony(n, prof, mat, seg, mtx=M.Translation((x, y, z)) @ M.Rotation(math.pi/2, 4, 'Y'))      # profil (r, x) wzdluz pojazdu
os_x = oś
def os_y(n, prof, mat, x=0, y=0, z=0, seg=22): return toczony(n, prof, mat, seg, mtx=M.Translation((x, y, z)) @ M.Rotation(-math.pi/2, 4, 'X'))      # profil (r, y)
def os_z(n, prof, mat, x=0, y=0, z=0, seg=24): return toczony(n, prof, mat, seg, mtx=M.Translation((x, y, z)))
def elipsoida(n, p, r, mat, seg=20):
    o = kula(n, (0, 0, 0), 1, mat); o.matrix_world = M.Translation(p) @ M.Diagonal((*r, 1)); return o
def grupa(f, m):      # wszystko, co zbuduje f, przesuniete macierza m
    a = set(bpy.context.scene.objects); f(); bpy.context.view_layer.update()
    for o in set(bpy.context.scene.objects)-a: o.matrix_world = m @ o.matrix_world
def wzdl(m, y): return M.Translation((0, y, 0)) @ m
def kad(x, wd, w, wg, z0, zm, zs, z1):      # przekroj kadluba: dol, najszersze miejsce, ramie, dach
    return [(x, -wd, z0), (x, -w, zm), (x, -w*.96, zs), (x, -wg, z1), (x, wg, z1), (x, w*.96, zs), (x, w, zm), (x, wd, z0)]
def plyta(n, sek, i0, i1, u0, u1, mat, gr=.9, faza=.3):      # plyta na scianie kadluba miedzy punktami i0 i i1 przekrojow; u = czesc szerokosci
    a = []
    for s in sek: p, q = V(s[i0]), V(s[i1]); a.append((p.lerp(q, u0), p.lerp(q, u1)))
    c = sum((V(p) for s in sek for p in s), V())/sum(map(len, sek)); G = [[], []]
    for j, (p, q) in enumerate(a):
        k = a[min(j+1, len(a)-1)][0]-a[max(j-1, 0)][0]; nr = k.cross(q-p).normalized(); nr = nr if nr.dot((p+q)/2-c) > 0 else -nr; G[0].append((p, q, nr))
    return bryla(n, [[tuple(p-nr*.6), tuple(q-nr*.6), tuple(q+nr*gr), tuple(p+nr*gr)] for p, q, nr in G[0]], mat, faza)
def miedzy(a, b, t): return [tuple(V(p).lerp(V(q), t)) for p, q in zip(a, b)]
