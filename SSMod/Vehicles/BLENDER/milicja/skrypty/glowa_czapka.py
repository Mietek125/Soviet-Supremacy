"""Glowa w czapce z daszkiem (72 klatki w grze, jak People/m-Nhead): PLEC=m, f albo a (malpa); PLEC=c: sama czapka. blender.exe -b --factory-startup --python glowa_czapka.py
Ludzkie glowy sa takie jak w glowa_kaszkiet.py (ten sam kod), zmienia sie tylko czapka."""
import os; KTO = os.environ.get('PLEC', 'm'); HE_ = os.path.dirname(os.path.abspath(__file__)); T = open(os.path.join(HE_, 'glowa_kaszkiet.py'), encoding='utf8').read()
A, Bz, C = T.index('# ---------- czaszka i twarz'), T.index('# ---------- kaszkiet ----------'), T.index("e = bpy.data.objects.new('PUNKT_GLOWY'")
CZAPKA = '''
NN = 72; MALPA = KTO == 'a'; SX, SY, DZ, SZ = (.96, .96, .004, .70) if MALPA else (1., 1., 0., 1.)      # malpa: czapka nizsza i ciasniejsza
ku = lambda p: V((p.x*SX, p.y*SY+(.006 if MALPA else 0), 1.700+(p.z-1.700)*(SZ if p.z > 1.700 else 1)+DZ+.004+(.09 if MALPA else .07)*(p.y+.02)))
CZ = [(1.686, .0835, .1050, 0), (1.690, .0875, .1095, 0), (1.700, .0885, .1108, 0), (1.7125, .0885, .1108, 0), (1.7140, .0868, .1090, 1), (1.735, .0872, .1094, 1), (1.760, .0878, .1100, 1), (1.7800, .0880, .1102, 1), (1.7845, .0870, .1092, 1), (1.7865, .0835, .1055, 1), (1.7870, .0600, .0760, 1), (1.7872, .0150, .0190, 1)]      # polowka: pas, prosta scianka, plaski wierzch
def cz(z, a, b, w, j):
    t = 2*pi*j/NN; o = max(0, min(1, (z-1.714)/.06)); y = .001-b*cos(t); f = 1-.0016*sin(5*t+z*70)*w-.0014*sin(9*t-z*110)*w-.012*w*(z < 1.785)*max(math.exp(-((abs(abs(t-pi)-pi)-.62)/.035)**2), math.exp(-((abs(abs(t-pi)-pi)-1.9)/.035)**2))      # szwy pionowe i lekkie faldy
    return ku(V((a*f*sin(t), y*f, z+.007*o*(b/.11)*cos(t))))      # przod wyzszy
mk('czapka_glowna', *grid([[cz(*r, j) for j in range(NN)] for r in CZ], True, True), MC, None, sub=1)
for s in (1, -1):      # po dwa oczka z tylu
    for k, g_ in enumerate((112, 130)): t = radians(g_); p = ku(V((s*.0874*sin(t), .001-.1096*cos(t), 1.742))); n = V((s*sin(t)/.088, -cos(t)/.11, 0)).normalized(); disc('czapka_oczko_%d%d' % (s > 0, k), p, n, .0042, .0012, MC, None)
R = []
for r_, dz in ((-.008, .003), (.012, .003), (.034, .001), (.056, -.004), (.071, -.009), (.076, -.012)): R.append([ku(V(((.0865+r_*.10)*sin(t), .001-(.1085+r_*math.cos(t*.95)**.8)*cos(t), 1.6985+dz-.006*max(0, r_)/.076-.022*(t/1.1)**2*(.35+.65*max(0, r_)/.076)))) for t in [radians(-66+132*j/24) for j in range(25)]])      # wygiety daszek
mk('czapka_daszek', *grid(R), MC, None, sub=1, solid=.005, offs=0)
'''
MALPIA = '''
NO = 0; M['ow_skora'] = mat('ow_skora_', (150, 106, 78), .6, bump=.2, scale=90); M['ow_skora'].name = 'ow_skora'; M['ow_futro'] = mat('ow_futro', (74, 50, 32), .85, grain=.4, bump=.6, scale=150); MF = M['ow_futro']; MN = mat('nozdrza', (30, 20, 16), .8)
PR = [(1.470, .054, .034, .078), (1.500, .056, .040, .080), (1.525, .060, .054, .084), (1.540, .056, .066, .090), (1.555, .060, .072, .092), (1.575, .066, .076, .094), (1.600, .070, .078, .096), (1.625, .0735, .080, .098), (1.645, .0765, .080, .100), (1.665, .079, .084, .100), (1.680, .079, .086, .098), (1.695, .076, .080, .094), (1.715, .069, .070, .085), (1.735, .055, .055, .070), (1.750, .034, .036, .046), (1.757, .012, .014, .018)]
N = 48; g = lambda x, s: math.exp(-(x/s)**2)
def pkt(z, a, f, b, j):
    t = 2*pi*j/N; s, c = sin(t), cos(t); e = 2/2.3; x = a*math.copysign(abs(s)**e, s); y = -(f if c > 0 else b)*math.copysign(abs(c)**e, c); ax = abs(x)
    if c > 0:
        y -= .056*g(ax, .046)*ss(1.532, 1.556, z)*ss(1.640, 1.596, z)      # wysuniety pysk
        y -= .020*g(ax, .020)*g(z-1.622, .013)+.010*g(ax, .012)*ss(1.61, 1.63, z)*ss(1.675, 1.655, z)      # szeroki, plaski nos
        y += .020*g(ax-.031, .015)*g(z-1.654, .012)+.010*g(x, .05)*g(z-1.643, .010)      # gleboko osadzone oczy
        y -= .020*g(ax-.026, .030)*g(z-1.677, .0085)      # walek nad oczami
        y += .008*g(x, .040)*g(z-1.5735, .0032); y -= .004*g(x, .034)*g(z-1.584, .006)+.005*g(x, .028)*g(z-1.563, .006)      # szeroka szczelina ust, wargi
        y += .006*g(ax-.052, .012)*g(z-1.605, .016)
    return V((x, y+.004, z))
Z = []; z = 1.470
while z < 1.7545: Z.append((z, *lerp(PR, z))); z += .0045
Z.append((1.757, .010, .012, .014)); h = mk('glowa_twarz', *grid([[pkt(*r, j) for j in range(N)] for r in Z], True, True), M['ow_skora'], None, sub=1); h.data.materials.append(MF)
def futro(p): ax = abs(p.x); return p.z < 1.543 or p.z > 1.694 or p.y > -.030 or ax > .060-.25*max(0, 1.60-p.z)
for f in h.data.polygons: f.material_index = int(futro(f.center))
for s in (1, -1):
    q = Matrix.Translation((s*.086, .016, 1.646))@Matrix.Rotation(s*radians(-28), 4, 'Z')@Matrix.Rotation(radians(-6), 4, 'X')      # duze, odstajace uszy
    def el(a, b, x, n=20): return [q@V((s*x, a*sin(2*pi*j/n), b*cos(2*pi*j/n)-.004*(cos(2*pi*j/n) < -.5))) for j in range(n)]
    mk('glowa_ucho_%s' % 'RL'[s > 0], *grid([el(.013, .022, -.012), el(.023, .034, .002), el(.027, .038, .012), el(.025, .036, .017), el(.018, .028, .012), el(.009, .016, .004)], True, True), M['ow_skora'], None, sub=1)
    c = V((s*.031, -.0720, 1.655)); n = V((s*.10, -1, -.04)).normalized()
    mk('glowa_oko_%s' % 'RL'[s > 0], *grid([[c+V((.0115*cos(u)*cos(2*pi*j/14), -.0115*sin(u), .0115*cos(u)*sin(2*pi*j/14))) for j in range(14)] for u in [radians(k) for k in (-40, 0, 35, 65, 88)]], True, True), mat('oczy_malpy', (120, 84, 44), .25), None)
    disc('glowa_teczowka_%s' % 'RL'[s > 0], c+n*.0108, n, .0048, .0016, MN, None)
    for nm, zz in (('gora', 1.6615), ('dol', 1.6480)):
        P = [V((c.x+.0145*cos(u), c.y-.0135*sin(u)**.7 if sin(u) > 0 else c.y, 1.655+(zz-1.655)*sin(u))) for u in [pi*k/8 for k in range(9)]]; mk('glowa_powieka_%s_%s' % (nm, 'RL'[s > 0]), *grid(tube(P, [(.0026, .0032)]*9, 8), True, True), M['ow_skora'], None, sub=1)
bv = h.modifiers and bpy.context.evaluated_depsgraph_get(); from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update(); B_ = BVHTree.FromObject(h, bpy.context.evaluated_depsgraph_get())
for s in (1, -1):      # nozdrza na powierzchni nosa
    p, n, *_ = B_.ray_cast(V((s*.0115, -1, 1.6165)), V((0, 1, 0))); disc('glowa_nozdrze_%s' % 'RL'[s > 0], p-n*.0006, n, .0058, .0014, MN, None)
r = __import__('random').Random(4); KE, KF = [], []      # kepki futra: tyl glowy, kark, policzki i broda
for f in h.data.polygons:
    p = f.center
    if f.material_index != 1 or p.z > 1.700 or p.z < 1.500 or (p.y < .0 and p.z > 1.62) or (abs(p.x) > .068 and -.02 < p.y < .045 and 1.60 < p.z < 1.69): continue
    for _ in range(3):
        n = f.normal; o = p+V((r.uniform(-.004, .004), r.uniform(-.004, .004), r.uniform(-.003, .003))); d = (n*.55+V((0, .25 if p.y > 0 else -.1, -1))).normalized(); l = r.uniform(.014, .024)*(1.25 if p.y > .04 else .8); u = n.cross(d).normalized()*.0034; i = len(KE)
        KE += [o-u-n*.001, o+u-n*.001, o+d*l*.55+u*.7+n*.004, o+d*l*.55-u*.7+n*.004, o+d*l+n*.002]; KF += [(i, i+1, i+2, i+3), (i+3, i+2, i+4)]
mk('glowa_futro', KE, KF, MF, None)
'''
if KTO == 'c': S = T[:A]+CZAPKA+T[C:]
elif KTO == 'a': S = T[:A]+MALPIA+CZAPKA+T[C:]
else: S = T[:Bz]+CZAPKA+T[C:]
z_, n_ = "NAZ = 'glowa-kaszkiet-'+('f' if KOB else 'm')", {'c': 'czapka-z-daszkiem', 'a': 'glowa-czapka-malpa'}.get(KTO, 'glowa-czapka-'+KTO); assert S.count(z_) == 1 and S.count('glowa z kaszkietem do') == 1
exec(compile(S.replace(z_, 'NAZ = %r' % n_).replace('glowa z kaszkietem do', 'glowa w czapce z daszkiem do'), 'glowa_czapka', 'exec'))
