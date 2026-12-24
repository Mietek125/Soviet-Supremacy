"""Glowa w uszance z opuszczonymi nausznikami: PLEC=m, f albo a (malpa); PLEC=c: sama uszanka. blender.exe -b --factory-startup --python glowa_uszanka.py
Glowy z glowa_kaszkiet.py i glowa_czapka.py (ten sam kod), bez uszu i krotkich wlosow, bo zakrywa je futro."""
import os, re; KTO = os.environ.get('PLEC', 'm'); HE_ = os.path.dirname(os.path.abspath(__file__)); cz_ = lambda n: open(os.path.join(HE_, n), encoding='utf8').read(); T = cz_('glowa_kaszkiet.py')
MALPIA = re.search(r"MALPIA = '''\n(.*?)'''", cz_('glowa_czapka.py'), re.S)[1]
A, Bz, C = T.index('# ---------- czaszka i twarz'), T.index('# ---------- kaszkiet ----------'), T.index("e = bpy.data.objects.new('PUNKT_GLOWY'")
USZANKA = '''
import random; MALPA = KTO == 'a'; DZ = .012 if MALPA else 0.; MC.name = 'nieuzywany'; MC = mat('ow_czapka', (84, 88, 84), .9, grain=.14, bump=.15, scale=420); MU_ = mat('ow_futro_czapki', (112, 92, 72), .9, grain=.45, bump=.7, scale=170)
for o in list(OBJ):
    if o.name.startswith('glowa_ucho') or o.name == 'glowa_wlosy': OBJ.remove(o); bpy.data.objects.remove(o)
    elif o.name == 'glowa_wlosy_boczne':      # dlugie wlosy wezsze od futra
        for v_ in o.data.vertices: c = v_.co; c.x *= .84; c.y = c.y*.84 if c.y > 0 else c.y; c.z = c.z if c.z > 1.60 else 1.60+(c.z-1.60)*1.45
ku = lambda p: V((p.x, p.y+(.005 if MALPA else 0), p.z+DZ+.004+.05*(p.y+.02)))
NN = 72; CZ = [(1.690, .0830, .1045), (1.700, .0880, .1090), (1.730, .0905, .1115), (1.758, .0905, .1110), (1.776, .0850, .1040), (1.788, .0680, .0840), (1.794, .0400, .0500), (1.796, .0120, .0150)]
def cz(z, a, b, j): t = 2*pi*j/NN; f = 1-.02*(.5+.5*cos(4*t))**20*(z > 1.70)*(z < 1.795); return ku(V((a*f*sin(t), .001-b*f*cos(t), z)))      # cztery kliny, plaski wierzch
mk('czapka_glowna', *grid([[cz(*r, j) for j in range(NN)] for r in CZ], True, True), MC, None, sub=1)
def pas(nm, t0, t1, n, gora, dol, gr, odst):      # futrzany pas wokol glowy: przekroj (na zewnatrz, w dol, do srodka)
    S = []
    for i in range(n+1):
        u = i/n; t = t0+(t1-t0)*u; zg, zd = gora(t), dol(t); k = min(1, 5*min(u, 1-u)+.35); P = []
        for m in range(14):
            q = 2*pi*m/14; r = odst(t)+gr*k*(.5+.5*cos(q)); z = (zg+zd)/2+(zg-zd)/2*math.copysign(abs(sin(q))**.6, sin(q)); P.append(ku(V(((.0865+r)*sin(t), .001-(.1075+r)*cos(t), z))))
        S.append(P)
    return mk(nm, *grid(S, True, True), MU_, None, sub=1)
g_ = lambda x, s: math.exp(-(x/s)**2)
def dol(t):      # dlugie nauszniki po bokach, krotszy kark
    b = abs(math.atan2(sin(t), cos(t))); return 1.606-.044*g_(b-1.62, .34)+.115*ss(1.22, .92, b)
B1 = pas('czapka_nauszniki', radians(54), radians(306), 72, lambda t: 1.746, dol, .017, lambda t: .001)
B2 = pas('czapka_otok', radians(-57), radians(57), 32, lambda t: 1.752-.004*abs(t), lambda t: 1.692+.002*abs(t), .017, lambda t: .003)
r = random.Random(7); KE, KF = [], []; bpy.context.view_layer.update()
for o in (B1, B2):      # wlos futra
    for f in o.data.polygons:
        p, n = f.center, f.normal; ze = V((p.x, p.y, 0)).normalized()
        if n.dot(ze) < -.2: continue
        for _ in range(5):
            q = p+V([r.uniform(-.005, .005) for _ in range(3)]); d = (n*.7+V((r.uniform(-.3, .3), r.uniform(-.3, .3), -.8 if o == B1 else .5))).normalized(); l = r.uniform(.006, .012); u = n.cross(d).normalized()*.0018; i = len(KE)
            KE += [q-u-n*.002, q+u-n*.002, q+d*l]; KF.append((i, i+1, i+2))
mk('czapka_futro', KE, KF, MU_, None)
for s in (1, -1):      # troczki na koncach nausznikow
    x = s*.0985; P = [ku(V((x+s*.002*sin(k*1.7), -.002+.004*sin(k*1.1), 1.566-.0075*k))) for k in range(7)]; mk('czapka_troczek_%s' % 'RL'[s > 0], *grid(tube(P, [(.0016, .0016)]*7, 6), True, True), MC, None, sub=1)
'''
if KTO == 'c': S = T[:A]+USZANKA+T[C:]
elif KTO == 'a': S = T[:A]+MALPIA+USZANKA+T[C:]
else: S = T[:Bz]+USZANKA+T[C:]
z_, n_ = "NAZ = 'glowa-kaszkiet-'+('f' if KOB else 'm')", {'c': 'uszanka', 'a': 'glowa-uszanka-malpa'}.get(KTO, 'glowa-uszanka-'+KTO); assert S.count(z_) == 1 and S.count('glowa z kaszkietem do') == 1
exec(compile(S.replace(z_, 'NAZ = %r' % n_).replace('glowa z kaszkietem do', 'glowa w uszance do'), 'glowa_uszanka', 'exec'))
