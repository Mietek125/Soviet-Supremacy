"""Budynek z rakietami na dachu (USA, beta), piaty screen Mietka; krewny b-u-rocketext z gry, ale wyzszy.
blender.exe -b --factory-startup --python pieciokat.py -- <katalog> [zapisz.blend]. Tyl i prawy bok sa dopowiedziane."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); Z = 58.
roz = material('roz', C(172, 158, 164), .28, .12); rozc = material('roz_ciemny', C(118, 106, 114), .3, .2); rama = material('rama', C(84, 88, 98), .4, .2, None, .1, .5); ram2 = material('rama_jasna', C(128, 136, 146), .3, .2, None, .2, .45)
mur = material('mur', C(104, 98, 108), .4, .2, None); ciem = material('ciemny', C(18, 18, 20), .3, .3); wnek = material('wneka', C(120, 124, 116), .4, .3); ziel = material('plyty', C(166, 176, 158), .3, .15); rak = material('rakieta', C(214, 216, 210), .2, .3, None, .25, .3); bial = material('wspornik', C(206, 200, 204), .2, .3); pol = material('polka', C(150, 158, 170), .25, .2, None, .1, .5, .25, .3); wsb = material('wspornik2', C(214, 208, 212), .15, .3, None, 0, .5, .25, .18); rozj = material('roz_lacznik', C(186, 172, 178), .25, .15, None, 0, .5, .25, .28); strona = material('ow_side', C(30, 60, 220), .1, .4)
A, Bp, Cp, D, F = (-27.7, 26.9), (12, 28.2), (28.7, -5.2), (2, -10.5), (-25.7, -1.3)
P = lambda n, p, z0, z1, m, f=0: graniasto(n, p if sum(p[i][0]*p[(i+1) % len(p)][1]-p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p))) > 0 else p[::-1], z0, z1, m, None, f)
def wewn(p, d): s = V((sum(q[0] for q in p)/len(p), sum(q[1] for q in p)/len(p))); return [tuple(s+(V(q)-s)*(1-d/(V(q)-s).length)) for q in p]
obr = [A, Bp, Cp, D, F]; P('bryla', wewn(obr, 1.5), 0, Z-6, mur); w = wewn(obr, 7.5)
for i in range(5):
    j = (i+1) % 5; P('obrzeze%d' % i, [obr[i], obr[j], w[j], w[i]], Z-9, Z+1, rama, 1.2)
    p, q = V(w[i]), V(w[j]); pret('listwa%d' % i, (*p, Z+1), (*q, Z+1), .7, ram2, 6); pret('naroze%d' % i, (*wewn(obr, 1)[i], 0), (*wewn(obr, 1)[i], Z-6), 1.5, ram2, 8)
# wnetrze dachu: jasne plyty i rakiety po skosie
P('dno_dachu', wewn(obr, 6), Z-7, Z-5, ciem); wd = wewn(obr, 8.5); P('plyta_l', [wd[0], (-3, 20), (-10.5, 1), wd[4]], Z-5.5, Z-3, ziel, .4); P('plyta_p', [(4, 1.5), (13, 14), wd[2], (0, -5)], Z-5.5, Z-3, ziel, .4); P('plyta_t', [(5, 20.5), wd[1], (14, 16), (10, 17)], Z-5.5, Z-1.5, ziel, .4)
for k in range(2):
    for i in range(3+k):
        x, y = ((-6.5+i*3.5, 5+i*5.2), (-2.2+i*3.7, -.6+i*5.2))[k]; pret('rakieta%d_%d' % (i, k), (x, y, Z-5), (x, y, Z-2.5), 2.1, rak, 12); o = graniasto('czubek%d_%d' % (i, k), [(2.1*math.cos(t), 2.1*math.sin(t)) for t in np.linspace(0, 2*math.pi, 12, endpoint=False)], 0, 3.6, rak, M.Translation((x, y, Z-2.5)))
        for v in o.data.vertices[12:]: v.co.x *= .3; v.co.y *= .3
klocek('ow_pas', -24, -6, 26.9, 28.6, 42, 47, strona, None, .4); klocek('ow_pas2', -3, 9, 27.4, 29.2, 42, 47, strona, None, .4)
# nos nad cylindrem: piec klinow z zebrami
nos = [(-27, -2.5), (-12, 0), (2.5, -10.5), (1.5, -21.5), (-14, -28), (-25.5, -21.5)]; sr = V((-12, -13))
P('nos_dol', nos, Z-9, Z-3.4, rozc, .8); v = [(x, y, Z-3.6) for x, y in nos]+[(sr.x+(x-sr.x)*.86, sr.y+(y-sr.y)*.86, Z+(.8 if i < 3 else -1.2)) for i, (x, y) in enumerate(nos)]
siatka('nos_gora', v, [(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)]+[(11, 10, 9, 8, 7, 6)], roz); m = bpy.data.objects['nos_gora']; m.data.update()
for i, (p, q) in enumerate((((-17, -2.5), (-21.5, -21.5)), ((-10, -3.5), (-14.5, -25)), ((1.4, -11.5), (.6, -20.6)), ((.6, -20.6), (-14, -26.6)), ((-14, -26.6), (-24.6, -20.8)))): pret('nos_zebro%d' % i, (*p, Z+.6), (*q, Z-1.4), .95, rama, 6)
# cylinder z opaskami, wlazami i zebrami z boku
def walec(n, r0, r1, z0, z1, mat, k=40): return luk(n, r0, r1, 0, 359.9, z0, z1, mat, k, .5)
cx, cy = -13, -12.5; T = M.Translation((cx, cy, 0)); kol = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2*math.pi, 40, endpoint=False)]
graniasto('cylinder', [(14*x, 14*y) for x, y in kol], 0, Z-8, roz, T)
for i, (z, h) in enumerate(((0, 4), (14, 1.4), (31, 1.4), (41, 2.6), (47, 3))): graniasto('opaska%d' % i, [(14.8*x, 14.8*y) for x, y in kol], z, z+h, roz if i != 1 else rozc, T, .4)
for i, (w_, z, sx, sz) in enumerate(((-97, 22.5, 2.6, 4.2), (-128, 22.5, 2.2, 3.4))):
    t = T @ obrot(w_) @ M.Translation((13.9, 0, z)) @ M.Rotation(math.pi/2, 4, 'Y'); graniasto('wlaz_r%d' % i, [((sz+1)*x, (sx+1)*y) for x, y in kol], 0, 1.3, rozc, t, .3); graniasto('wlaz%d' % i, [(sz*x, sx*y) for x, y in kol], 0, 1.8, roz, t, .4)
for i, w_ in enumerate((178, 196, 214)):
    for z in range(6, 46, 9): klocek('zebro%d_%d' % (i, z), 13, 17.4, -1.8, 1.8, z, z+6, roz, T @ obrot(w_), .8)
u = (V(Cp)-V(D)); L_ = u.length; mt = M.Translation((*D, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z')      # sciana D-C: x wzdluz, -y na zewnatrz
K = lambda n, x0, x1, y0, y1, z0, z1, m, f=0: klocek(n, x0, x1, y0, y1, z0, z1, m, mt, f)
for z in (17, 36): K('polka%d' % z, 1, L_-7, -5.2, 1, z, z+3, pol, 1); K('wneka%d' % z, 2, L_-3, -.6, 1.2, z+4, z+14, wnek); [K('okno%d_%d' % (z, i), 3+i*5, 6.6+i*5, -.9, 0, z+4.5, z+10, ziel) for i in range(3)]; K('wspornik%d' % z, L_-8, L_-3, -4.8, 0, z+5, z+11, wsb, .8); K('wsp_n%d' % z, L_-6.6, L_-4, -3.6, 0, z-4, z+6, wsb, .5)
for z in (18, 38): K('lacznik%d' % z, -7, 2.4, -9, 0, z-4, z+6, rozj, 1.2)
K('prog', -16, L_+1, -4, 1, 0, 2.6, roz, .6)
for i, (p, q) in enumerate(((A, Bp), (Bp, Cp), (F, A))):      # pozostale sciany
    u = V(q)-V(p); t = M.Translation((*p, 0)) @ M.Rotation(math.atan2(u.y, u.x), 4, 'Z'); s = 1
    for z in (4, 24): klocek('panel%d_%d' % (i, z), 5, u.length-5, *((-.5, 1.4) if s > 0 else (0, 1)), z, z+16, rama, t, .5); [klocek('zal%d_%d_%d' % (i, z, k), 7, u.length-7, .5, 2.3, z+2+k*4.4, z+4.4+k*4.4, ram2, t, .4) for k in range(3)]
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
