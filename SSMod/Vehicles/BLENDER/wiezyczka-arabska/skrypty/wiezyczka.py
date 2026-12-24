"""Arabska wiezyczka sterowana zdalnie: podstawa (kierunki co 60 st.) i osobna obrotowa glowica (36 katow), bez czlowieka i bez broni.
blender.exe -b --factory-startup --python wiezyczka.py -- <katalog renderow> [plik.blend]   (KIER=0 KATY=0,6 ogranicza rendery, ETAP=B1..M3 wybiera etap)
1 jednostka = 1 piksel gry. Glowica w ukladzie wlasnym patrzy w +X, klatka i = obrot 60-10*i stopni (jak a-a-bunker i bronie w-a-*)."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); os.makedirs(OUT, exist_ok=True); SC = czysto(); rng = random.Random(5)
Z_BRONI = 36.      # wysokosc gniazda broni
rdza = material('rdza', C(146, 106, 60), .7, .22, (7., 1.6, .55), .1, .7, .5); rdza2 = material('rdza_ciemna', C(98, 74, 46), .7, .25, (6., 1.6, .6), .1, .7, .5)
piach = material('piaskowiec', C(205, 156, 98), .6, .45, None, 0, .9, .6); zel = material('zelazo', C(112, 104, 88), .6, .3, (4., 1.3, .7), .3, .5, .5)
bla = material('blacha_stara', C(158, 142, 104), .6, .16, (9., 1.5, .62), .25, .45, .4); bla2 = material('blacha_oliwkowa', C(118, 98, 56), .6, .18, (8., 1.5, .62), .2, .5, .4)
jas = material('stal_przetarta', C(205, 198, 178), .5, .4, None, .4, .35, .3); cie = material('ciemny', C(26, 23, 19), .5, .5); dre = material('drewno', C(126, 96, 62), .6, .3, (6., .9, .7), 0, .9, .5)
strona = material('ow_side', C(205, 30, 26), .12, .3, None, 0, .6, .1); kabel = material('kabel', C(48, 42, 34), .4, .6, None, 0, .5)
szklo = material('szklo_kamery', C(255, 176, 60), .1, .5, None, 0, .15, 0); b = szklo.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = C(255, 150, 30); b.inputs['Emission Strength'].default_value = .9
for m in (bla, bla2, rdza, rdza2, zel):            # na korpusie smugi ukladaja sie w poziome warstwy, jak na oryginalnych wiezyczkach
    mp = next(n for n in m.node_tree.nodes if n.type == 'MAPPING'); q = m.copy(); q.name = m.name+'_warstwy'; mq = next(n for n in q.node_tree.nodes if n.type == 'MAPPING'); mq.inputs['Scale'].default_value = (.045, .045, .62); vq = next(n for n in q.node_tree.nodes if n.type == 'VECT_MATH'); vq.inputs[0].default_value = [c*.72 for c in vq.inputs[0].default_value]
WAR = lambda m: bpy.data.materials.get(m.name+'_warstwy', m)
def P(r, st, z): return (r*math.cos(math.radians(st)), r*math.sin(math.radians(st)), z)
def rura(n, pts, r, mat, cykl=False, ostry=1):
    c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; c.resolution_u = 6; s = c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u = 3; s.use_endpoint_u = not cykl; s.use_cyclic_u = cykl
    for i, (p, q) in enumerate(zip(s.points, pts)): p.co = (*q, 1); p.radius = 1+(ostry-1)*i/(len(pts)-1)
    c.materials.append(mat); o = bpy.data.objects.new(n, c); SC.collection.objects.link(o); return o
def toczony(n, prof, mat, seg=24, a0=0, a1=360, gr=0):      # profil (r, z) obrocony wokol osi; niepelny kat = wycinek blachy
    pel = a1-a0 >= 360; k = seg if pel else seg+1; v = [P(r, a0+(a1-a0)*i/seg, z) for r, z in prof for i in range(k)]
    f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(prof)-1) for i in range(k if pel else k-1)]; o = siatka(n, v, f, mat)
    if gr: q = o.modifiers.new('Grubosc', 'SOLIDIFY'); q.thickness = gr; q.offset = 1
    return o
def sruba(n, p, r, mat): bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=r, location=p); o = bpy.context.object; o.name = n; o.data.materials.append(mat); return o

# ---------------- PODSTAWA ----------------
kat = 4.
for i in range(15):                            # oblozenie z kamieni i zlomu
    w = rng.uniform(17, 26); w = min(w, 364-kat)
    if w < 6: break
    m = (piach, rdza2, zel, piach, rdza)[i % 5]; r1 = rng.uniform(38.2, 41.3); h = rng.uniform(2.2, 4.6)
    n = max(2, int(w/8)); an = [kat+(w-2.2)*k/n for k in range(n+1)]; pt = [P(r1+rng.uniform(-.7, .5), q, 0)[:2] for q in an]+[P(32.5, q, 0)[:2] for q in an[::-1]]; k = len(pt)
    siatka('Oblozenie%02d' % i, [(x, y, 0) for x, y in pt]+[(x, y, h*(.55 if j <= n else 1.25)) for j, (x, y) in enumerate(pt)], [tuple(range(k))[::-1], tuple(range(k, 2*k))]+[(j, (j+1) % k, (j+1) % k+k, j+k) for j in range(k)], m, None, .5)
    kat += w
toczony('Obrecz_zewn', [(30, 1), (30, 5.6), (31, 6.8), (33.4, 6.8), (34.6, 5.4), (34.6, 1)], rdza, 48)
toczony('Obrecz_wewn', [(23.6, .5), (23.6, 4.6), (27.2, 4.6), (27.2, .5)], zel, 48)
for i, s in enumerate((12, 100, 162, 238, 318)): luk('Strona_obrecz%d' % i, 30.4, 34.9, s, s+17, 4.6, 7.4, strona, 6, .3)
for i in range(12): sruba('Sruba%02d' % i, P(28.8, i*30+8, 4.6), 1.5, jas if i % 3 else zel)
for i in range(6): klocek('Szprycha%d' % i, 11, 31, -1.7, 1.7, .8, 3.6, dre if i % 2 else zel, obrot(i*60+20), .4)
for i in range(13):                            # kolce
    s = i*27.7+rng.uniform(-5, 5); rura('Kolec%02d' % i, [P(34, s, 3), P(38, s+2, 6.5), P(40+rng.uniform(0, 2), s+rng.uniform(-4, 4), 11+rng.uniform(0, 4))], .95, (rdza2, zel, jas)[i % 3], False, .35)
toczony('Lozysko', [(0, 4.4), (13, 4.4), (14.5, 3), (14.5, 0)], cie, 32)
# maszt odbiornika z siatkowa czasza i proporcem
ma = 58; mx, my, _ = P(33.5, ma, 0); rura('Maszt', [(mx, my, 0), (mx+.6, my, 12), (mx, my+.6, 21)], 1.25, dre); rura('Antena_masztu', [(mx, my, 20), (mx+1, my, 29), (mx-.5, my+1, 39)], .5, jas)
for i, d in enumerate((-15, 14)): rura('Zastrzal%d' % i, [P(33, ma+d, 5), P(33.4, ma+d*.4, 13), (mx, my, 19)], .75, zel)
cz = M.Translation((mx, my, 20)) @ M.Rotation(math.radians(ma), 4, 'Z') @ M.Rotation(math.radians(48), 4, 'Y')
def wczasza(o): o.matrix_world = cz @ o.matrix_world; return o
wczasza(toczony('Czasza', [(.6, 0), (4, .7), (7, 2.3), (9, 4.8)], bla, 18, gr=.5)); wczasza(rura('Czasza_rant', [P(9.1, i*30, 4.9) for i in range(12)], .7, jas, True))
for i in range(3): wczasza(rura('Czasza_ramie%d' % i, [P(8.6, i*120, 4.8), P(5, i*120, 9), (0, 0, 10.5)], .45, zel))
wczasza(sruba('Czasza_odbiornik', (0, 0, 10), 1.7, strona))
# zasilanie: dwie beczki-akumulatory i kable
for i, (s, h, m) in enumerate(((196, 11, bla2), (217, 9, rdza))):
    x, y, _ = P(29.5, s, 0); mt = M.Translation((x, y, 0)); toczony('Beczka%d' % i, [(0, h), (3.6, h), (4.4, h-.6), (4.4, h*.66), (4.9, h*.62), (4.4, h*.58), (4.4, h*.34), (4.9, h*.3), (4.4, h*.26), (4.4, 0)], m, 16).matrix_world = mt
    toczony('Beczka%d_pas' % i, [(4.7, h*.58), (4.7, h*.36)], strona, 16).matrix_world = mt; sruba('Biegun%d' % i, (x, y, h+.4), 1.2, jas)
rura('Kabel_zasil', [P(29.5, 196, 11), P(24, 200, 15), P(18, 204, 6), P(13, 206, 5)], .9, kabel); rura('Kabel_zasil2', [P(29.5, 217, 9), P(25, 214, 13), P(19, 212, 5), P(13, 213, 5)], .8, kabel)
rura('Kabel_maszt', [(mx, my, 14), P(29, ma+7, 9), P(22, ma+4, 4), P(13, ma, 5)], .85, kabel)
PODST = [o for o in SC.objects]

# ---------------- GLOWICA (patrzy w +X) ----------------
toczony('G_wieniec', [(17.4, 5.2), (17.4, 7.2), (21.6, 7.2), (22.4, 5.2)], strona, 40); toczony('G_rdzen', [(17, 5), (15.6, 13), (12, 22), (8.4, 27), (0, 27.5)], cie, 24)
PRO = [(18.2, 5.6), (17.8, 10), (16.6, 14.6), (14.6, 19), (12, 23.4), (9.4, 26.6)]
for i in range(8):                             # plaszcz z luzno nalozonych blach
    m = (bla, bla2, rdza2, bla, bla2, zel, bla, rdza)[i]; g = rng.uniform(0, .9); toczony('G_blacha%d' % i, [(r+g, z+rng.uniform(-.2, .2)) for r, z in PRO], WAR(m), 6, i*45+.9, i*45+44.1, .6)
for i in range(4): s = i*90+45; rura('G_zebro%d' % i, [P(r+1.7, s, z) for r, z in [(19.2, 5)]+PRO[1:]], 1.15, (jas, zel)[i % 2])
toczony('G_opaska_dol', [(18.4, 11), (18.6, 13.4), (17.4, 13.6)], zel, 32); toczony('G_opaska_gora', [(14.2, 20.8), (13.4, 23.4), (12, 23.6)], rdza, 32)
for i in range(10): sruba('G_nit%d' % i, P(18.7, i*36+10, 12.3), .95, jas)
toczony('G_wlaz', [(9.8, 26.4), (9.6, 28.2), (7.4, 30.4), (3.4, 31.6), (0, 31.8)], WAR(bla), 20); toczony('G_wlaz_rant', [(10.4, 26), (10.6, 27.8), (9.4, 28)], jas, 24)      # zaspawany wlaz zamiast stanowiska strzelca
klocek('G_wlaz_rygiel', -7.5, 7.5, -1.3, 1.3, 30.4, 32.4, rdza2, obrot(38), .4)
for s in (-1, 1):                              # jarzmo broni
    graniasto('G_jarzmo%d' % s, [(-6.5, 0), (4.5, 0), (2.5, 14.6), (-4.5, 14.6)], -1.1, 1.1, (bla, rdza)[s > 0], M.Translation((-1, s*7.6, 22)) @ M.Rotation(math.pi/2, 4, 'X'), .4)
    sruba('G_czop%d' % s, (-2, s*9, 33), 2.1, jas)
klocek('G_gniazdo', -6, 4, -8.8, 8.8, Z_BRONI-2, Z_BRONI, zel, None, .5); toczony('G_gniazdo_tarcza', [(4.8, Z_BRONI-.2), (4.8, Z_BRONI+.8), (0, Z_BRONI+.8)], jas, 16).matrix_world = M.Translation((-1, 0, 0))
# kamera na wysiegniku z prawej strony
rura('G_wysiegnik', [(6, -10, 20), (8, -15, 24), (9, -17, 27)], 1.6, zel); km = M.Translation((9.5, -17, 29.5)) @ M.Rotation(math.radians(5), 4, 'Y')
klocek('G_kamera', -7, 5, -4, 4, -3.8, 3.4, jas, km, .6); klocek('G_kamera_oslona', -7.6, 5.8, -4.6, 4.6, 3.3, 4.3, zel, km, .3); klocek('G_kamera_pas', -5.2, -2.4, -4.8, 4.8, -4, 4.7, strona, km)
kr = km @ M.Rotation(math.pi/2, 4, 'Y'); toczony('G_obiektyw', [(3.9, 4.6), (4, 7.6), (3.1, 7.8), (3.1, 6)], cie, 16).matrix_world = kr; toczony('G_szklo', [(3.2, 6.6), (2, 7.9), (0, 8.4)], szklo, 14).matrix_world = kr
rura('G_kabel_kam', [(3, -17, 28), (-3, -19, 25), (-7, -16, 17), (-10, -12, 18)], .8, kabel)
# odbiornik radiowy z tylu
rm = M.Translation((-14.5, 4, 17.5)) @ M.Rotation(math.radians(-14), 4, 'Y'); klocek('G_radio', -4.4, 4, -6.5, 6.5, -4.5, 5, zel, rm, .7); klocek('G_radio_wieko', -5, 4.4, -7, 7, 5, 6.2, rdza2, rm, .3)
for i in range(3): klocek('G_radio_zeberko%d' % i, -5, -4.3, -5+i*3.7, -3+i*3.7, -3, 3.4, cie, rm)
rura('G_antena1', [(-16, 9, 23), (-18, 9.6, 35), (-22, 10, 46)], .55, jas); rura('G_antena2', [(-16, -1, 23), (-17, -1.6, 32), (-20, -2, 39)], .5, jas); sruba('G_antena_kula', (-22, 10, 46), 1.1, strona)
rura('G_cewka', [(-15+2.3*math.cos(t*1.05), 4+2.3*math.sin(t*1.05), 23.4+t*.26) for t in range(26)], .5, jas)
GLOW = [o for o in SC.objects if o not in PODST]

# ---------------- ETAPY (zmienna ETAP): B1-B3 budowa, M1 gotowa, M2 uszkodzona (zycie 250-500), M3 prawie zniszczona (ponizej 250) ----------------
ETAP = os.environ.get('ETAP', 'M1'); r3 = random.Random(11)
def usun(*pre):
    for o in [o for o in SC.objects if o.name.startswith(pre)]:
        for l in (PODST, GLOW):
            if o in l: l.remove(o)
        bpy.data.objects.remove(o)
def nowe(l, f):      # obiekty dodane przez f trafiaja do listy l
    st = set(SC.objects); f(); l += [o for o in SC.objects if o not in st]
def pochyl(l, pre, osie, pkt, prz=(0, 0, 0)):
    m = M.Translation(V(pkt)+V(prz)) @ M.Rotation(math.radians(osie[2]), 4, 'Z') @ M.Rotation(math.radians(osie[1]), 4, 'Y') @ M.Rotation(math.radians(osie[0]), 4, 'X') @ M.Translation(-V(pkt)); bpy.context.view_layer.update()
    for o in l:
        if o.name.startswith(pre): o.matrix_world = m @ o.matrix_world
def osmal(prog, dno):      # ciemne, okopcone plamy na wszystkich materialach poza kolorem strony i szklem
    for m in list(bpy.data.materials):
        if m.node_tree and m not in (szklo,):
            t = m.node_tree; b = t.nodes.get('Principled BSDF'); li = b.inputs['Base Color'].links
            if not li: continue
            src = li[0].from_socket; tc = t.nodes.new('ShaderNodeTexCoord'); no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .085; no.inputs['Detail'].default_value = 3; mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = prog-.06; mr.inputs[2].default_value = prog+.06; mr.inputs[3].default_value = dno; vm = t.nodes.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'
            t.links.new(tc.outputs['Object'], no.inputs['Vector']); t.links.new(no.outputs[0], mr.inputs[0]); t.links.new(src, vm.inputs[0]); t.links.new(mr.outputs[0], vm.inputs['Scale']); t.links.new(vm.outputs[0], b.inputs['Base Color'])
def gruz(n, ile, r0, r1, mats):
    for i in range(ile):
        x, y, _ = P(r3.uniform(r0, r1), r3.uniform(0, 360), 0); q = r3.uniform(1.6, 3.6); klocek('%s%02d' % (n, i), -q, q, -q*.6, q*.6, 0, q*.7, r3.choice(mats), M.Translation((x, y, r3.uniform(0, 1.2))) @ M.Rotation(r3.uniform(0, 6.3), 4, 'Z') @ M.Rotation(r3.uniform(-.5, .5), 4, 'X'), .3)
if ETAP == 'B1':
    usun('G_', 'Czasza', 'Maszt', 'Zastrzal', 'Antena', 'Beczka', 'Biegun', 'Kabel', 'Kolec', 'Obrecz_wewn', 'Sruba', 'Oblozenie', 'Strona_obrecz1', 'Strona_obrecz3', 'Lozysko', 'Szprycha1', 'Szprycha3', 'Szprycha4')
    nowe(PODST, lambda: (gruz('Material', 9, 4, 22, (zel, dre, bla2)), [klocek('Deska%d' % i, -12, 12, -1.4, 1.4, .3+i*1.5, 1.6+i*1.5, dre, M.Translation((3-i*2, 6+i*3, 0)) @ obrot(20+i*24)) for i in range(4)]))
elif ETAP == 'B2':
    usun('G_kam', 'G_obi', 'G_szk', 'G_wys', 'G_kab', 'G_radio', 'G_ant', 'G_cew', 'G_blacha', 'G_opaska_gora', 'G_wlaz', 'G_jarz', 'G_czop', 'G_gniazdo', 'G_rdzen', 'G_nit', 'Czasza', 'Antena', 'Zastrzal', 'Kabel', 'Biegun', 'Oblozenie03', 'Oblozenie05', 'Oblozenie08', 'Oblozenie11', 'Kolec')
    nowe(GLOW, lambda: (toczony('G_slup', [(3.4, 26), (3.4, 5)], cie, 12), [klocek('G_podparcie%d' % i, 3, 17, -1, 1, 6, 8, dre, obrot(i*90+10)) for i in range(4)], rura('G_obrecz_szk', [P(12.6, i*30, 23) for i in range(12)], .8, zel, True)))
elif ETAP == 'B3':
    usun('G_kam', 'G_obi', 'G_szk', 'G_wys', 'G_kab', 'G_ant', 'G_cew', 'G_blacha1', 'G_blacha6', 'G_gniazdo_tar', 'Czasza', 'Antena_m')
elif ETAP == 'M2':
    osmal(.5, .16); usun('Oblozenie04', 'Oblozenie09', 'Czasza_ramie1', 'G_antena2', 'G_blacha6', 'G_nit3', 'Kolec05', 'Kolec09', 'Kabel_zasil2'); pochyl(PODST, ('Czasza', 'Maszt', 'Antena_m'), (-16, 14, 0), (mx, my, 6)); pochyl(PODST, ('Beczka1', 'Biegun1'), (0, 24, 60), P(29.5, 217, 0)); pochyl(GLOW, ('G_kam', 'G_obi', 'G_szk'), (0, 22, 0), (9, -17, 27), (0, 0, -2)); pochyl(GLOW, ('G_antena1', 'G_antena_kula'), (-28, 8, 0), (-16, 9, 23))
    szklo.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .15; nowe(PODST, lambda: gruz('Gruz', 7, 20, 40, (zel, rdza2, cie)))
elif ETAP == 'M3':
    osmal(.54, .12); usun('Oblozenie02', 'Oblozenie03', 'Oblozenie07', 'Oblozenie08', 'Oblozenie12', 'Obrecz', 'Strona_obrecz1', 'Strona_obrecz3', 'Strona_obrecz4', 'Czasza_ramie', 'Czasza_odb', 'Antena_m', 'Zastrzal', 'Beczka1', 'Biegun', 'Kabel', 'Kolec02', 'Kolec05', 'Kolec07', 'Kolec10', 'Szprycha2', 'Szprycha5', 'Sruba01', 'Sruba04', 'Sruba09',
         'G_blacha1', 'G_blacha4', 'G_blacha6', 'G_radio', 'G_ant', 'G_cew', 'G_kab', 'G_szk', 'G_obi', 'G_kam', 'G_wys', 'G_wlaz', 'G_rdzen', 'G_opaska_gora', 'G_nit', 'G_wieniec', 'G_gniazdo_tar')
    PR = [(30, 1), (30, 5.6), (31, 6.8), (33.4, 6.8), (34.6, 5.4), (34.6, 1)]
    nowe(PODST, lambda: ([toczony('Obrecz_z%d' % i, PR, rdza, 16, *q) for i, q in enumerate(((8, 92), (126, 205), (232, 330)))], [toczony('Obrecz_w%d' % i, [(23.6, .5), (23.6, 4.2), (27.2, 4.2), (27.2, .5)], zel, 14, *q) for i, q in enumerate(((40, 150), (190, 300)))], gruz('Gruz', 16, 14, 42, (zel, rdza2, cie, piach))))
    pochyl(PODST, ('Czasza', 'Maszt'), (-70, 18, 0), (mx, my, 3), (-3, -4, 0)); pochyl(PODST, ('Beczka0',), (0, 88, 40), P(29.5, 196, 0), (0, 0, 4))
    nowe(GLOW, lambda: ([toczony('G_wien%d' % i, [(17.4, 4.6), (17.4, 6.6), (21.6, 6.6), (22.4, 4.6)], strona, 14, *q) for i, q in enumerate(((10, 100), (150, 215), (250, 320)))], toczony('G_wnetrze', [(16, 4.6), (14.6, 9), (10, 15), (5, 17), (0, 17.4)], cie, 20), [rura('G_drut%d' % i, [P(9, i*70+20, 14), P(12, i*70+34, 21), P(17, i*70+50, 18+i)], .6, jas, False, .5) for i in range(4)]))
    pochyl(GLOW, ('G_jarz', 'G_czop', 'G_gniazdo'), (9, 14, 10), (0, 0, 14), (1, 0, -15)); pochyl(GLOW, ('G_blacha0', 'G_blacha5'), (12, -10, 6), (0, 0, 5)); pochyl(GLOW, ('G_opaska', 'G_zebro1'), (-7, 8, 0), (0, 0, 5))

cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', 3.3)), .15, .05); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5
kor = {}
for n, l in (('Podstawa', PODST), ('Glowica', GLOW)):
    kl = bpy.data.collections.new(n); SC.collection.children.link(kl); r = bpy.data.objects.new(n+'_os', None); kl.objects.link(r); kor[n] = r
    for o in l: SC.collection.objects.unlink(o); kl.objects.link(o); w = o.matrix_world.copy(); o.parent = r; o.matrix_world = w
g = bpy.data.objects.new('Gniazdo_broni', None); g.location = (-1, 0, Z_BRONI); g.parent = kor['Glowica']; bpy.data.collections['Glowica'].objects.link(g)
kor['Glowica'].rotation_euler.z = math.radians(-60)
if len(a) > 1: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[1]))
if os.environ.get('DUZY'):                     # zblizenia do obejrzenia modelu
    sc = SC.render; sc.resolution_x, sc.resolution_y = 1100, 950; cd = cam.data; cd.shift_x = cd.shift_y = 0; cd.ortho_scale = 104; SC.eevee.taa_render_samples = 48; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .25
    for n, az, el in (('przod', -60, 42), ('tyl', 130, 38), ('bok', 20, 25)):
        A, E = math.radians(az), math.radians(el); d = V((math.cos(A)*math.cos(E), math.sin(A)*math.cos(E), math.sin(E))); cam.location = V((0, 0, 17))+d*1500; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.filepath = os.path.join(OUT, 'duzy_%s.png' % n); bpy.ops.render.render(write_still=True)
    sys.exit()
KIER = [int(x) for x in os.environ.get('KIER', '0,1,2,3,4,5').split(',') if x]; KATY = [int(x) for x in os.environ.get('KATY', ','.join(map(str, range(36)))).split(',') if x]
def shot(n): SC.render.filepath = os.path.join(OUT, n); bpy.ops.render.render(write_still=True)
def przebieg(co):
    if ETAP[0] == 'B':                         # w budowie podstawa i glowica sa jednym obrazkiem
        for d in KIER: kor['Podstawa'].rotation_euler.z = math.radians(-60*d); kor['Glowica'].rotation_euler.z = math.radians(-60-60*d); shot('p%02d_%s.png' % (d, co))
        return
    for n, l, s in (('Podstawa', KIER, lambda d: -60*d), ('Glowica', KATY, lambda i: 60-10*i)):
        for q in kor: bpy.data.collections[q].hide_render = q != n
        for i in l: kor[n].rotation_euler.z = math.radians(s(i)); shot('%s%02d_%s.png' % (n[0].lower(), i, co))
# kolor strony renderowany na szaro (nadaje go paleta), zeby na brzegach nie zostawaly czerwone piksele
next(n for n in strona.node_tree.nodes if n.type == 'VECT_MATH' and n.name == 'Vector Math').inputs[0].default_value = C(82, 82, 82)[:3]
KON = '_'+ETAP if 'ETAP' in os.environ else ''; przebieg('kolor'+KON)
if KON:                                        # cien na ziemi do .gms: biala plansza, budynek rzuca cien, ale go nie widac
    pl = siatka('Ziemia', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], bpy.data.materials.new('biala')); tl = SC.world.node_tree.nodes['Background'].inputs[1]; stl = tl.default_value; wy = bpy.data.objects['Wypelnienie']; wy.hide_render = True; tl.default_value = 0
    for o in PODST+GLOW: o.visible_camera = False
    przebieg('cien'+KON)
    for o in PODST+GLOW: o.visible_camera = True
    bpy.data.objects.remove(pl); wy.hide_render = False; tl.default_value = stl
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'
for m in bpy.data.materials:                   # przebieg danych: R = wysokosc/256, G = kolor strony
    t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); gg, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
    u.operation = 'DIVIDE'; u.inputs[1].default_value = 256; t.links.new(gg.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Z'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface'])
przebieg('dane'+KON)
