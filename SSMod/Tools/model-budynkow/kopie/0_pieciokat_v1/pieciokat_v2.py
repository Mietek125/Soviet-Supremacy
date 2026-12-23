"""Budynek z rakietami na dachu (USA, beta), piaty screen Mietka; wyzsza wersja b-u-rocketext z gry (z niej tyl, lewa sciana i wylot).
blender.exe -b --factory-startup --python pieciokat.py -- <katalog> [zapisz.blend]. Wspolrzedne zmierzone na screenie: x = X, y = (Y - .670 z)/.742."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); Z = 58.
def mat(n, k, z=.2, sk=.25, me=0, sw=0, wy=.15): return material(n, C(*k), z, sk, None, me, .55, wy, sw)
roz = mat('roz', (176, 163, 168), .16, .12, 0, .30); rozg = mat('roz_gora', (150, 138, 144), .25, .3, 0, .05); rozc = mat('roz_ciemny', (112, 100, 108), .25, .2, 0, .12); jas = mat('roz_jasny', (198, 188, 193), .12, .2, 0, .32)
rama = mat('rama', (84, 86, 94), .35, .25, 0, .06); ram2 = mat('rama_jasna', (108, 113, 122), .4, .25, 0, .08); fuga = mat('fuga', (44, 46, 52), .2); mur = mat('mur', (84, 80, 86), .35, .2, 0, .10); bord = mat('mur_dol', (74, 56, 64), .4, .25, 0, .14); ciem = mat('ciemny', (22, 22, 25), .2)
wnek = mat('wneka', (96, 100, 94), .35, .3, 0, .16); prz = mat('przegroda', (138, 146, 140), .3, .3, 0, .22); pol = mat('polka', (138, 147, 158), .2, .2, 0, .30); podl = mat('podloga', (170, 177, 166), .22, .3, 0, .06); rak = mat('rakieta', (206, 208, 202), .1, .3, 0, .08); szar = mat('blacha', (128, 132, 134), .4, .22, 0, .05); wyl = mat('wylot', (78, 80, 84), .3, .2, 0, .05); strona = material('ow_side', C(30, 60, 220), .1, .4)
A, Bp, Cp, D, F = (-27.4, 26.6), (11, 29.4), (28.5, -4.6), (2.4, -11.2), (-25, -2.8); obr = [A, Bp, Cp, D, F]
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
G = Z-8; P('dno', wewn(obr, 5), G-3, G, podl); kr = V((2.9, 6.2)).normalized(); bok = V((kr.y, -kr.x)); s0 = V((-1.2, 7.4))
def skos(p0, p1, q0, q1): return [tuple(s0+kr*p+bok*q) for p, q in ((p0, q0), (p1, q0), (p1, q1), (p0, q1))]
P('rynna', skos(-11.5, 12.5, -5.4, 6.4), G, G+.4, ciem); P('rynna_l', skos(-11.5, 12.5, -6.4, -5.4), G, G+2, ram2, .3); P('rynna_p', skos(-11.5, 12.5, 6.4, 7.4), G, G+2, ram2, .3); P('plyta_t', [(6.5, 21), (10, 22.4), (15.4, 12), (11.5, 11)], G, G+2.6, podl, .5)
for y in (3, 6, 9): pret('ryflowanie%d' % y, (11.5-y*.2, y-5, G+.2), (21.5-y*.45, y-3.6, G+.2), .35, szar, 6)
for k, (x0, y0) in enumerate(((-6.3, 2.6), (-1.3, -1.6))):
    for i in range(3):
        x, y = x0+i*2.9, y0+i*6.2; pret('rakieta%d_%d' % (i, k), (x, y, G), (x, y, G+4), 2.35, rak, 16); pret('ow_pas%d_%d' % (i, k), (x, y, G+1.2), (x, y, G+2.6), 2.5, strona, 16)
        o = graniasto('czubek%d_%d' % (i, k), okr(2.35), 0, 4.6, rak, M.Translation((x, y, G+4)), 0)
        for v in o.data.vertices[48:]: v.co.x *= .28; v.co.y *= .28
# --- plaski nos nad cylindrem: szesciokat z gruba krawedzia i dwoma zebrami
nos = [(-25, -2.6), (-12.3, -.6), (2.6, -10.8), (1.6, -20.8), (-14.6, -25.4), (-22.8, -19.6)]
rozb = mat('roz_blat', (142, 131, 136), .3, .3); P('nos_rant', nos, Z-10, Z-2.4, rozg, .6); P('nos_spod', wewn(nos, .5), Z-11.2, Z-10, fuga); P('nos_blat', wewn(nos, .6), Z-2.4, Z-.6, rozb, .3)
for i in range(6): j = (i+1) % 6; pret('nos_kraw%d' % i, (*nos[i], Z-1.2), (*nos[j], Z-1.2), .85, rama, 8)
for i in (3, 4, 5): pret('nos_pion%d' % i, (*nos[i], Z-10.6), (*nos[i], Z-1), 1.25 if i == 4 else .8, fuga, 8)
for i, (p, q) in enumerate((((-11.6, -2), (-19.6, -21.2)), ((-4.8, -6.4), (-12.6, -24.2)))): pret('nos_zebro%d' % i, (*p, Z-.5), (*q, Z-.5), .75, rama, 8)
for i, (x, y) in enumerate(((-18.4, -6), (-3, -15.4))): graniasto('nos_krag%d' % i, okr(2), Z-.6, Z-.2, rozc, M.Translation((x, y, 0))); graniasto('nos_kragw%d' % i, okr(1.4), Z-.6, Z-.05, rozb, M.Translation((x, y, 0)))
# --- cylinder: gladki, z trzema plytkimi szwami i owalnymi wlazami
T = M.Translation((-11.3, -14.2, 0)); graniasto('cylinder', okr(13.3), 0, Z-11, roz, T); graniasto('stopa', okr(14), 0, 2.4, roz, T, .8)
for i, z in enumerate((21, 40)): graniasto('szew%d' % i, okr(13.42), z, z+.7, rozc, T); graniasto('szew_j%d' % i, okr(13.6), z+.7, z+1.5, jas, T, .3)
for i, (k, z, sx, sz) in enumerate(((-103, 13, 2.5, 4.3), (-135, 13, 1.9, 3))):
    t = T @ obrot(k) @ M.Translation((12.9, 0, z)) @ M.Rotation(math.pi/2, 4, 'Y'); graniasto('wlaz_r%d' % i, [((sz+.8)*x, (sx+.8)*y) for x, y in kol], 0, .9, rozc, t); graniasto('wlaz%d' % i, [(sz*x, sx*y) for x, y in kol], 0, 1.3, roz, t, .3)
# --- dwie jednakowe sciany boczne (na lewej widac te same laczniki i wsporniki co na prawej)
def sciana(nr, p, q, zn):
    u = V(q)-V(p); L = u.length; mt = M.Translation((*p, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z') @ M.Diagonal((1, zn, 1, 1))
    K = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek('%s_%d' % (n, nr), x0, x1, y0, y1, z0, z1, m, mt, f)
    K('slup', 0, 1.7, -.6, 2, 0, Z-9, fuga); K('slup2', L-1.8, L, -.6, 2, 0, Z-9, rama); K('dol', 1.6, L-1.8, -.2, 2.4, 2, 12.5, bord); K('prog', -2, L+1, -2, 2, 0, 1.5, jas, .4)
    for z in (13, 33):
        K('wneka%d' % z, 1.7, L-1.8, 1, 2.6, z, z+15, wnek); K('polka%d' % z, 1.8, L-7.6, -2.6, 1.4, z, z+2.6, pol, .8); K('nadproze%d' % z, 1.7, L-1.8, -.5, 2.4, z+15, z+19.6 if z == 13 else Z-9, mur)
        for i in range(4): K('przegroda%d_%d' % (z, i), 3.2+i*3.1, 4.5+i*3.1, .5, 1.4, z+2, z+10, prz)
        x = L-8.4; pts = [(x, z-1), (x+2, z-1), (x+2.6, z+5), (x+6.6, z+10), (x+6.6, z+13), (x, z+13)]; os_ = mt @ M(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); graniasto('wspornik%d_%d' % (z, nr), pts, 0, 3.6, jas, os_, .5)
sciana(0, D, Cp, 1); sciana(1, F, A, -1)
for i, (x0, x1, y0, y1) in enumerate(((-6, 3, -25.4, -12), (-28.8, -20, -10.5, -1.5))):
    for z in (12, 37): klocek('lacznik%d_%d' % (i, z), x0, x1, y0, y1, z, z+9.5, jas, None, 1.2); klocek('lacznik_r%d_%d' % (i, z), x0-.7, x1-1.5, y0+.8, y1, z-.8, z+10.3, rozc, None, 1.2)
# --- tyl: ryflowana blacha, listwa w kolorze strony, ciemny wylot jak w b-u-rocketext
def tyl(nr, p, q):
    u = V(p)-V(q); L = u.length; return L, M.Translation((*q, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z')
L, mt = tyl(0, A, Bp); klocek('tyl', 1.5, L-1.5, -.6, 2.4, 0, Z-9, szar, mt)
for i in range(9): klocek('tyl_zebro%d' % i, 3+i*3.95, 4.4+i*3.95, -1.5, 0, 3, Z-13, szar, mt, .4)
klocek('tyl_listwa', 1.5, L-1.5, -1.8, 0, 24, 26.4, rama, mt, .4); klocek('ow_tyl', 9, L-9, -1.9, 0, Z-17, Z-11.5, strona, mt, .4)
L, mt = tyl(1, Bp, Cp); klocek('tyl_p', 1.5, L-1.5, -.6, 2.4, 0, Z-9, szar, mt)
for i in range(9): klocek('tyl_pz%d' % i, 2.8+i*3.85, 4.2+i*3.85, -1.5, 0, 3, Z-13, szar, mt, .4)
klocek('ow_tylp', 11, L-11, -1.9, 0, Z-17, Z-11.5, strona, mt, .4)
os_ = mt @ M.Translation((L/2, 0, 0)) @ M(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); pr = lambda s: [(-8*s, 0), (8*s, 0), (8*s, 15*s), (4.2*s, 24*s), (-4.2*s, 24*s), (-8*s, 15*s)]
o = graniasto('wylot', pr(1), 0, 11, wyl, os_, .8); graniasto('wylot_kol', pr(1.08), 9.4, 11.6, rama, os_, .5); graniasto('wylot_dziura', [(x, y+1.4) for x, y in pr(.84)], 11.5, 11.8, ciem, os_)
for i in (-1, 1): klocek('wylot_zebro%d' % i, i*3-.6, i*3+.6, -9.4, 0, 23, 25, rama, mt @ M.Translation((L/2, 0, 0)), .3)
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
