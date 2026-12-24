"""Osobna glowa z kaszkietem (72 klatki w grze, jak People/m-Nhead), PLEC=m albo f. blender.exe -b --factory-startup --python glowa_kaszkiet.py
Kolory jak w grze: kazda strefa ma swoja rampe palety glowy (nazwa materialu):
 ow_czapka = rampa 1 (kolor czapki), ow_skora = rampa 2 (skora z XichtEd), ow_wlosy_M / ow_wlosy_C = wlosy karku i skroni (litery M, C), ow_broda_Y / ow_broda_O = broda i wasy (litery Y, O; bez brody = skora)."""
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wspolne.py'), encoding='utf8').read().replace("os.path.abspath(__file__)", repr(os.path.abspath(__file__))), 'wspolne.py', 'exec'))
COL.name = 'Glowa'; KOB = os.environ.get('PLEC', 'm') == 'f'; NAZ = 'glowa-kaszkiet-'+('f' if KOB else 'm')
SKO, WLO, CZA = (196, 146, 112), (84, 56, 32), (92, 96, 103)
M = {'ow_skora': mat('ow_skora', SKO, .6, bump=.12, scale=90), 'ow_wlosy_M': mat('ow_wlosy_M', WLO, .7, grain=.35, bump=.5, scale=160), 'ow_wlosy_C': mat('ow_wlosy_C', WLO, .7, grain=.35, bump=.5, scale=160), 'ow_broda_Y': mat('ow_broda_Y', SKO, .6, bump=.12, scale=90), 'ow_broda_O': mat('ow_broda_O', SKO, .6, bump=.12, scale=90)}
MC = mat('ow_czapka', CZA, .9, grain=.14, bump=.15, scale=420); MO, MT, MB = mat('oczy_bialka', (214, 208, 200), .3), mat('oczy_teczowki', (52, 74, 88), .25), mat('ow_brwi', (60, 40, 24), .8)
# ---------- czaszka i twarz: przekroje (z, pol szerokosci, przod, tyl), przod = -Y ----------
PR = [(1.470, .050, .030, .066), (1.500, .049, .034, .062), (1.525, .050, .050, .060), (1.537, .034, .094, .060), (1.548, .044, .101, .062), (1.565, .055, .102, .068), (1.585, .0625, .100, .076), (1.605, .068, .099, .084), (1.625, .071, .098, .090), (1.645, .0735, .096, .093), (1.665, .075, .095, .095), (1.685, .0755, .097, .096), (1.705, .0755, .097, .096), (1.725, .073, .092, .093), (1.745, .065, .080, .083), (1.762, .047, .056, .060), (1.770, .018, .020, .024)]
if KOB:      # wezsza szczeka i szyja, delikatniejszy podbrodek
    PR = [(z, a*(.80 if z < 1.532 else .86+.10*ss(1.56, 1.66, z)), f*(.84 if z < 1.532 else .965), b*(.84 if z < 1.532 else .97)) for z, a, f, b in PR]
NO, BR, US = (.72, .3, 1.5) if KOB else (1., 1., 1.)      # nos, luki brwiowe, usta
N = 40; g = lambda x, s: math.exp(-(x/s)**2)
def pkt(z, a, f, b, j):
    t = 2*pi*j/N; s, c = sin(t), cos(t); e = 2/2.35; x = a*math.copysign(abs(s)**e, s); y = -(f if c > 0 else b)*math.copysign(abs(c)**e, c); ax = abs(x)
    if c > 0:
        y -= NO*.030*g(x, .010)*ss(1.668, 1.622, z)*ss(1.606, 1.616, z)+.012*g(x, .008)*ss(1.60, 1.625, z)*ss(1.69, 1.665, z)      # nos
        y += .013*g(ax-.031, .016)*g(z-1.660, .013)                                                                        # oczodoly
        y -= BR*.006*g(ax-.030, .022)*g(z-1.681, .008)+US*(.006*g(x, .017 if KOB else .020)*g(z-1.592, .006)+.006*g(x, .016 if KOB else .022)*g(z-1.577, .005))+.007*g(x, .018)*g(z-1.550, .011)      # luki brwiowe, usta, broda
        y += .005*g(x, .024)*g(z-1.5845, .0028)+.004*g(x, .02)*g(z-1.566, .004); y -= .005*g(ax-(.043 if KOB else .046), .018)*g(z-1.632, .014); y += .006*g(ax-.050, .014)*g(z-1.598, .014)      # szczelina ust, kosci policzkowe, policzki
    return V((x, y+.004, z))
Z = []      # zageszczenie przekrojow co 5 mm
z = 1.470
while z < 1.7685: Z.append((z, *lerp(PR, z))); z += .005
Z.append((1.770, .012, .014, .016)); h = mk('glowa_twarz', *grid([[pkt(*r, j) for j in range(N)] for r in Z], True, True), M['ow_skora'], None, sub=1)
for k in ('ow_wlosy_M', 'ow_wlosy_C', 'ow_broda_Y', 'ow_broda_O'): h.data.materials.append(M[k])
def strefa(p):      # te same strefy co w glowach z gry
    if p.z < 1.532: return 0
    if p.y < -.055 and abs(p.x) < .030 and p.z < 1.573: return 3
    if (p.y < .010 and p.z < 1.585 and p.z < 1.600-.3*max(0, -p.y-.06)) or (abs(p.x) < .034 and p.y < -.085 and 1.5935 < p.z < 1.6085): return 4
    return 0
for f in h.data.polygons: f.material_index = 0 if KOB else strefa(f.center)      # u kobiet nie ma stref brody
if KOB:
    MU = mat('usta', (182, 118, 98), .45); h.data.materials.append(MU)
    for f in h.data.polygons:
        c = f.center
        if c.y < -.08 and (abs(c.x)/.0195)**2+((c.z-1.5845)/(.0098 if c.z < 1.5845 else .0082))**2 < 1: f.material_index = len(h.data.materials)-1
for s in (1, -1):
    q = Matrix.Translation((s*.0775, .010, 1.637))@Matrix.Rotation(s*radians(-18), 4, 'Z')@Matrix.Rotation(radians(-8), 4, 'X')      # ucho
    def el(a, b, x, n=18): return [q@V((s*x, a*sin(2*pi*j/n)*(1 if sin(2*pi*j/n) > 0 else .8), b*cos(2*pi*j/n)-.004*(cos(2*pi*j/n) < -.5))) for j in range(n)]
    mk('glowa_ucho_%s' % 'RL'[s > 0], *grid([el(.010, .020, -.008), el(.016, .029, .001), el(.019, .032, .008), el(.017, .030, .012), el(.012, .023, .009), el(.007, .014, .003)], True, True), M['ow_skora'], None, sub=1)
    c = V((s*.031, -.0735, 1.660)); n = V((s*.10, -1, 0)).normalized()
    ob = mk('glowa_oko_%s' % 'RL'[s > 0], *grid([[c+V((.0125*cos(u)*cos(2*pi*j/14), -.0125*sin(u), .0125*cos(u)*sin(2*pi*j/14))) for j in range(14)] for u in [radians(k) for k in (-40, 0, 35, 65, 88)]], True, True), MO, None)
    disc('glowa_teczowka_%s' % 'RL'[s > 0], c+n*.0118, n, .0056, .0016, MT, None)
    for nm, zz, dz in (('gora', 1.6665, .0045), ('dol', 1.6535, -.003)):      # powieki
        P = [V((c.x+.0155*cos(u), c.y-.0145*sin(u)**.7 if sin(u) > 0 else c.y, 1.660+(zz-1.660)*sin(u))) for u in [pi*k/8 for k in range(9)]]; mk('glowa_powieka_%s_%s' % (nm, 'RL'[s > 0]), *grid(tube(P, [(.0022, .0028)]*9, 8), True, True), M['ow_skora'], None, sub=1)
    P = [V((s*(.014+.036*k/7), -.1035+.020*(k/7)**2, 1.6770+.0055*sin(pi*(k/7)**.8))) for k in range(8)]; mk('glowa_brew_%s' % 'RL'[s > 0], *grid(tube(P, [(.0022, .0036)]*3+[(.002, .0032)]*3+[(.0015, .0022), (.0008, .001)], 8), True, True), MB, None, sub=1)
# ---------- wlosy: cienka warstwa na skroniach i karku, wystaje spod czapki ----------
def wl(p): return p.y > (.004 if p.z < 1.650 else -.040) and p.z > 1.572+.55*max(0, .060-p.y)
src = [f for f in h.data.polygons if wl(f.center) and f.center.z < 1.735]; ids = sorted({i for f in src for i in f.vertices}); mp = {i: k for k, i in enumerate(ids)}
PO = [h.data.vertices[i].co.copy() for i in ids]; NO = [h.data.vertices[i].normal.copy() for i in ids]; ed = {}
for f in src:
    for a, b in f.edge_keys: ed[a, b] = ed.get((a, b), 0)+1
sa = {}
for (a, b), n in ed.items():
    if n == 1: sa.setdefault(mp[a], []).append(mp[b]); sa.setdefault(mp[b], []).append(mp[a])
for _ in range(14): PO = [(p*2+PO[sa[i][0]]+PO[sa[i][1]])/4 if len(sa.get(i, ())) == 2 else p for i, p in enumerate(PO)]      # gladka linia wlosow zamiast schodkow
w = mk('glowa_wlosy', [p+n*.0035 for p, n in zip(PO, NO)], [tuple(mp[i] for i in f.vertices) for f in src], M['ow_wlosy_M'], None, solid=.004, offs=-1); w.data.materials.append(M['ow_wlosy_C'])
for f in w.data.polygons: f.material_index = int(f.center.y <= .018)
if KOB:      # wlosy do brody zaczesane za uszy (jak na portrecie), wszystkie w rampie M
    WM = M['ow_wlosy_M']; bob = []
    for z, a, y0, y1, w_ in ((1.715, .079, -.030, .098, .010), (1.690, .084, -.030, .108, .014), (1.660, .090, .004, .116, .018), (1.625, .096, .016, .122, .022), (1.590, .099, .018, .122, .024), (1.555, .097, .012, .115, .024), (1.525, .089, .004, .104, .020), (1.505, .076, .006, .090, .010)):
        o_ = [V((a*math.cos(t)*(1+.018*math.sin(t*23+z*30)), y0+(y1-y0)*math.sin(t)**.75, z)) for t in [pi*k/40 for k in range(41)]]; i_ = [V((p.x*(1-w_/a), y0+.004+(p.y-y0)*(1-w_/(y1-y0)), z)) for p in o_[::-1]]; bob.append(o_+i_)
    mk('glowa_wlosy_boczne', *grid(bob, True, True), WM, None, sub=1)
    for f in w.data.polygons: f.material_index = 0
# ---------- kaszkiet ----------
NN = 96; ku = lambda p: V((p.x, p.y, p.z+.006+.11*(p.y+.02)))
CZ = [(1.688, .0835, .1050, -.001), (1.692, .0870, .1090, -.001), (1.706, .0880, .1105, -.001), (1.711, .0900, .1130, -.002), (1.722, .1000, .1230, -.004), (1.738, .1070, .1310, -.006), (1.752, .1060, .1300, -.007), (1.766, .0980, .1210, -.005), (1.777, .0800, .1000, -.002), (1.784, .0520, .0660, .0), (1.787, .0200, .0260, .001)]
def cz(z, a, b, c, j):
    t = 2*pi*j/NN; o = max(0, min(1, (z-1.708)/.02)); f = 1-.045*o*(.5+.5*cos(8*t+pi))**10*(z < 1.785)      # osiem klinow
    f *= 1+.012*o*sin(5*t+z*90)*(1-abs(sin(t))*.4); zz = z-.012*o*max(0, cos(t))**2*(a > .06)                 # miekkie faldy, przod opada na daszek
    return ku(V((a*f*sin(t), c-b*f*cos(t), zz)))
mk('czapka_glowna', *grid([[cz(*r, j) for j in range(NN)] for r in CZ], True, True), MC, None, sub=1)
disc('czapka_guzik', ku(V((0, .001, 1.788))), V((0, -.16, 1)).normalized(), .010, .006, MC, None)
R = []
for r, dz in ((-.006, .004), (.010, .004), (.024, .000), (.036, -.006), (.043, -.011)): R.append([ku(V(((.0865+r*.35)*sin(t), -.002-(.1085+r*cos(t*.75))*cos(t), 1.7005+dz-.010*(t/1.1)**2))) for t in [radians(-64+128*j/20) for j in range(21)]])
mk('czapka_daszek', *grid(R), MC, None, sub=1, solid=.006, offs=0)
e = bpy.data.objects.new('PUNKT_GLOWY', None); COL.objects.link(e); e.location = (0, 0, 1.50); e.empty_display_size = .05
for o in OBJ: o.parent = e; o.matrix_parent_inverse = e.matrix_basis.inverted()
SC['opis'] = 'SSMod: glowa z kaszkietem do 72 klatek (0-35 prosto, 36-71 pochylona). Materialy ow_* = rampy palety glowy.'
print('OBIEKTY', len(OBJ), 'TROJKATY', sum(len(p.vertices)-2 for o in OBJ for p in o.data.polygons)); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, '..', NAZ+'.blend'), compress=True)
