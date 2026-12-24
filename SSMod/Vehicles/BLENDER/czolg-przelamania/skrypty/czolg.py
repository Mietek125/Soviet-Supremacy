"""Superciezkie podwozie rosyjskie z obrazka Mietka ("czolg przelamania"). blender -b --factory-startup --python czolg.py -- <katalog> <typ> [plik.blend]
Uklad: przod +X, lewy bok +Y, 1 jednostka = 1 px, ziemia na z = 9 (jak p-r-heavyt). Typy: pod, gas (jedna gasienica, wlasny uklad), comb/siber/tesla (silnik), man/comp (sterowanie), calosc.
DUZY=1 zblizenia calosci (RURY=1 dodaje dwie rury z obrazka zamiast podstawy broni, REF=1 kamera dopasowana do obrazka). OD/DO/CO/FAZA ograniczaja klatki.
Klatki 0-35: obrot 60-10*i; 36-71: 6 kierunkow na pochylosciach; gasienica 3 fazy po 72."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); TYP = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto(); DUZY = bool(os.environ.get('DUZY')); RURY = bool(os.environ.get('RURY')); rl = random.Random(5)
panc = material('pancerz', C(86, 91, 67), .36, .09, (16., 5., .16), .12, .55, .2); blot = material('pancerz_blotnik', C(88, 90, 66), .36, .1, (18., 6., .14), .12, .55, .2); nos = material('stal_nosa', C(116, 121, 102), .16, .14, None, .2, .5, .1); szary = material('stal_szara', C(80, 82, 75), .2, .15, (18., 1.6, .2), .25, .5, .12)
stal = material('stal', C(150, 152, 150), .2, .3, None, .55, .3, .1); rdza = material('rdza', C(170, 112, 66), .3, .5, None, .1, .7, .1); zel = material('zeliwo', C(104, 100, 90), .25, .2, None, .3, .5, .2)
cie = material('ciemny', C(26, 27, 25), .3, .5); rysa = material('szczelina', C(34, 35, 27), .2, .4, None, 0, .8, 0); gum = material('guma', C(38, 38, 34), .2, .5); link = material('ogniwa', C(108, 107, 84), .22, .3, None, .2, .6, .15); strona = material('ow_side', C(190, 30, 26) if DUZY else C(82, 82, 82), .15, .3, None, 0, .6, .1)
def brud(m, kol, prog, sila, skala=.07):
    t = m.node_tree; b = t.nodes['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket; L = t.links; tc = t.nodes.new('ShaderNodeTexCoord'); no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = skala; no.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], no.inputs['Vector'])
    r = t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = prog; r.inputs[2].default_value = prog+.2; r.inputs[3].default_value = 0; r.inputs[4].default_value = sila; L.new(no.outputs[0], r.inputs[0])
    x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; L.new(r.outputs[0], x.inputs[0]); L.new(src, x.inputs[6]); x.inputs[7].default_value = kol; L.new(x.outputs[2], b.inputs['Base Color'])
for m in (panc, blot): brud(m, (1.35, .8, .48, 1), .5, .6)
brud(zel, (1.15, .8, .55, 1), .5, .5, .15); brud(link, (1.1, .85, .6, 1), .5, .5, .15)
def cieniuj(m, sila, zasieg):      # mocniejsze przyciemnienie zakamarkow
    for n in m.node_tree.nodes:
        if n.type == 'AMBIENT_OCCLUSION': n.inputs['Distance'].default_value = zasieg
        if n.type == 'MATH' and n.operation == 'POWER': n.inputs[1].default_value = sila
for m in (panc, blot, nos, szary, stal, zel, link): cieniuj(m, 2.6, 11)
cokol = panc.copy(); cokol.name = 'pancerz_cokol'
def malowane_cienie(m):      # plaskie plyty maja wszedzie to samo swiatlo, wiec cien przy szwach, krawedziach i cokole jest domalowany (wspolrzedne modelu)
    t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket; tc = N.new('ShaderNodeTexCoord'); se = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], se.inputs[0])
    def mat(op, *w):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, q in enumerate(w): L.new(q, n.inputs[i]) if hasattr(q, 'links') else setattr(n.inputs[i], 'default_value', q)
        return n.outputs[0]
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .12; no.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], no.inputs['Vector']); fal = mat('MULTIPLY', mat('SUBTRACT', no.outputs[0], .5), 9)      # nierowny brzeg cienia
    x = mat('ADD', se.outputs[0], fal); y = mat('ABSOLUTE', se.outputs[1]); f = None
    def cien(d, szer, sila):      # 1-sila przy d=0, zanika na odleglosci szer
        nonlocal f; q = mat('SUBTRACT', 1, mat('MULTIPLY', sila, mat('MAXIMUM', 0, mat('SUBTRACT', 1, mat('DIVIDE', mat('ABSOLUTE', d), szer))))); f = q if f is None else mat('MULTIPLY', f, q)
    yf = mat('ADD', y, mat('MULTIPLY', fal, .5))
    cien(mat('SUBTRACT', yf, 21.5), 7, .5); cien(mat('SUBTRACT', yf, 42), 6, .4)
    for x0 in ((10.5, -36.5) if m is panc else (-30, 18)): cien(mat('SUBTRACT', x, x0), 7, .38)
    cien(mat('SUBTRACT', x, -64), 16, .45); cien(mat('SUBTRACT', x, 51 if m is panc else 60), 9, .3)
    dx = mat('ADD', se.outputs[0], 24); r = mat('SQRT', mat('ADD', mat('MULTIPLY', dx, dx), mat('MULTIPLY', y, y))); cien(mat('MAXIMUM', 0, mat('SUBTRACT', mat('ADD', r, fal), 16)), 13, .5)
    v = N.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; L.new(src, v.inputs[0]); L.new(mat('MULTIPLY', f, 1.16), v.inputs['Scale']); L.new(v.outputs[0], b.inputs['Base Color'])
for m in (panc, blot): malowane_cienie(m)
import bmesh
def bryla(n, przekroje, mat, faza=.5):
    k = len(przekroje[0]); v = [p for q in przekroje for p in q]; f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(przekroje)-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((len(przekroje)-1)*k, len(przekroje)*k))]
    o = siatka(n, v, f, mat, None, faza); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def bok(n, prof, y0, y1, mat, faza=.5): return bryla(n, [[(x, y, z) for x, z in prof] for y in (y0, y1)], mat, faza)      # profil (x, z) wyciagniety wszerz
def belka(n, p, q, sz, wy, mat, faza=.5):
    p, q = V(p), V(q); d = q-p; return klocek(n, 0, d.length, -sz/2, sz/2, -wy/2, wy/2, mat, M.Translation(p) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(), faza)
def walec(n, x, y0, y1, z, r, mat, seg=20): return toczony(n, [(0, min(y0, y1)), (r, min(y0, y1)), (r, max(y0, y1)), (0, max(y0, y1))], mat, seg, mtx=M.Translation((x, 0, z)) @ M.Rotation(math.radians(-90), 4, 'X'))
def wzdluz(n, x, y, z, prof, mat, seg=20): return toczony(n, prof, mat, seg, mtx=M.Translation((x, y, z)) @ M.Rotation(math.radians(90), 4, 'Y'))      # profil (r, x) wzdluz pojazdu
SK = .9      # skala kadluba w grze
P0 = 40.      # wysokosc pokladu
def szew(n, pts, z=P0, sz=1.3):      # ciemna szczelina miedzy plytami
    for i in range(len(pts)-1): p, q = V((*pts[i], z+.05)), V((*pts[i+1], z+.05)); d = (q-p).normalized()*sz*.4; belka('%s%d' % (n, i), p-d, q+d, sz, .5, rysa, 0)
KY0 = -7      # srodek stanowiska kierowcy (na obrazku przesuniete w prawo)
def podwozie():
    bok('Dno', [(-60, 14), (44, 14), (49, 20), (49, 24), (30, 30), (-62, 30)], -21, 21, cie, .4)
    # poklad: szerokie plaskie plyty z zachodzacym brzegiem, przod pochylony ku dziobowi, otwor kierowcy
    for y0, y1, x1 in ((-22, KY0-8.5, 31), (KY0+8.5, 22, 31)): bok('Poklad_przod%.0f' % y0, [(10, 34), (10, P0), (x1, P0), (49.5, 31.5), (50.5, 29.5), (47.5, 19), (40, 19)], y0, y1, panc, .7)
    bok('Prog', [(44.6, 21), (44.6, 33.6), (49.5, 31.5), (50.5, 29.5), (47.5, 19)], KY0-8.6, KY0+8.6, panc, .6); klocek('Kabina_dno', 25, 46, KY0-8.6, KY0+8.6, 20, 22, cie); klocek('Fotel', 27, 30.5, KY0-5, KY0+5, 22, 30, gum, None, .8); klocek('Kabina_tyl', 24, 27.5, KY0-8.6, KY0+8.6, 20, P0-.2, cie)
    klocek('Poklad_mostek', 10, 27.6, KY0-8.7, KY0+8.7, 34, P0, panc, None, .5)
    bok('Poklad_tyl', [(-63, 30), (-60, P0-1.4), (-57, P0), (10.2, P0), (10.2, 33), (-63, 26)], -22, 22, panc, .7)
    bok('Plyta_srodek', [(-34, P0-1), (-34, P0+1.5), (7, P0+1.5), (9, P0-1)], -20, 20, panc, .9)
    # nierowne szwy jak na innych rosyjskich pojazdach
    szew('Szew_a', [(10.5, -21), (11.5, -13), (10, -4), (11.2, 6), (10, 14), (11, 21)]); szew('Szew_b', [(-36, -21), (-37.5, -9), (-35.6, 2), (-37, 12), (-36, 21)]); szew('Szew_c', [(28, 3), (20, 4.5), (12, 3.4)])
    for i in range(18): x = rl.uniform(-55, 28); kula('Nit%d' % i, (x, rl.choice((-1, 1))*20.4, P0+(.0)), .7, rdza)
    klocek('Nos_dol', 46, 48.6, -20.5, 20.5, 15, 23, nos, None, .7); klocek('Nos_listwa', 47, 49.6, -17, 17, 22.6, 24.4, cie, None, .3)
    # nos: haki, listwa i wizjer jak na obrazku
    for s in (-1, 1):
        klocek('Hak%d' % s, 47, 52, s*14-1.7, s*14+1.7, 20, 25, stal, None, .7); klocek('Hak_t%d' % s, -66.5, -61, s*14-1.7, s*14+1.7, 20, 25, stal, None, .7)
        # szerokie blotniki: dlugi plaski pas, z przodu oblo opadajacy przed gasienice
        G = [(-65.5, 30.5), (-64.6, 35), (-61, 37.6), (-52, 38.4), (30, 38.4), (40, 38), (47, 36.4), (52.5, 33.4), (56.8, 28.8), (59.2, 23.6), (60, 19.5)]; N = []
        for i, p in enumerate(G): t = (V(G[min(i+1, len(G)-1)])-V(G[max(i-1, 0)])).normalized(); N.append((p[0]+t.y*2.6, p[1]-t.x*2.6))
        o = bryla('Blotnik%d' % s, [[(p[0], s*21.6, p[1]), (p[0], s*41.5, p[1]), (q[0], s*41.5, q[1]), (q[0], s*21.6, q[1])] for p, q in zip(G, N)], blot, .5); o.data.shade_auto_smooth(use_auto_smooth=True, angle=math.radians(35)) if hasattr(o.data, 'shade_auto_smooth') else None
        bok('Rant%d' % s, [(-61, 34), (-61, 38.8), (40, 38.8), (40, 34.4)], s*40.4, s*42, blot, .4)
        for x, d in ((-30, 1.), (18, -1.4)): szew('Szew_bl%d%d' % (s, x), [(x, s*22.6), (x+d, s*30), (x-d*.6, s*40.6)], 38.5)
        bok('Znak%d' % s, [(1, 38), (1, 39.3), (11, 39.3), (11, 38)], s*25.5, s*38, strona, .3)
    # lewy blotnik: para reflektorow w oplywowej oslonie i narzedzia; prawy: krotki karabin
    for y in (29.6, 36.4): wzdluz('Oslona%.0f' % y, 27, y, 40.5, [(0, -12), (1.2, -11), (2.6, -5), (3.6, 1), (3.8, 14), (3.1, 14.6), (3., 12.5), (0, 12.5)], szary, 18); wzdluz('Soczewka%.0f' % y, 27, y, 40.5, [(0, 12.4), (2.9, 12.6)], cie, 18)
    klocek('Oslona_dol', 24, 39, 27, 39, 37, 40, szary, None, .7)
    bok('Topor', [(-41, 38), (-41, 39.6), (-28, 39.6), (-28, 38)], 27.5, 33.5, szary, .3); belka('Trzonek', (-28, 30.4, 39.6), (-4, 29.4, 39.6), 2.4, 1.8, nos, .3); klocek('Topor_b', -9, -3, 27, 33, 38, 40, szary, None, .3)
    wzdluz('Karabin', 28, -32, 41, [(0, -3), (3.4, -2.6), (3.8, 0), (3.8, 10), (3.2, 11), (2.2, 11.2), (2.0, 9), (0, 9)], nos, 18); klocek('Karabin_p', 27, 37, -35, -29, 37, 40, szary, None, .5)
    klocek('Tyl', -65, -60, -18, 18, 16, 33, szary, None, .8)
XB = -22.      # srodek podstawy broni
def podstawa():      # wysoki, waski cokol broni (domysl). Oryginalne bronie maja wierzch kadluba 20 px nad punktem zaczepienia, a ramiona schodza do samego punktu, wiec poklad musi byc nizej, a cokol wezszy niz rozstaw ramion
    toczony('Podstawa', [(17.4, P0-1), (17.4, P0+3), (16, P0+5), (15.4, P0+21), (14.2, P0+25.6), (12.2, P0+28.6), (0, P0+28.6)], cokol, 24, mtx=M.Translation((XB, 0, 0))); toczony('Lozysko', [(11.2, P0+28), (11.2, P0+30), (10, P0+30.8), (0, P0+30.8)], szary, 26, mtx=M.Translation((XB, 0, 0)))
    for z0 in (4, 12.5, 21): toczony('Obrecz%d' % z0, [(15.6, P0+z0), (16.8, P0+z0), (16.8, P0+z0+1.8), (15.2, P0+z0+1.8)], szary, 26, mtx=M.Translation((XB, 0, 0)))
def rury():      # dwie dlugie rury z obrazka: przod otwarty, dwie obejmy w polowie
    for n, y, x0, x1 in (('L', -7, -52, 19), ('P', -31, -48, 22)):
        d = 7 if n == 'L' else 5.6; wzdluz('Rura%s' % n, 0, y, P0+d, [(0, x0), (3.8, x0), (4.5, x0+3), (4.5, x1-1), (4.1, x1), (3.3, x1), (3.3, x1-8), (0, x1-8)], blot, 24); wzdluz('Rura_w%s' % n, 0, y, P0+d, [(0, x1-7), (3.2, x1-7)], cie, 20)
        for k in (0, 5): wzdluz('Obejma%s%d' % (n, k), -10+k, y, P0+d, [(4.4, -1), (5.2, -1), (5.2, 1), (4.4, 1)], szary, 24)
        for x in (x0+8, x1-14): klocek('Loze%s%.0f' % (n, x), x-2.5, x+2.5, y-4, y+4, 37, P0+d-2, szary, None, .5)
    belka('Pret', (-46, -19, P0+3), (29, -19, P0+2), 2.2, 2.2, szary, .4); klocek('Rury_tyl', -60, -47, -37, -1, 37, P0+11, szary, None, 1.2)
def silnik(t):      # tyl wozu, x -66..-42
    bok('E_blok', [(-65, 32), (-62, P0+3), (-46, P0+4), (-42, P0-.5), (-41, 32)], -17, 17, szary, 1.)
    if t == 'comb':
        for i in range(5): klocek('E_krata%d' % i, -60+i*3.2, -58.4+i*3.2, -13, 13, P0+2, P0+4.6, cie, None, .2)
        for s in (-1, 1):      # niskie, wygiete rury wydechowe jak na obrazku (prawa jest domyslem)
            rura('E_wydech%d' % s, [(-50, s*14, P0+2), (-56, s*20, P0+3.4), (-63, s*25, P0+2.6), (-69, s*28, P0+3), (-72.5, s*29, P0+8)], 2.5, stal); toczony('E_wylot%d' % s, [(2.4, 0), (3.3, 1), (3.3, 4.6), (2.4, 4.8), (2.2, 2), (0, 2)], szary, 16, mtx=M.Translation((-72.6, s*29, P0+6.4)) @ M.Rotation(math.radians(-14), 4, 'Y'))
    else:
        zs = swieci('E_syberyt', C(120, 215, 40), .9) if t == 'siber' else swieci('E_iskra', C(120, 190, 255), 1.8)
        if t == 'siber':
            for y in (-9, 0, 9): kula('E_kula%d' % y, (-55, y, P0+4.6), 3.6, zs); torus('E_pier%d' % y, 4, 1., 0, stal, M.Translation((-55, y, P0+3.6)), 20, 8)
            for s in (-1, 1): rura('E_rura%d' % s, [(-46, s*14, P0+4), (-52, s*21, P0+5), (-62, s*20, P0+3), (-67, s*12, P0-4)], 2., zel)
        else:
            for s in (-1, 1):
                toczony('E_cewka%d' % s, [(4.4, 0), (4.4, 1.5)]+[q for k in range(3) for q in ((2.6, 2+k*2.6), (4., 2.8+k*2.6), (4., 3.8+k*2.6))]+[(2.2, 10.4), (0, 10.8)], rdza, 18, mtx=M.Translation((-55, s*9.5, P0+2.6))); kula('E_kula%d' % s, (-55, s*9.5, P0+15.4), 3.2, zs)
def sterowanie(t):      # rama nad kierowca z poprzeczka (dwa ciemne otwory z obrazka) albo zamknieta plyta z czujnikiem
    A = lambda x: P0+.6-(max(0, x-31))*.46; y0, y1 = KY0-7.6, KY0+7.6
    if t == 'man':
        for y in (y0, y1): belka('C_bok%.0f' % y, (28, y, A(28)+1.6), (45, y, A(45)+1), 1.9, 2.2, nos, .3)
        for x in (28.6, 37.4, 45): belka('C_pop%.0f' % x, (x, y0, A(x)+1.6), (x, y1, A(x)+1.6), 2., 2.2, nos, .3)
    else:
        bok('C_plyta', [(27.6, 34), (27.6, P0+1.2), (31, P0+1.2), (45.4, 34.6), (45.4, 30)], y0-.6, y1+.6, nos, .6); wzdluz('C_oko', 37, KY0, P0+.6, [(0, -5), (3.4, -4.6), (4, -2), (4, 4), (3.2, 5), (0, 5)], szary, 18); kula('C_soczewka', (41.4, KY0, P0+1.2), 2.6, swieci('C_blysk', C(90, 215, 235), 1.2))
XG = -3.; YG = 32.      # punkt gasienicy na kadlubie
def gasienica(faza=0.):      # wlasny uklad: dol z=0; 5 kol jezdnych, napinacz z przodu, naped z tylu
    pts = [(-37, 1.8), (36, 1.8), (46, 6), (50.6, 13), (47, 19.2), (39, 21), (-44, 21), (-52, 19.4), (-56, 13.4), (-51, 6.6)]; P2 = [V(p) for p in pts]
    for _ in range(2): P2 = [r for i in range(len(P2)) for r in (P2[i]*.75+P2[(i+1) % len(P2)]*.25, P2[i]*.25+P2[(i+1) % len(P2)]*.75)]
    dl = [(P2[(i+1) % len(P2)]-P2[i]).length for i in range(len(P2))]; L = sum(dl); N = 57; skok = L/N
    def na(s):
        s %= L
        for i, d in enumerate(dl):
            if s <= d: q = P2[i]+(P2[(i+1) % len(P2)]-P2[i])*(s/d); return q, (P2[(i+1) % len(P2)]-P2[i]).normalized()
            s -= d
        return P2[0], V((1, 0))
    for i in range(N): q, t = na((i+faza)*skok); klocek('Ogniwo%02d' % i, -skok*.5, skok*.5, -7, 7, -1.7, 1.3, link, M.Translation((q.x, 0, q.y)) @ M.Rotation(-math.atan2(t.y, t.x), 4, 'Y'), .75)
    fel = [(0, -7), (2.2, -7), (3.2, -6.2), (5.6, -6.6), (5.6, 6.6), (3.2, 6.2), (2.2, 7), (0, 7)]
    for i in range(5):
        x = -33+i*16.6; walec('Kolo%d' % i, x, -6.1, 6.1, 10.6, 7.9, gum, 26); toczony('Felga%d' % i, [(r*1.14, y) for r, y in fel], stal, 22, mtx=M.Translation((x, 0, 10.6)) @ M.Rotation(math.radians(-90), 4, 'X'))
        for k in range(5): t = math.radians(72*k+20*i+40*faza); [kula('Sruba%d%d%d' % (i, k, s), (x+4.6*math.cos(t), s*6.6, 10.6+4.6*math.sin(t)), .8, cie) for s in (-1, 1)]
    for n, x, z in (('Naped', -49, 13.2), ('Napinacz', 44, 13)): walec(n, x, -6, 6, z, 5.2, zel, 18); walec(n+'_p', x, -6.8, 6.8, z, 2.4, stal, 14)
    klocek('Srodek', -48, 43, -4.4, 4.4, 5, 19, cie)
FAZA = int(os.environ.get('FAZA', 0)); KIER = float(os.environ.get('KIER_G', -1)); SIL = os.environ.get('SIL', 'comb'); STER = os.environ.get('STER', 'man')
if DUZY or TYP == 'calosc':
    podwozie(); silnik(SIL); sterowanie(STER); rury() if RURY else podstawa(); bpy.context.view_layer.update()
    for s in (-1, 1):
        n0 = set(SC.objects); gasienica(); bpy.context.view_layer.update()
        for o in set(SC.objects)-n0: o.matrix_world = M.Translation((XG, s*YG, 9)) @ o.matrix_world
elif TYP == 'pod':
    podwozie(); podstawa()
    for s in (-1, 1): klocek('Rzuca%d' % s, -58, 46, s*YG-7, s*YG+7, 9, 30, cie)
    klocek('Rzuca_silnik', -65, -42, -17, 17, 32, 45, cie)
elif TYP == 'gas':
    gasienica(FAZA/3*KIER)
elif TYP in ('comb', 'siber', 'tesla'):
    silnik(TYP); n0 = set(SC.objects); podwozie(); podstawa()
    for o in set(SC.objects)-n0: o.visible_camera = False
else: sterowanie(TYP)
cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', dict(gas=4.4).get(TYP, 4.3))), .035, .018); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5; 
if not RURY:      # kadlub zmniejszony wzgledem ziemi (z = 9), zeby bronie z gry pasowaly wielkoscia
    bpy.context.view_layer.update(); z0 = 0 if TYP == 'gas' and not DUZY else 9; mk = M.Translation((0, 0, z0)) @ M.Scale(SK, 4) @ M.Translation((0, 0, -z0))
    for o in SC.objects:
        if o.type in ('MESH', 'CURVE'): o.matrix_world = mk @ o.matrix_world
root = wieszak(); root.rotation_mode = 'XYZ'
if len(a) > 2: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[2]))
if TYP == 'calosc' and not DUZY: sys.exit()
if DUZY:
    if os.environ.get('REF'):      # ujecie jak na obrazku Mietka (kamera dopasowana do naroznikow kadluba)
        az, el, ro = .575, .503, .086; D, f = 290., 1729.; d = V((math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el))); r = SC.render; r.resolution_x, r.resolution_y = 988, 616; cd = cam.data; cd.type = 'PERSP'; cd.sensor_width = 36; cd.lens = f/988*36; cd.shift_x = 20/988; cd.shift_y = 93/988
        cam.location = d*D+V((0, 0, 9)); cam.rotation_euler = (d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ M.Rotation(ro, 4, 'Z')).to_euler(); SC.eevee.taa_render_samples = 48; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .35; bpy.data.objects['Slonce'].rotation_euler = V((-.5, .1, -1)).to_track_quat('-Z', 'Y').to_euler(); r.filepath = os.path.join(OUT, 'ref.png'); bpy.ops.render.render(write_still=True); sys.exit()
    root.rotation_euler.z = math.radians(float(os.environ.get('KAT', 0))); zblizenie(OUT, cam, 26, 175); sys.exit()
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def ustaw(i): k, p = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); root.rotation_euler = (0, math.radians(p), math.radians(k))
KL = [('%s%03d' % (TYP, i+FAZA*72), i) for i in range(int(os.environ.get('OD', 0)), int(os.environ.get('DO', 72)), int(os.environ.get('CO', 1)))]
def shot(co):
    for n, i in KL: ustaw(i); SC.render.filepath = os.path.join(OUT, '%s_%s.png' % (n, co)); bpy.ops.render.render(write_still=True)
rzut = [o for o in SC.objects if o.name.startswith('Rzuca')] if TYP == 'pod' else []; br = [o for o in SC.objects if o.type in ('MESH', 'CURVE')]
for o in rzut: o.hide_render = True
shot('kolor')
if TYP == 'pod':
    for o in rzut: o.hide_render = False
    pl = siatka('Ziemia', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], bpy.data.materials.new('biala')); pl.parent = root; bg = SC.world.node_tree.nodes['Background'].inputs[1]; stl = bg.default_value; bg.default_value = 0; wy = bpy.data.objects['Wypelnienie']; wy.hide_render = True
    for o in br: o.visible_camera = False
    shot('cien')
    for o in br: o.visible_camera = True
    bpy.data.objects.remove(pl); bg.default_value = stl; wy.hide_render = False
    for o in rzut: o.hide_render = True
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'
for m in bpy.data.materials:                   # R = (wysokosc+32)/256 (zapas na przechyl), G = kolor strony
    if not m.node_tree: continue
    t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); g, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
    u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1/256; u.inputs[2].default_value = 32/256; t.links.new(g.outputs['Position'], s.inputs[0]); h = s.outputs['Z']
    if m.name == 'pancerz_blotnik':      # opadajacy przod blotnika dostaje glebie co najmniej 35, inaczej gra rysuje na nim gasienice
        tc, s2, mx = t.nodes.new('ShaderNodeTexCoord'), t.nodes.new('ShaderNodeSeparateXYZ'), t.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; mx.inputs[1].default_value = 0; od = t.nodes.new('ShaderNodeMath'); od.operation = 'SUBTRACT'; od.inputs[0].default_value = 35; su = t.nodes.new('ShaderNodeMath'); t.links.new(tc.outputs['Object'], s2.inputs[0]); t.links.new(s2.outputs['Z'], od.inputs[1]); t.links.new(od.outputs[0], mx.inputs[0]); t.links.new(mx.outputs[0], su.inputs[0]); t.links.new(h, su.inputs[1]); h = su.outputs[0]
    t.links.new(h, u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface'])
shot('dane')
