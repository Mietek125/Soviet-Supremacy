"""Trał przeciwminowy (Rosja): podwozie, gasienica, trał walcowy. blender -b --factory-startup --python tral.py -- <katalog> <pod|gasL|gasP|bron> [plik.blend]
Uklad pojazdu: przod +X, 1 jednostka = 1 px. Punkty zaczepienia jak w p-r-heavyt (kabina x 15..36, z 27..41; silnik od x -49 do tylu; gasienice na (-23, +-28.3, 9)).
Klatki 0-35: obrot 60-10*i; 36-71: 6 kierunkow na pochylosciach. Gasienica: 3 fazy po 72 klatki, gasL (y > 0) i gasP (y < 0) razem z walcami tralu po swojej stronie, dzieki temu walce kreca sie w czasie jazdy; bron ma reszte tralu. OD/DO/CO ograniczaja klatki, DUZY=1 zblizenia calosci."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); TYP = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto(); DUZY = bool(os.environ.get('DUZY')); rl = random.Random(5)
panc = material('pancerz', C(90, 97, 72), .28, .12, (22., 1.6, .3), .12, .55, .2); nos = material('stal_nosa', C(150, 156, 136), .16, .14, None, .2, .5, .1); szary = material('stal_szara', C(96, 98, 90), .2, .15, (18., 1.6, .2), .25, .5, .12)
stal = material('stal', C(150, 152, 150), .2, .3, None, .55, .3, .1); rdza = material('rdza', C(170, 112, 66), .3, .5, None, .1, .7, .1); zel = material('zeliwo', C(104, 100, 90), .25, .2, None, .3, .5, .2); bloto = material('blotnik', C(96, 86, 62), .3, .15, (14., 1.4, .3), .1, .7, .2)
cie = material('ciemny', C(26, 27, 25), .3, .5); rysa = material('szczelina', C(30, 31, 24), .2, .4, None, 0, .8, 0); gum = material('guma', C(38, 38, 34), .2, .5); link = material('ogniwa', C(84, 84, 62), .22, .3, None, .2, .6, .15); strona = material('ow_side', C(190, 30, 26) if DUZY else C(82, 82, 82), .15, .3, None, 0, .6, .1)
def brud(m, kol, prog, sila, skala=.07):      # slabe brazowe zacieki, jak na oryginalnych pancerzach
    t = m.node_tree; b = t.nodes['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket; L = t.links; tc = t.nodes.new('ShaderNodeTexCoord'); no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = skala; no.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], no.inputs['Vector'])
    r = t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = prog; r.inputs[2].default_value = prog+.2; r.inputs[3].default_value = 0; r.inputs[4].default_value = sila; L.new(no.outputs[0], r.inputs[0])
    x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; L.new(r.outputs[0], x.inputs[0]); L.new(src, x.inputs[6]); x.inputs[7].default_value = kol; L.new(x.outputs[2], b.inputs['Base Color'])
brud(panc, (1.35, .8, .48, 1), .5, .7); brud(zel, (1.15, .8, .55, 1), .5, .5, .15); brud(link, (1.1, .85, .6, 1), .5, .5, .15)
def bryla(n, przekroje, mat, faza=.5):      # skora miedzy przekrojami (listy punktow 3D tej samej dlugosci), konce zamkniete
    k = len(przekroje[0]); v = [p for q in przekroje for p in q]; f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(przekroje)-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((len(przekroje)-1)*k, len(przekroje)*k))]
    o = siatka(n, v, f, mat, None, faza); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def belka(n, p, q, sz, wy, mat, faza=.5):      # prostopadloscian miedzy dwoma punktami
    p, q = V(p), V(q); d = q-p; m = M.Translation(p) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(); return klocek(n, 0, d.length, -sz/2, sz/2, -wy/2, wy/2, mat, m, faza)
def walec(n, x, y0, y1, z, r, mat, seg=20): y0, y1 = min(y0, y1), max(y0, y1); return toczony(n, [(0, y0), (r, y0), (r, y1), (0, y1)], mat, seg, mtx=M.Translation((x, 0, z)) @ M.Rotation(math.radians(-90), 4, 'X'))
def beczka():      # kadlub: obla beczka z grubych, nierowno zachodzacych plyt (stopnie promienia i ciemne szczeliny)
    X = np.arange(-51, 13.01, .8); T = np.radians(np.arange(-14, 194.1, 2.4)); fal = lambda t, a, b, c: a*np.sin(2.1*t+b)+c*np.sin(5.3*t+1.7*b)
    def plyta(x, t):
        g1 = -31+fal(t, 1.2, .4, .6); g2 = -9+fal(t, 2.6, 2., 1.2); s = 0 if x < g1 else 1 if x < g2 else 2
        d = np.degrees(t); w = 3.5*math.sin(x*.21)+2*math.sin(x*.5+1); return s*10+(int(d > 128+w) if s == 0 else int(d > 52+w)+int(d > 116+w*1.3) if s == 1 else int(d > 40+w)+int(d > 98+w*1.6))
    WY = {0: 1.5, 1: .5, 10: 0, 11: 1.5, 12: .3, 20: .6, 21: 1.9, 22: .3}; PL = [[plyta(x, t) for t in T] for x in X]; v = []
    for i, x in enumerate(X):
        k = min(1, .80+.2*math.sqrt(max(0, 1-max(0, (-44-x)/7)**2)))*(1-.05*max(0, (x-4)/9)**2)*(1-.06*math.exp(-((x+31)/2.6)**2))*(1-.05*math.exp(-((x+9)/3.)**2))*(1+.022*math.sin(x*.62)*(x < -31))
        for j, t in enumerate(T): r = WY[PL[i][j]]; c, s = math.cos(t), math.sin(t); e = .86; v.append((x, (20.6+r)*k*np.sign(c)*abs(c)**e, 28+(22.6+r)*k*np.sign(s)*abs(s)**e))
    n = len(T); f = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(X)-1) for j in range(n-1)]; o = siatka('Beczka', v, f+[tuple(range(n))[::-1], tuple(range((len(X)-1)*n, len(X)*n))], panc); o.data.materials.append(rysa)
    for q, (i, j) in enumerate((i, j) for i in range(len(X)-1) for j in range(n-1)): o.data.polygons[q].material_index = int(len({PL[i][j], PL[i+1][j], PL[i][j+1], PL[i+1][j+1]}) > 1)
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.shade_auto_smooth(use_auto_smooth=True, angle=math.radians(38)) if hasattr(o.data, 'shade_auto_smooth') else [setattr(p, 'use_smooth', p.material_index == 0) for p in o.data.polygons]
def podwozie():
    bryla('Dno', [[(x, -w, z1), (x, w, z1), (x, w*.8, z0), (x, -w*.8, z0)] for x, w, z0, z1 in ((-49, 21, 6, 28), (13, 21, 5, 27), (14, 19, 5, 15), (36, 14, 9, 14))], cie, .3); beczka()
    for i in range(26): t = math.radians(rl.uniform(12, 168)); x = rl.uniform(-46, 9); kula('Nit%d' % i, (x, 21.2*math.cos(t), 28+23.4*math.sin(t)), .75, rdza)      # rdzawe nity
    # jasny kanciasty dziob z otworem kabiny (x 17..35, y +-8.5), jak w innych rosyjskich pojazdach
    bryla('Kolnierz', [[(11, -20.6, 25), (11, 20.6, 25), (11, 17, 41), (11, 8, 47), (11, -8, 47), (11, -17, 41)], [(16.5, -20, 24), (16.5, 20, 24), (16.5, 14.5, 36), (16.5, 8, 40), (16.5, -8, 40), (16.5, -14.5, 36)]], nos, .5)
    for s in (-1, 1): bryla('Poklad%d' % s, [[(15, s*8.5, 30), (15, s*21, 24.5), (15, s*21, 13), (15, s*8.5, 13)], [(35, s*8.5, 27.4), (35, s*18.5, 22.5), (35, s*17, 11), (35, s*8.5, 11)]], nos, .5)
    bryla('Dziob', [[(35, -18.5, 22.5), (35, -8, 27.4), (35, 8, 27.4), (35, 18.5, 22.5), (35, 16, 8), (35, -16, 8)], [(46.5, -10, 16.5), (46.5, -5, 18), (46.5, 5, 18), (46.5, 10, 16.5), (45, 9, 11), (45, -9, 11)]], nos, .5)
    klocek('Kabina_dno', 16, 36, -9, 9, 16, 18, cie); klocek('Fotel', 17, 20.5, -5, 5, 18, 27, gum, None, .8)
    for s in (-1, 1):
        klocek('Hak%d' % s, 45, 48.5, s*8-1.6, s*8+1.6, 12, 17, stal, None, .7)
        toczony('Reflektor%d' % s, [(0, 0), (2.2, .2), (2.5, 2.6), (0, 3)], stal, 14, mtx=M.Translation((30.5, s*15, 27)) @ M.Rotation(math.radians(80), 4, 'Y'))
        # obly zbiornik balastowy nad gasienica i chlapacze
        toczony('Zbiornik%d' % s, [(0, -20), (3.2, -19.4), (5, -17), (5.4, -14), (5.4, 14), (5, 17), (3.2, 19.4), (0, 20)], szary, 20, mtx=M.Translation((-25, s*25, 34.6)) @ M.Rotation(math.radians(90), 4, 'Y'))
        for x in (-35, -15): toczony('Obejma%d%d' % (s, x), [(5.4, -1.3), (6, -1.3), (6, 1.3), (5.4, 1.3)], cie, 20, mtx=M.Translation((x, s*25, 34.6)) @ M.Rotation(math.radians(90), 4, 'Y'))
        for n, P4 in (('P', ((28, 29), (32, 27.4), (35, 14))), ('T', ((-52, 29), (-55.5, 27), (-57.5, 14)))): bryla('Chlapacz%s%d' % (n, s), [[(x, s*23.5, z), (x, s*33.5, z), (x-1.2, s*33.5, z-1.2), (x-1.2, s*23.5, z-1.2)] for x, z in P4], bloto, .2)
    # jeden wlaz z wizjerem
    toczony('Wlaz', [(7.4, 47), (7.4, 53), (6.4, 54.8), (3, 55.8), (0, 56)], szary, 22, mtx=M.Translation((-1, 0, -.5))); klocek('Wlaz_wizjer', 4.6, 7.4, -3, 3, 51.4, 53.6, cie, None, .3)
    klocek('Tyl', -52, -48, -16, 16, 10, 34, szary, None, .8)
def gasienica(faza=0.):      # wlasny uklad: dol z=0, x -30..51
    pts = [(-19, 1.8), (39, 1.8), (47.2, 6), (49, 12.5), (45, 18.4), (38, 19.8), (-18, 19.8), (-25.4, 17.8), (-28.4, 12), (-26.4, 5.6)]; P2 = [V(p) for p in pts]
    for _ in range(2): P2 = [r for i in range(len(P2)) for r in (P2[i]*.75+P2[(i+1) % len(P2)]*.25, P2[i]*.25+P2[(i+1) % len(P2)]*.75)]
    dl = [(P2[(i+1) % len(P2)]-P2[i]).length for i in range(len(P2))]; L = sum(dl); N = 42; skok = L/N
    def na(s):
        s %= L
        for i, d in enumerate(dl):
            if s <= d: q = P2[i]+(P2[(i+1) % len(P2)]-P2[i])*(s/d); t = (P2[(i+1) % len(P2)]-P2[i]).normalized(); return q, t
            s -= d
        return P2[0], V((1, 0))
    for i in range(N): q, t = na((i+faza)*skok); m = M.Translation((q.x, 0, q.y)) @ M.Rotation(-math.atan2(t.y, t.x), 4, 'Y'); klocek('Ogniwo%02d' % i, -skok*.5, skok*.5, -5.8, 5.8, -1.7, 1.3, link, m, .75)
    for i in range(4):
        x = -13.5+i*16; walec('Kolo%d' % i, x, -4.9, 4.9, 9.6, 6.9, gum, 24); toczony('Felga%d' % i, [(0, -5.7), (2.2, -5.7), (3.4, -5.1), (5.4, -5.4), (5.4, 5.4), (3.4, 5.1), (2.2, 5.7), (0, 5.7)], stal, 20, mtx=M.Translation((x, 0, 9.6)) @ M.Rotation(math.radians(-90), 4, 'X'))
    walec('Naped', -23, -5, 5, 12, 4.4, zel, 16); walec('Napinacz', 44, -5, 5, 12.2, 4.4, zel, 16); klocek('Srodek', -24, 44, -3.6, 3.6, 5, 18, cie)
def tral(faza=0.):      # faza 0..1: obrot walcow o jeden odstep klockow (40 stopni), do przodu
    X, Z, R = 60, 19.4, 9.6      # os walcow; dol walcow na poziomie gasienic (z = 9)
    for s in (-1, 1):
        for i in range(3):      # trzy grube tarcze z duzymi klockami na obwodzie
            y = s*(13.8+i*9); toczony('Tarcza%d%d' % (s, i), [(0, -3.6), (R-3, -3.6), (R-2.4, -2.8), (R, -2.8), (R, 2.8), (R-2.4, 2.8), (R-3, 3.6), (0, 3.6)], zel, 28, mtx=M.Translation((X, y, Z)) @ M.Rotation(math.radians(90), 4, 'X'))
            for k in range(9): m = M.Translation((X, y, Z)) @ M.Rotation(-math.radians(k*40+(i % 2)*20+8-faza*40), 4, 'Y'); klocek('Kolec%d%d_%d' % (s, i, k), R-1, R+1.5, -2.5, 2.5, -1.7, 1.7, szary, m, .5)
        walec('Os%d' % s, X, s*8.6, s*37.6, Z, 2.4, stal, 16)
        for y in (8.8, 36.8): belka('Wahacz%d_%.0f' % (s, y), (47, s*y, 27.5), (X+2, s*y, Z), 2.4, 6.4, szary, .8)
        # oslona nad walcami: szara rama ze srodkiem w kolorze strony, jak na lemieszu spychacza
        bryla('Rama%d' % s, [[(44.6, y, 23), (44.6, y, 29.6), (49, y, 32.6), (53.6, y, 32), (53.6, y, 29.6), (49, y, 26)] for y in (s*7.4, s*38.2)], szary, .6)
        bryla('Znak%d' % s, [[(45.4, y, 30.4), (49, y, 33.3), (54.2, y, 32.6), (54.2, y, 30), (49, y, 29)] for y in (s*15, s*30.6)], strona, .3)
        # gruby lamany wysiegnik i silownik, przeguby z jasnej stali
        klocek('Wspornik%d' % s, -3, 6, s*24-4, s*24+4, 27, 38, szary, None, 1.); walec('Przegub_t%d' % s, 1.5, s*20.4, s*29.6, 39.4, 3.9, stal, 18)
        belka('Wysiegnik%d' % s, (1.5, s*25, 39.6), (28, s*25, 45), 4.6, 6, szary, .8); belka('Wysiegnik_%d' % s, (26.4, s*25, 45.6), (48.5, s*25, 30.6), 4.6, 6, szary, .8); walec('Przegub%d' % s, 27.4, s*22, s*28, 45, 3.5, stal, 18)
        klocek('Wysiegnik_znak%d' % s, 7.5, 19, -2.35, 2.35, 3, 3.7, strona, M.Translation((1.5, s*25, 39.6)) @ M.Rotation(math.radians(-11.5), 4, 'Y'), .2)
        belka('Dyszel%d' % s, (45, s*8, 14.6), (49, s*10, 26), 3.6, 5, szary, .6)
    belka('Poprzeczka', (48.6, -9, 28), (48.6, 9, 28), 5, 5, szary, .8)
FAZA = int(os.environ.get('FAZA', 0)); KIER = float(os.environ.get('KIER_G', -1))
def przesun(pre, d):
    for o in SC.objects:
        if o.name.startswith(pre) and o.type in ('MESH', 'CURVE'): o.matrix_world = M.Translation(d) @ o.matrix_world
if DUZY or TYP == 'calosc':
    podwozie(); tral(); stare = set(SC.objects)
    for s in (-1, 1):
        n0 = set(SC.objects); gasienica(); bpy.context.view_layer.update()
        for o in set(SC.objects)-n0: o.matrix_world = M.Translation((-23, s*28.3, 9)) @ o.matrix_world
elif TYP == 'pod':
    podwozie(); stare = set(SC.objects)
    for s in (-1, 1): klocek('Rzuca%d' % s, -52, 28, s*28.3-6, s*28.3+6, 0, 30, cie)
    klocek('Rzuca_silnik', -66, -49, -20, 20, 4, 38, cie); klocek('Rzuca_kabina', 16, 34, -10, 10, 27, 41, cie)
elif TYP in ('gasL', 'gasP'):
    s = 1 if TYP == 'gasL' else -1; walce = ('Tarcza%d' % s, 'Kolec%d' % s); tral(FAZA/3); bpy.context.view_layer.update()
    for o in list(SC.objects):
        if o.type == 'MESH':
            o.matrix_world = M.Translation((23, -s*28.3, -9)) @ o.matrix_world      # uklad gasienicy
            if not o.name.startswith(walce): o.visible_camera = False      # reszta tralu tylko rzuca cien
    gasienica(FAZA/3*KIER)
else:
    tral()
    for o in SC.objects:
        if o.name.startswith(('Tarcza', 'Kolec')): o.visible_camera = False
cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', dict(gasL=4.4, gasP=4.4, bron=4.2).get(TYP, 3.9))), .07, .035); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5; root = wieszak(); root.rotation_mode = 'XYZ'
if len(a) > 2: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[2])); sys.exit() if DUZY is False and TYP == 'calosc' else None
if DUZY: root.rotation_euler.z = math.radians(float(os.environ.get('KAT', 0))); zblizenie(OUT, cam, 26, 150); sys.exit()
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def ustaw(i): k, p = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); root.rotation_euler = (0, math.radians(p), math.radians(k))
KL = [('%s%03d' % (TYP, i+FAZA*72), i) for i in range(int(os.environ.get('OD', 0)), int(os.environ.get('DO', 72)), int(os.environ.get('CO', 1)))]
def shot(co):
    for n, i in KL: ustaw(i); SC.render.filepath = os.path.join(OUT, '%s_%s.png' % (n, co)); bpy.ops.render.render(write_still=True)
rzut = [o for o in SC.objects if o.name.startswith('Rzuca')]; br = [o for o in SC.objects if o.type in ('MESH', 'CURVE')]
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
    u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1/256; u.inputs[2].default_value = 32/256; t.links.new(g.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Z'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface'])
shot('dane')
