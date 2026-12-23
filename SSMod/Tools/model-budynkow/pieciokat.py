"""Budynek z rakietami na dachu (USA, beta), piaty screen Mietka; wyzsza wersja b-u-rocketext z gry (z niej tyl, lewa sciana i wylot).
blender.exe -b --factory-startup --python pieciokat.py -- <katalog> [zapisz.blend]. Wymiary ze screena, wyrownane do osi symetrii: model budowany z nosem w lewo (os = x), na koncu obrot. Na zyczenie Mietka jasny walec przylega do fabryki (odwrotnie niz na screenie): w kierunku 1 fabryka jest po prawej, stad obrot o 180 stopni."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); Z = 58.
def mat(n, k, z=.2, sk=.25, me=0, sw=0, wy=.15): return material(n, C(*k), z, sk, None, me, .55, wy, sw)
roz = mat('roz', (176, 163, 168), .16, .12, 0, .30); rozg = mat('roz_gora', (150, 138, 144), .25, .3, 0, .05); rozc = mat('roz_ciemny', (112, 100, 108), .25, .2, 0, .12); jas = mat('roz_jasny', (198, 188, 193), .12, .2, 0, .32)
rama = mat('rama', (84, 86, 94), .35, .25, 0, .06); ram2 = mat('rama_jasna', (108, 113, 122), .4, .25, 0, .08); fuga = mat('fuga', (44, 46, 52), .2); mur = mat('mur', (84, 80, 86), .35, .2, 0, .10); bord = mat('mur_dol', (74, 56, 64), .4, .25, 0, .14); ciem = mat('ciemny', (22, 22, 25), .2)
wnek = mat('wneka', (96, 100, 94), .35, .3, 0, .16); prz = mat('przegroda', (138, 146, 140), .3, .3, 0, .22); pol = mat('polka', (138, 147, 158), .2, .2, 0, .30); podl = mat('podloga', (170, 177, 166), .22, .3, 0, .06); rak = mat('rakieta', (206, 208, 202), .1, .3, 0, .08); szar = mat('blacha', (128, 132, 134), .4, .22, 0, .05); wyl = mat('wylot', (78, 80, 84), .3, .2, 0, .05); strona = material('ow_side', C(30, 60, 220), .1, .4)
A, Bp, Cp, D, F = (9.8, 32), (31, 0), (9.8, -32), (-11.7, -14.5), (-11.7, 14.5); obr = [A, Bp, Cp, D, F]
def P(n, p, z0, z1, m, f=0, t=None):
    s = sum(p[i][0]*p[(i+1) % len(p)][1]-p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p))); return graniasto(n, p if s > 0 else p[::-1], z0, z1, m, t, f)
def wewn(p, d):      # rownolegle odsuniecie krawedzi do srodka
    s = V((sum(q[0] for q in p)/len(p), sum(q[1] for q in p)/len(p))); K = len(p); L = []
    for i in range(K):
        u = (V(p[(i+1) % K])-V(p[i])).normalized(); n = V((-u.y, u.x)); n = n if n.dot(s-V(p[i])) > 0 else -n; L.append((V(p[i])+n*d, u))
    w = []
    for i in range(K):
        (p0, u0), (p1, u1) = L[i-1], L[i]; c = u0.x*u1.y-u0.y*u1.x; r = p1-p0; w.append(tuple(p0+u0*((r.x*u1.y-r.y*u1.x)/c)))
    return w
kol = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2*math.pi, 48, endpoint=False)]; okr = lambda r, rx=1: [(r*x*rx, r*y) for x, y in kol]
# --- bryla i obrzeze dachu: jasna polka, ciemny pas pod nia
P('bryla', wewn(obr, 2.2), 0, Z-10, mur); w1, w2, w3 = wewn(obr, 2.6), wewn(obr, 3.4), wewn(obr, 5.6)
for i in range(5):
    j = (i+1) % 5; P('pas%d' % i, [obr[i], obr[j], w3[j], w3[i]], Z-10, Z-1.2, rama); P('polka_g%d' % i, [obr[i], obr[j], w1[j], w1[i]], Z-1.2, Z, ram2, .5); P('fuga%d' % i, [w1[i], w1[j], w2[j], w2[i]], Z-1.2, Z-.9, fuga); P('polka_w%d' % i, [w2[i], w2[j], w3[j], w3[i]], Z-1.2, Z-.4, rama, .4)
    pret('naroze%d' % i, (*wewn(obr, 1.4)[i], 0), (*wewn(obr, 1.4)[i], Z-9), 1.3, fuga, 8)
# --- wnetrze dachu: jasna podloga, ciemna rynna po skosie i szesc rakiet w dwoch rzedach
G = Z-8; P('dno', wewn(obr, 5), G-3, G, podl); kr = V((1, 0)); bok = V((0, -1)); s0 = V((5.6, 0))
def skos(p0, p1, q0, q1): return [tuple(s0+kr*p+bok*q) for p, q in ((p0, q0), (p1, q0), (p1, q1), (p0, q1))]
P('rynna', skos(-11.5, 12.5, -7, 7), G, G+.4, ciem); P('rynna_l', skos(-11.5, 12.5, -8, -7), G, G+2, ram2, .3); P('rynna_p', skos(-11.5, 12.5, 7, 8), G, G+2, ram2, .3); [P('plyta_t%d' % s, [(5, 11*s), (14, 11*s), (9.5, 21*s)], G, G+2.6, podl, .5) for s in (-1, 1)]
for k, (x0, y0) in enumerate(((-.8, 3.5), (-.8, -3.5))):
    for i in range(3):
        x, y = x0+i*6.4, y0; pret('rakieta%d_%d' % (i, k), (x, y, G), (x, y, G+4), 2.35, rak, 16); pret('ow_pas%d_%d' % (i, k), (x, y, G+1.2), (x, y, G+2.6), 2.5, strona, 16)
        o = graniasto('czubek%d_%d' % (i, k), okr(2.35), 0, 4.6, rak, M.Translation((x, y, G+4)), 0)
        for v in o.data.vertices[48:]: v.co.x *= .28; v.co.y *= .28
# --- plaski nos nad cylindrem: szesciokat z gruba krawedzia i dwoma zebrami
nos = [(-11, 14.5), (-11, -14.5), (-18.5, -15.5), (-30, -6), (-30, 6), (-18.5, 15.5)]
rozb = mat('roz_blat', (142, 131, 136), .3, .3); P('nos_rant', nos, Z-10, Z-2.4, rozg, .6); P('nos_spod', wewn(nos, .5), Z-11.2, Z-10, fuga); P('nos_blat', wewn(nos, .6), Z-2.4, Z-.6, rozb, .3)
for i in range(6): j = (i+1) % 6; pret('nos_kraw%d' % i, (*nos[i], Z-1.2), (*nos[j], Z-1.2), .85, rama, 8)
for i in (2, 3, 4, 5): pret('nos_pion%d' % i, (*nos[i], Z-10.6), (*nos[i], Z-1), 1.1 if i in (3, 4) else .8, fuga, 8)
for i, (p, q) in enumerate((((-11, 4), (-29.6, 4)), ((-11, -4), (-29.6, -4)))): pret('nos_zebro%d' % i, (*p, Z-.5), (*q, Z-.5), .75, rama, 8)
for i, (x, y) in enumerate(((-18, 9.5), (-18, -9.5))): graniasto('nos_krag%d' % i, okr(2), Z-.6, Z-.2, rozc, M.Translation((x, y, 0))); graniasto('nos_kragw%d' % i, okr(1.4), Z-.6, Z-.05, rozb, M.Translation((x, y, 0)))
# --- cylinder: gladki, z trzema plytkimi szwami i owalnymi wlazami
T = M.Translation((-17.3, 0, 0)); cy = graniasto('cylinder', okr(13.3), 0, Z-11, roz, T); [setattr(q, 'use_smooth', True) for q in cy.data.polygons if len(q.vertices) == 4]; graniasto('stopa', okr(14), 0, 2.4, roz, T, .8)
for i, z in enumerate((21, 40)): graniasto('szew%d' % i, okr(13.42), z, z+.7, rozc, T); graniasto('szew_j%d' % i, okr(13.6), z+.7, z+1.5, jas, T, .3)
for i, (k, z, sx, sz) in enumerate(((-163, 13, 2.5, 4.3), (163, 13, 2.5, 4.3))):
    t = T @ obrot(k) @ M.Translation((12.9, 0, z)) @ M.Rotation(math.pi/2, 4, 'Y'); graniasto('wlaz_r%d' % i, [((sz+.8)*x, (sx+.8)*y) for x, y in kol], 0, .9, rozc, t); graniasto('wlaz%d' % i, [(sz*x, sx*y) for x, y in kol], 0, 1.3, roz, t, .3)
# --- dwie jednakowe sciany boczne (na lewej widac te same laczniki i wsporniki co na prawej)
def sciana(nr, p, q, zn):
    u = V(q)-V(p); L = u.length; mt = M.Translation((*p, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z') @ M.Diagonal((1, zn, 1, 1))
    K = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek('%s_%d' % (n, nr), x0, x1, y0, y1, z0, z1, m, mt, f)
    K('slup', 0, 1.7, -.6, 2, 0, Z-9, fuga); K('slup2', L-1.8, L, -.6, 2, 0, Z-9, rama); K('dol', 1.6, L-1.8, -.2, 2.4, 2, 12.5, bord); K('prog', -2, L+1, -2, 2, 0, 1.5, jas, .4)
    for z in (13, 33): K('lacznik%d' % z, -9, 1.7, -5.4, 3, z+3, z+13, jas, .8)
    for z in (13, 33):
        K('wneka%d' % z, 1.7, L-1.8, 1, 2.6, z, z+15, wnek); K('polka%d' % z, 1.8, L-5, -2.6, 1.4, z, z+2.6, pol, .8); K('nadproze%d' % z, 1.7, L-1.8, -.5, 2.4, z+15, z+19.6 if z == 13 else Z-9, mur)
        for i in range(4): K('przegroda%d_%d' % (z, i), 3.2+i*3.1, 4.5+i*3.1, .5, 1.4, z+2, z+10, prz)
        x = L-8.4; pts = [(x+1.9, z), (x+4.7, z), (x+4.7, z+5), (x+6.6, z+8), (x+6.6, z+13), (x, z+13), (x, z+8), (x+1.9, z+5)]; os_ = mt @ M(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); graniasto('wspornik%d_%d' % (z, nr), pts, -1, 3.6, jas, os_, .4)
sciana(0, D, Cp, 1); sciana(1, F, A, -1)
# --- tyl: ryflowana blacha, listwa w kolorze strony, ciemny wylot jak w b-u-rocketext
def tyl(nr, p, q):
    u = V(p)-V(q); L = u.length; return L, M.Translation((*q, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z')
L, mt = tyl(0, A, Bp); klocek('tyl', 1.5, L-1.5, -.6, 2.4, 0, Z-9, szar, mt)
for i in range(9): klocek('tyl_zebro%d' % i, 3+i*3.95, 4.4+i*3.95, -1.5, 0, 3, Z-13, szar, mt, .4)
klocek('tyl_listwa', 1.5, L-1.5, -1.8, 0, 24, 26.4, rama, mt, .4); klocek('ow_tyl', 9, L-9, -1.9, 0, Z-17, Z-11.5, strona, mt, .4)
L, mt = tyl(1, Bp, Cp); klocek('tyl_p', 1.5, L-1.5, -.6, 2.4, 0, Z-9, szar, mt)
for i in range(9): klocek('tyl_pz%d' % i, 2.8+i*3.85, 4.2+i*3.85, -1.5, 0, 3, Z-13, szar, mt, .4)
klocek('ow_tylp', 11, L-11, -1.9, 0, Z-17, Z-11.5, strona, mt, .4)
mt = M.Translation((-29.5, 0, 0)) @ M.Rotation(-math.pi/2, 4, 'Z'); os_ = mt @ M(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)));      # lacznik z fabryka przed walcem
pr = lambda s: [(-8*s, 0), (8*s, 0), (8*s, 15*s), (4.2*s, 24*s), (-4.2*s, 24*s), (-8*s, 15*s)]
o = graniasto('wylot', pr(1), 0, 11, wyl, os_, .8); graniasto('wylot_kol', pr(1.08), 9.4, 11.6, rama, os_, .5); graniasto('wylot_dziura', [(x, y+1.4) for x, y in pr(.84)], 11.5, 11.8, ciem, os_)
for i in (-1, 1): klocek('wylot_zebro%d' % i, i*3-.6, i*3+.6, -9.4, 0, 23, 25, rama, mt, .3)
bpy.context.view_layer.update()
for o in SC.objects:
    if o.type == 'MESH': o.matrix_world = obrot(60) @ M.Translation((0, 5.2, 0)) @ obrot(180) @ o.matrix_world
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
