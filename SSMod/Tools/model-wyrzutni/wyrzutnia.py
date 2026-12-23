"""Amerykanska wyrzutnia dlugich rakiet (bron): obrotnica, dwa ramiona w V, na koncu kazdego jedna dluga rakieta.
blender.exe -b --factory-startup --python wyrzutnia.py -- <katalog renderow> [plik.blend]   (KATY=0,6 ogranicza klatki, DUZY=1 zblizenia)
1 jednostka = 1 piksel gry, bron patrzy w +X, punkt (0,0,0) = mocowanie na pojezdzie/wiezyczce, klatka i = obrot 60-10*i stopni."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); os.makedirs(OUT, exist_ok=True); SC = czysto()
WZNIOS, POCH, ODL = 33., 9., 31.      # kat ramion w gore, pochylenie rakiet w gore, odleglosc rakiety od osi wzdluz ramienia
stal = material('stal', C(150, 162, 164), .35, .22, (7., 1.8, .3), .25, .42, .3); jas = material('stal_jasna', C(205, 216, 218), .3, .3, None, .25, .35, .2)
cie = material('stal_ciemna', C(74, 84, 88), .4, .3, None, .3, .45, .3); cza = material('czarny', C(38, 43, 46), .4, .5); kad = material('kadlub_rakiety', C(150, 166, 158), .25, .3, None, .2, .4, .15)
strona = material('ow_side', C(205, 30, 26), .12, .3, None, 0, .6, .1)
OB = []
def w(o, m): o.matrix_world = m @ o.matrix_world; return o
def toczony(n, prof, mat, seg=20, mtx=None):      # profil (r, z) wokol osi Z
    v = [(r*math.cos(2*math.pi*i/seg), r*math.sin(2*math.pi*i/seg), z) for r, z in prof for i in range(seg)]
    f = [(j*seg+i, j*seg+(i+1) % seg, (j+1)*seg+(i+1) % seg, (j+1)*seg+i) for j in range(len(prof)-1) for i in range(seg)]; return siatka(n, v, f, mat, mtx)
WX = M.Rotation(math.pi/2, 4, 'Y')                # os Z bryly -> +X
# ---------------- obrotnica i korpus ----------------
toczony('Obrotnica', [(0, -2), (12.5, -2), (13, -1), (13, 1), (12, 2), (0, 2)], stal, 28); toczony('Pierscien', [(13.05, -.9), (13.5, -.4), (13.5, .8), (12.6, 1.6), (11.8, 2.1)], jas, 28)
for i in range(4): luk('Pierscien_strony%d' % i, 11.6, 13.9, i*90+28, i*90+62, -.5, 2.3, strona, 6, .2)
toczony('Beben', [(9.6, 2), (9, 5), (7.6, 6.4), (0, 6.4)], cie, 24)
for i in range(8): w(klocek('Zebro%d' % i, 7.6, 11, -.8, .8, 1.8, 4.4, jas if i % 2 else stal, None, .25), obrot(i*45+22.5))
graniasto('Korpus', [(-9, -5.5), (6, -5.5), (9, -3.5), (9, 3.5), (6, 5.5), (-9, 5.5)], 4, 13, stal, None, .8)
klocek('Korpus_wieko', -6.5, 5, -4, 4, 13, 14.4, jas, None, .4); klocek('Pas_strony', -3.6, 1.6, -4.15, 4.15, 13.2, 14.7, strona, None, .2)
klocek('Zasobnik', -14.5, -8.6, -6.5, 6.5, 4.5, 11.5, cie, None, .7); klocek('Zasobnik_wieko', -14.9, -8.8, -6.9, 6.9, 11.3, 12.5, stal, None, .3)
for i in range(4): klocek('Kratka%d' % i, -15, -14.4, -5+i*2.7, -3.4+i*2.7, 5.4, 10.4, cza)
klocek('Celownik', 7, 12, -2.6, 2.6, 7, 12.2, cie, None, .5); toczony('Obiektyw', [(1.9, 0), (1.9, 1.2), (1.4, 1.2), (1.4, .5), (0, .5)], cza, 12, M.Translation((12, 0, 9.8)) @ WX)
# ---------------- ramiona ----------------
def rakieta(p, mt):      # dlugosc 46, srodek w (0,0,0), wzor: efects/missiles/american_rocket_big
    mt = mt @ M.Diagonal((1, .85, .85, 1)); R = 2.7; T = lambda x: mt @ M.Translation((x, 0, 0)) @ WX
    toczony(p+'kadlub', [(0, -21), (1.7, -21), (2.1, -19.6), (R, -18.6), (R, 14.2)], kad, 14, T(0)); toczony(p+'nos', [(R, 14.2), (2.65, 16.4), (2.1, 19.4), (1.1, 22), (0, 23)], strona, 14, T(0))
    for x, m in ((-10, jas), (3, cie), (13.4, jas)): toczony(p+'obrecz%d' % x, [(R, -.7), (R+.35, -.6), (R+.35, .6), (R, .7)], m, 14, T(x))
    toczony(p+'dysza', [(1.5, -21), (1.8, -22.3), (1.1, -22.2), (0, -21.2)], cza, 12, T(0))
    for k in range(4):
        q = mt @ M.Rotation(math.radians(45+90*k), 4, 'X')
        w(graniasto(p+'statecznik%d' % k, [(-21.6, 2.2), (-12, 2.2), (-15.5, 6.4), (-21.6, 7)], -.45, .45, jas), q)
        w(graniasto(p+'lotka%d' % k, [(9.4, 2.4), (13.4, 2.4), (10.8, 5.2), (9.4, 5.2)], -.4, .4, jas), q)
for s, L in ((1, 'L_'), (-1, 'P_')):              # uklad ramienia: +Y wzdluz ramienia na zewnatrz, +Z w gore
    lus = M.Diagonal((1, s, 1, 1)); mr = M.Translation((0, 0, 8.6)) @ M.Rotation(math.radians(s*WZNIOS), 4, 'X'); RY = M.Rotation(-math.pi/2, 4, 'X')
    def kl(n, x0, x1, y0, y1, z0, z1, mat, faza=0): return klocek(L+n, x0, x1, *sorted((s*y0, s*y1)), z0, z1, mat, mr, faza)
    osY = mr @ M.Rotation(-s*math.pi/2, 4, 'X')
    toczony(L+'przegub', [(0, 3), (5, 3), (5, 6.5), (4.2, 7.5), (3.5, 7.5), (3.5, 14), (0, 14)], cie, 18, osY); toczony(L+'przegub_obrecz', [(3.5, 9.5), (4.4, 9.7), (4.4, 11), (3.5, 11.2)], jas, 18, osY)
    pud = [(-8.5, -3.6), (-6.5, -5.4), (6.5, -5.4), (8.5, -3.6), (8.5, 3), (5.8, 5.4), (-5.8, 5.4), (-8.5, 3)]      # przekroj zasobnika ramienia (x, z)
    Y0, Y1 = sorted((s*12., s*25.)); n = len(pud); siatka(L+'zasobnik', [(x, Y0, z) for x, z in pud]+[(x, Y1, z) for x, z in pud], [tuple(range(n)), tuple(range(n, 2*n))[::-1]]+[(i+n, (i+1) % n+n, (i+1) % n, i) for i in range(n)], stal, mr, .5)
    kl('zas_kolnierz', -9, 9, 11.3, 12.6, -4.2, 4.2, jas, .3); kl('zas_szczelina', -5.9, 5.9, 18.2, 18.9, 5, 5.65, cza)
    kl('zas_klapa', -4.6, 1.2, 13.6, 17.4, 5.2, 6.1, jas, .25); kl('zas_pas', -5.8, 5.8, 20.4, 22.6, 5.2, 5.75, strona); kl('zas_wlaz', 2.6, 4.8, 14, 17, 5.2, 6.3, cie, .25)
    for x in (-8.75, 8.35):
        for k in range(3): kl('zas_kratka%d_%d' % (x, k), x, x+.4, 14+k*3.2, 16+k*3.2, -2.6, 2, cza)
    mt = M.Translation((0, 0, 0)) @ mr @ M.Translation((0, s*ODL, 0)) @ M.Rotation(-math.radians(POCH), 4, 'Y')
    w(klocek(L+'szyna', -13, 11, *sorted((s*-4.6, s*-2.6)), -1.4, 1.4, cie, None, .3), mt); w(klocek(L+'wspornik', -6, 6, *sorted((s*-7.2, s*-4.2)), -2.6, 2.6, stal, None, .4), mt)
    for x in (-11.5, 7.5): w(klocek(L+'uchwyt%d' % x, x, x+2.4, *sorted((s*-4, s*.6)), -3.3, 3.3, cie, None, .3), mt)
    rakieta(L+'rakieta_', mt)
    e = bpy.data.objects.new(L+'wylot', None); SC.collection.objects.link(e); e.matrix_world = mt @ M.Translation((23, 0, 0))
    pret(L+'przewod', mr @ V((-6, s*4, 2)), mr @ V((-6.4, s*12.4, 1.6)), .8, cza)
# ---------------- kamera, rendery ----------------
cam = kamera(SC); swiatlo(SC, 3.2, .2, .13); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5
r = bpy.data.objects.new('Wyrzutnia_os', None); SC.collection.objects.link(r); bpy.context.view_layer.update()
for o in list(SC.objects):
    if o.type in ('MESH', 'EMPTY') and o is not r: m = o.matrix_world.copy(); o.parent = r; o.matrix_world = m
bpy.context.view_layer.update(); WYL = [tuple(bpy.data.objects[n].matrix_world.translation) for n in ('L_wylot', 'P_wylot')]
open(os.path.join(OUT, 'wyloty.txt'), 'w').write(repr(WYL))
if len(a) > 1: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[1]))
if os.environ.get('DUZY'):
    sc = SC.render; sc.resolution_x, sc.resolution_y = 1100, 850; cd = cam.data; cd.shift_x = cd.shift_y = 0; cd.ortho_scale = 92; SC.eevee.taa_render_samples = 48; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .3
    for n, az, el in (('przod', -35, 35), ('tyl', 205, 38), ('ref', -90, 44)):
        if n == 'ref': r.rotation_euler.z = math.radians(float(os.environ.get('REF', 135))); el = float(os.environ.get('REFEL', 44))
        A, E = math.radians(az), math.radians(el); d = V((math.cos(A)*math.cos(E), math.sin(A)*math.cos(E), math.sin(E))); cam.location = V((0, 0, 11))+d*1500; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.filepath = os.path.join(OUT, 'duzy_%s.png' % n); bpy.ops.render.render(write_still=True)
    sys.exit()
KATY = [int(x) for x in os.environ.get('KATY', ','.join(map(str, range(36)))).split(',') if x]
def przebieg(co):
    for i in KATY: r.rotation_euler.z = math.radians(60-10*i); SC.render.filepath = os.path.join(OUT, 'w%02d_%s.png' % (i, co)); bpy.ops.render.render(write_still=True)
next(n for n in strona.node_tree.nodes if n.type == 'VECT_MATH' and n.name == 'Vector Math').inputs[0].default_value = C(82, 82, 82)[:3]
przebieg('kolor')
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'
for m in bpy.data.materials:                      # przebieg danych: R = wysokosc/256 (przesunieta o 16), G = kolor strony
    t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); gg, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
    u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1/256; u.inputs[2].default_value = 16/256; t.links.new(gg.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Z'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface'])
przebieg('dane')
