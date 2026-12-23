"""Trał przeciwminowy (Rosja): podwozie, gasienica, trał walcowy. blender -b --factory-startup --python tral.py -- <katalog> <pod|gas|bron> [plik.blend]
Uklad pojazdu: przod +X, 1 jednostka = 1 px. Punkty zaczepienia jak w p-r-heavyt (kabina x 15..36, z 27..41; silnik od x -49 do tylu; gasienice na (-23, +-28.3, 9)).
Klatki 0-35: obrot 60-10*i; 36-71: 6 kierunkow na pochylosciach. Gasienica: 3 fazy po 72 klatki. OD/DO/CO ograniczaja klatki, DUZY=1 zblizenia calosci."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomoc import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); TYP = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto(); DUZY = bool(os.environ.get('DUZY'))
panc = material('pancerz', C(124, 126, 90), .5, .22, (9., 1.4, .4), .15, .6, .5); panc2 = material('pancerz_ciemny', C(100, 102, 72), .5, .25, (7., 1.5, .4), .15, .65, .5); kost = material('kostki', C(136, 136, 104), .4, .3, (4., 1.2, .35), .15, .6, .4)
nos = material('stal_nosa', C(166, 170, 150), .35, .3, (8., 1.4, .3), .3, .5, .4); stal = material('stal', C(132, 134, 130), .35, .4, None, .5, .35, .3); zel = material('zeliwo', C(112, 106, 94), .5, .35, (3., 1., .4), .4, .55, .5); rdza = material('rdza', C(122, 78, 46), .5, .5, None, .1, .8, .5)
cie = material('ciemny', C(26, 27, 25), .4, .5); gum = material('guma', C(40, 40, 36), .3, .5); link = material('ogniwa', C(100, 98, 74), .45, .45, None, .3, .6, .5); strona = material('ow_side', C(190, 30, 26) if DUZY else C(82, 82, 82), .15, .3, None, 0, .6, .1); szklo = material('szklo', C(60, 84, 92), .2, .5, None, .3, .15, 0)
def brud(m, kol, prog, sila, skala=.13):      # duze brazowe i rdzawe plamy, jak na oryginalnych pancerzach
    t = m.node_tree; b = t.nodes['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket; L = t.links; tc = t.nodes.new('ShaderNodeTexCoord'); no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = skala; no.inputs['Detail'].default_value = 5; L.new(tc.outputs['Object'], no.inputs['Vector'])
    r = t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = prog; r.inputs[2].default_value = prog+.14; r.inputs[3].default_value = 0; r.inputs[4].default_value = sila; L.new(no.outputs[0], r.inputs[0])
    x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; L.new(r.outputs[0], x.inputs[0]); L.new(src, x.inputs[6]); x.inputs[7].default_value = kol; L.new(x.outputs[2], b.inputs['Base Color'])
for m_ in (panc, panc2, kost): brud(m_, (1.25, .72, .38, 1), .52, .75)
brud(nos, (1.1, .8, .55, 1), .56, .6); brud(link, (1.2, .75, .45, 1), .5, .7, .2); brud(zel, (1.3, .7, .4, 1), .5, .8, .25)
rl = random.Random(5)
def bryla(n, przekroje, mat, faza=.5):      # skora miedzy przekrojami (listy punktow 3D tej samej dlugosci), konce zamkniete
    k = len(przekroje[0]); v = [p for q in przekroje for p in q]; f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(przekroje)-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((len(przekroje)-1)*k, len(przekroje)*k))]
    o = siatka(n, v, f, mat, None, faza); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def belka(n, p, q, sz, wy, mat, faza=.4):      # prostopadloscian miedzy dwoma punktami
    p, q = V(p), V(q); d = q-p; m = M.Translation(p) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4(); return klocek(n, 0, d.length, -sz/2, sz/2, -wy/2, wy/2, mat, m, faza)
def walec(n, x, y0, y1, z, r, mat, seg=20): return toczony(n, [(0, y0), (r, y0), (r, y1), (0, y1)], mat, seg, mtx=M.Translation((x, 0, z)) @ M.Rotation(math.radians(-90), 4, 'X'))
def podwozie():
    bryla('Dno', [[(x, -w, z1), (x, w, z1), (x, w*.75, z0), (x, -w*.75, z0)] for x, w, z0, z1 in ((-49, 22, 6, 28), (13, 22, 5, 27), (14, 20, 5, 15), (36, 15, 9, 14))], cie, .3)
    # kazamata z trzech zachodzacych na siebie odlewanych pasow
    pr = [(22, 29), (21.5, 38), (17, 45), (9, 49), (0, 50.4)]; pr = pr+[(-y, z) for y, z in pr[-2::-1]]
    for i, (x0, x1, s0, s1, m) in enumerate(((-49, -29, .93, 1.02, panc), (-31, -8, .97, 1.08, panc2), (-10, 13, 1.02, .9, panc))):
        S = lambda x, s: [(x, y*s, 29+(z-29)*s) for y, z in pr]; xm = (x0+x1)/2; bryla('Kazamata%d' % i, [S(x0, s0*.96), S(x0+2, s0), S(xm, (s0+s1)/2+.01), S(x1-2, s1), S(x1, s1*.95)], m, .4)
    for x, s in ((-29.5, 1.03), (-9, 1.06)):       # nity na szwach
        for y, z in ((21.5, 34), (19.4, 41.5), (13, 47), (4.5, 49.8)):
            for q in (-1, 1): kula('Nit', (x, y*s*q, 29+(z-29)*s), .8, stal)
    bryla('Czolo', [[(13, -19, 28), (13, 19, 28), (13, 14, 44), (13, -14, 44)], [(17.5, -17, 28), (17.5, 17, 28), (16, 11, 40), (16, -11, 40)]], nos, .4)
    # poklad przedni z otworem kabiny (x 17..35, y +-8.5)
    for s in (-1, 1):
        bryla('Poklad%d' % s, [[(14, s*8.5, 28), (14, s*22, 25), (14, s*22, 17), (14, s*8.5, 17)], [(35, s*8.5, 27), (35, s*19, 23.5), (35, s*19, 15), (35, s*8.5, 15)]], nos, .5)
        for i in range(3): klocek('KostkaP%d%d' % (s, i), -2.9, 2.9, -3.8, 3.8, 0, 2.6, kost, M.Translation((18.5+i*6.4, s*15, 26.4-i*.35)) @ M.Rotation(math.radians(-13*s), 4, 'X'), .5)
    bryla('Dziob', [[(35, -19, 23.5), (35, 0, 27.4), (35, 19, 23.5), (35, 16, 9), (35, -16, 9)], [(46, -12.5, 17), (46, 0, 18.5), (46, 12.5, 17), (46, 11, 12), (46, -11, 12)]], nos, .6)
    for y in (-10.4, -3.5, 3.5, 10.4): klocek('KostkaD%.0f' % y, -3.2, 3.2, -3, 3, 0, 2.4, kost, M.Translation((40.3, y, 21.8-abs(y)*.12)) @ M.Rotation(math.radians(39), 4, 'Y'), .5)
    klocek('Kabina_dno', 16, 36, -9, 9, 17, 18.5, cie); klocek('Fotel', 17, 20, -5, 5, 18, 27, gum, None, .5); klocek('Pulpit', 32.4, 35, -7, 7, 18, 25.5, panc2, None, .4)
    for s in (-1, 1):
        klocek('Ucho%d' % s, 41, 47.5, s*14-2, s*14+2, 11.5, 19, stal, None, .7); walec('Sworzen%d' % s, 45, s*14-3, s*14+3, 15.5, 1.7, cie, 12)
        # blotnik, fartuch z plyt i skrzynki
        bryla('Blotnik%d' % s, [[(x, s*20, z), (x, s*36.5, z-.6), (x, s*36.5, z-2.4), (x, s*20, z-1.8)] for x, z in ((-59, 25.5), (-54, 32.8), (28, 32.8), (36, 26))], panc2, .3)
        for i in range(5):
            x = -52+i*16.2; d = rl.uniform(-.8, .8); klocek('Fartuch%d%d' % (s, i), x, x+15.2, min(s*36, s*37.8), max(s*36, s*37.8), 25.6+d, 32.4, panc if i % 2 else kost, None, .4)
            for q in (3, 12.2): kula('Nit', (x+q, s*38, 29.4), .8, stal)
            klocek('Szczel%d%d' % (s, i), x+2, x+13, min(s*37.6, s*38.1), max(s*37.6, s*38.1), 27+d, 27.7+d, cie)
        klocek('Skrzynia%d' % s, -47, -30, min(s*24, s*34), max(s*24, s*34), 32, 38.5, panc2, None, .8); klocek('Skrzynia_pas%d' % s, -43.4, -42, min(s*23.6, s*34.5), max(s*23.6, s*34.5), 32, 39.1, cie); klocek('Skrzynia_pas_%d' % s, -35, -33.6, min(s*23.6, s*34.5), max(s*23.6, s*34.5), 32, 39.1, cie)
        for i in range(3): klocek('Zapas%d%d' % (s, i), -26+i*6, -21+i*6, min(s*24.5, s*33.5), max(s*24.5, s*33.5), 32, 34.6, link, None, .5); klocek('Zapas_zab%d%d' % (s, i), -24.3+i*6, -22.8+i*6, min(s*26, s*32), max(s*26, s*32), 34, 36, link, None, .3)
        for i in range(4): klocek('KostkaB%d%d' % (s, i), -3.6, 3.6, -3.4, 3.4, 0, 2.6, kost, M.Translation((-4.4+i*0+(-1)**i*0-i*8.2+8, s*21.5, 39.5)) @ M.Rotation(math.radians(-58*s), 4, 'X'), .6)
        toczony('Reflektor%d' % s, [(0, 0), (2.4, .3), (2.9, 3.4), (2.3, 3.9), (0, 3.6)], stal, 14, mtx=M.Translation((29, s*26, 35)) @ M.Rotation(math.radians(90), 4, 'Y')); kula('Reflektor_szyba%d' % s, (32.6, s*26, 35), 1.9, szklo); klocek('Reflektor_noga%d' % s, 29, 31, s*26-1, s*26+1, 31.5, 34, cie)
    # dach: wlazy, wizjer, wywietrznik, zwoj liny
    toczony('Wlaz', [(7.6, 49), (7.6, 51), (6.8, 52.4), (0, 53.2)], panc2, 22, mtx=M.Translation((-20, 0, 0))); torus('Wlaz_obrecz', 7.8, .7, 50.6, stal, M.Translation((-20, 0, 0)), 24, 6); klocek('Wlaz_uchwyt', -23, -17, -.8, .8, 52.6, 54, stal, None, .3)
    toczony('Wizjer', [(4.6, 48), (4.6, 53), (3.8, 54.4), (0, 55)], nos, 16, mtx=M.Translation((2, 7, -2))); klocek('Wizjer_szyba', 4.8, 7, 4.8, 9.2, 48.8, 51, szklo)
    for i in range(4): klocek('Zaluzja%d' % i, -45+i*3.4, -43+i*3.4, -9, 9, 49, 50.9, cie, None, .3)
    toczony('Antena_podst', [(1.8, 45), (1.4, 50), (.6, 51)], cie, 10, mtx=M.Translation((-6, -11, -1))); pret('Antena', (-6, -11, 49), (-12, -12, 64), .5, cie)
    rura('Lina', [(8, -20, 41), (-6, -22.6, 43), (-16, -21, 45.5), (-28, -22.6, 42), (-40, -20.5, 42), (-46, -17, 40)], .8, stal)
    klocek('Tyl', -51.5, -48, -17, 17, 10, 33, panc2, None, .6)
def gasienica(faza=0.):      # wlasny uklad: dol z=0, x -30..51
    pts = [(-19, 1.6), (39, 1.6), (47.2, 6), (49, 12.5), (45, 18.6), (38, 20), (-18, 20), (-25.4, 18), (-28.4, 12), (-26.4, 5.6)]; P2 = [V(p) for p in pts]
    for _ in range(2): P2 = [r for i in range(len(P2)) for r in (P2[i]*.75+P2[(i+1) % len(P2)]*.25, P2[i]*.25+P2[(i+1) % len(P2)]*.75)]
    dl = [(P2[(i+1) % len(P2)]-P2[i]).length for i in range(len(P2))]; L = sum(dl); N = 44; skok = L/N
    def na(s):
        s %= L
        for i, d in enumerate(dl):
            if s <= d: q = P2[i]+(P2[(i+1) % len(P2)]-P2[i])*(s/d); t = (P2[(i+1) % len(P2)]-P2[i]).normalized(); return q, t
            s -= d
        return P2[0], V((1, 0))
    for i in range(N):
        q, t = na((i+faza)*skok); m = M.Translation((q.x, 0, q.y)) @ M.Rotation(-math.atan2(t.y, t.x), 4, 'Y'); klocek('Ogniwo%02d' % i, -skok*.44, skok*.44, -5.6, 5.6, -1.1, 1.1, link, m, .3); klocek('Zab%02d' % i, -.7, .7, -5.3, 5.3, -2., -1, link, m, .2)
    for i in range(6):
        x = -17.5+i*11; walec('Kolo%d' % i, x, -4.9, 4.9, 7.6, 5.3, gum, 20); walec('Felga%d' % i, x, -5.3, 5.3, 7.6, 3.7, stal, 18); walec('Piasta%d' % i, x, -5.9, 5.9, 7.6, 1.5, cie, 10)
    for x, z in ((-22.4, 12), (43, 12.4)): walec('Naped%.0f' % x, x, -4.8, 4.8, z, 5., zel, 14); walec('Naped_p%.0f' % x, x, -5.6, 5.6, z, 2.4, stal, 12)
    for x in (-8, 11, 30): walec('Rolka%d' % x, x, -4.6, 4.6, 16, 2.1, stal, 12)
    klocek('Srodek', -24, 44, -3.8, 3.8, 5, 18, cie)
def tral():
    X, Z, R = 61, 19.6, 9.2      # os walcow; dol walcow na poziomie gasienic (z = 9)
    for s in (-1, 1):
        for i in range(4):
            y = s*(13.4+i*7); toczony('Tarcza%d%d' % (s, i), [(2, -2.3), (R-1.5, -2.3), (R, -1.5), (R, 1.5), (R-1.5, 2.3), (2, 2.3)], zel, 28, mtx=M.Translation((X, y, Z)) @ M.Rotation(math.radians(90), 4, 'X')); w = (i % 2)*15
            for k in range(12):
                b = math.radians(k*30+w+7); m = M.Translation((X, y, Z)) @ M.Rotation(-b, 4, 'Y'); klocek('Kolec%d%d_%d' % (s, i, k), R-1, R+1.7, -1.3, 1.3, -1.1, 1.1, stal, m, .35)
            for k in range(5): b = math.radians(k*72+w); walec('Otwor%d%d_%d' % (s, i, k), X+5.2*math.cos(b), y-2.45, y+2.45, Z+5.2*math.sin(b), 1.5, cie, 10)
        walec('Os%d' % s, X, min(s*9, s*38.4), max(s*9, s*38.4), Z, 1.9, stal, 14)
        for y in (9.4, 37.6): belka('Wahacz%d_%.0f' % (s, y), (50, s*y, 27), (X+1.6, s*y, Z), 1.9, 5, panc2)
        # rama dociskowa z obciaznikami w kolorze strony
        klocek('Rama%d' % s, 46.6, 51.4, min(s*8, s*39), max(s*8, s*39), 24, 29.4, panc2, None, .6)
        for i in range(3): y0 = s*(11.4+i*8.8); klocek('Obciaznik%d%d' % (s, i), 45.4, 52.6, min(y0, y0+s*7.6), max(y0, y0+s*7.6), 28.6, 33.6, strona, None, .7); pret('Srubka%d%d' % (s, i), (49, y0+s*3.8, 33), (49, y0+s*3.8, 34.7), 1.3, stal)
        belka('Dyszel%d' % s, (44.6, s*14, 15.6), (49, s*15.5, 26), 3.6, 4.6, stal); belka('Dyszel_g%d' % s, (43, s*14, 16), (50, s*24, 25), 2.6, 3.4, panc2)
        # wysiegnik i silownik podnoszenia od boku kazamaty
        klocek('Wspornik%d' % s, 2, 11, min(s*22, s*29), max(s*22, s*29), 32, 40, panc2, None, .9); walec('Wspornik_os%d' % s, 7, min(s*21, s*30.5), max(s*21, s*30.5), 40, 3, stal, 16)
        belka('Wysiegnik%d' % s, (7, s*26, 40), (31, s*26, 45), 4.2, 5, panc2); belka('Wysiegnik_%d' % s, (30, s*26, 45.4), (49, s*26, 32), 4, 4.6, panc2); walec('Przegub%d' % s, 30.6, min(s*23.2, s*28.8), max(s*23.2, s*28.8), 45, 2.9, stal, 14); klocek('Wysiegnik_znak%d' % s, 14, 21, s*26-2.3, s*26+2.3, 0, 1, strona, M.Translation((0, 0, 42.2)) @ M.Rotation(math.radians(-11.8), 4, 'Y') @ M.Translation((0, 0, 1.2)), .2)
        pret('Silownik%d' % s, (9, s*21, 36), (28, s*21, 34.6), 2.4, zel, 12); pret('Tlok%d' % s, (27, s*21, 34.7), (47, s*21, 31), 1.3, stal, 10); rura('Waz%d' % s, [(8, s*23, 41), (14, s*20, 45), (24, s*20.4, 41), (28, s*21, 36)], .8, gum)
        pret('Tyczka%d' % s, (49, s*38, 29), (49, s*39, 46), .7, stal, 6); kula('Tyczka_kula%d' % s, (49, s*39, 46.5), 1.7, strona)
    belka('Poprzeczka', (49, -9, 26.6), (49, 9, 26.6), 3.4, 3.4, stal)
    for i in range(9):      # lancuch miedzy sekcjami walcow
        y = -8+i*2; z = 14+.13*y*y; torus('Ogniwo_l%d' % i, 1.5, .6, 0, stal, M.Translation((X+.5, y, z)) @ M.Rotation(math.radians(90 if i % 2 else 25), 4, 'Y') @ M.Scale(1.25, 4, (0, 1, 0)), 10, 5)
    toczony('Ciezarek', [(0, 0), (2.2, .6), (2.6, 2.4), (1.4, 4), (0, 4.4)], zel, 12, mtx=M.Translation((X+.5, 0, 9.2)))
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
elif TYP == 'gas': gasienica(FAZA/3*KIER)
else: tral()
cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', dict(gas=5.2, bron=4.8).get(TYP, 3.9))), .12, .05); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5; root = wieszak(); root.rotation_mode = 'XYZ'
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
