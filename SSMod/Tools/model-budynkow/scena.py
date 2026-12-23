"""Wspolne: kamera i swiatlo gry, materialy z ziarnem, pomocnicze bryly. 1 jednostka = 1 piksel gry (heks = 28)."""
import bpy, math, os, numpy as np
from mathutils import Vector as V, Matrix as M
ELEV = math.asin(18/(28*math.sqrt(3)/2)); W, H, AX, AY, K = 240, 220, 104, 156, 4      # plotno, punkt zaczepienia, nadprobkowanie
SLONCE = (.55, .40, -1)      # kierunek zmierzony na cieniach z gry
C = lambda *c: tuple((x/255/12.92 if x/255 <= .04045 else ((x/255+.055)/1.055)**2.4) for x in c)+(1,)

def czysto():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE'; return s

def material(n, kol, ziarno=.25, skala=.35, rysy=None, metal=.0, szorst=.6, wyp=.25, swiec=0):
    """ziarno = sila plam; rysy = (dlugosc, wysokosc, sila) ciemne kreski w ukladzie obiektu, jak na blachach z gry"""
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = szorst
    tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = skala; no.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], no.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = 1-ziarno; mr.inputs[4].default_value = 1+ziarno*.5; L.new(no.outputs[0], mr.inputs[0]); f = mr.outputs[0]
    if rysy:
        d, h, sila = rysy; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1/d, 1/h, 1/h); L.new(tc.outputs['Object'], mp.inputs[0])
        vo = N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value = 1; vo.inputs['Detail'].default_value = 1; L.new(mp.outputs[0], vo.inputs['Vector'])
        r2 = N.new('ShaderNodeMapRange'); r2.inputs[1].default_value = .36; r2.inputs[2].default_value = .46; r2.inputs[3].default_value = 1-sila; r2.inputs[4].default_value = 1; L.new(vo.outputs[0], r2.inputs[0])
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(f, mu.inputs[0]); L.new(r2.outputs[0], mu.inputs[1]); f = mu.outputs[0]
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 7; ao.samples = 8      # ciemne zakamarki
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.5; L.new(ao.outputs['AO'], pw.inputs[0]); m3 = N.new('ShaderNodeMath'); m3.operation = 'MULTIPLY'; L.new(f, m3.inputs[0]); L.new(pw.outputs[0], m3.inputs[1]); f0, f = f, m3.outputs[0]
    vm = N.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; vm.inputs[0].default_value = kol[:3]; L.new(f, vm.inputs['Scale']); L.new(vm.outputs[0], b.inputs['Base Color'])
    if swiec: L.new(vm.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = swiec      # doswietlenie miejsc, ktore na screenie nie gina w cieniu
    bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = wyp; L.new(f0, bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); return m

def siatka(n, v, f, mat, mtx=None, faza=0):
    me = bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in v], [], f); me.materials.append(mat); me.update(); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o)
    if mtx is not None: o.matrix_world = mtx
    if faza: q = o.modifiers.new('Faza', 'BEVEL'); q.width = faza; q.segments = 2; q.limit_method = 'ANGLE'
    return o
def graniasto(n, pts, z0, z1, mat, mtx=None, faza=0):      # pts przeciwnie do wskazowek zegara
    k = len(pts); return siatka(n, [(x, y, z0) for x, y in pts]+[(x, y, z1) for x, y in pts], [tuple(range(k))[::-1], tuple(range(k, 2*k))]+[(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)], mat, mtx, faza)
def klocek(n, x0, x1, y0, y1, z0, z1, mat, mtx=None, faza=0): return graniasto(n, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, mat, mtx, faza)
def luk(n, r0, r1, a0, a1, z0, z1, mat, seg=20, faza=0):      # wycinek pierscienia, katy w stopniach
    a = np.radians(np.linspace(a0, a1, seg+1)); return graniasto(n, [(r1*math.cos(q), r1*math.sin(q)) for q in a]+[(r0*math.cos(q), r0*math.sin(q)) for q in a[::-1]], z0, z1, mat, None, faza)
def daszek(n, x0, h0, x1, h1, z, spad, mat, mtx, plask=.45):      # dach z plaskim srodkiem i skosami po bokach: jeden bok jasny, drugi ciemny
    v = [(x, s*h*w, z-(spad if w == 1 else 0)-(1.6 if dno else 0)) for dno in (0, 1) for x, h in ((x0, h0), (x1, h1)) for s, w in ((-1, 1), (-1, plask), (1, plask), (1, 1))]
    return siatka(n, v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (8, 9, 13, 12), (9, 10, 14, 13), (10, 11, 15, 14), (0, 1, 9, 8), (1, 2, 10, 9), (2, 3, 11, 10), (4, 12, 13, 5), (5, 13, 14, 6), (6, 14, 15, 7), (0, 8, 12, 4), (3, 7, 15, 11)], mat, mtx, .5)
def pret(n, p, q, r, mat, k=8):
    p, q = V(p), V(q); d = q-p; mt = M.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return graniasto(n, [(r*math.cos(2*math.pi*i/k), r*math.sin(2*math.pi*i/k)) for i in range(k)], 0, d.length, mat, mt)
def obrot(st): return M.Rotation(math.radians(st), 4, 'Z')

def kamera(sc):
    cd = bpy.data.cameras.new('Kamera_gry'); c = bpy.data.objects.new('Kamera_gry', cd); sc.collection.objects.link(c); sc.camera = c; cd.type = 'ORTHO'; cd.clip_end = 5000; m = max(W, H); cd.ortho_scale = m; cd.shift_x = (W/2-AX)/m; cd.shift_y = (AY-H/2)/m
    t = math.pi/2-ELEV; c.rotation_euler = (t, 0, 0); c.location = (0, -2000*math.sin(t), 2000*math.cos(t)); r = sc.render; r.resolution_x, r.resolution_y = W*K, H*K; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; return c
def swiatlo(sc, moc=3.7, wyp=.10, tlo=.02):
    for n, d, e, sh in (('Slonce', SLONCE, moc, True), ('Wypelnienie', (.3, .9, -.5), wyp, False)):
        l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.angle = math.radians(2); l.use_shadow = sh; o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()
    w = bpy.data.worlds.new('Otoczenie'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.42, .5, .62, 1); b.inputs[1].default_value = tlo; sc.view_settings.view_transform = 'Standard'
def gotowe(SC, OUT, blend=None):      # kamera, swiatlo, zapis .blend i dwa przebiegi (kolor, dane) dla kierunkow z KIER
    cam = kamera(SC); swiatlo(SC); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5
    root = bpy.data.objects.new('Budynek', None); SC.collection.objects.link(root)
    for o in list(SC.objects):
        if o.type == 'MESH': o.parent = root
    if blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(blend))
    ET = os.environ.get('ETAP'); KON = '_'+ET if ET else ''
    if ET:
        import etapy; from budynki import B as OPIS
        op = OPIS[os.environ['BUD']]; bpy.context.view_layer.update()
        if ET == 'M1': etapy.ksztalt(SC, os.path.join(OUT, 'ksztalt.txt'))
        etapy.etap(SC, root, ET.rstrip('W'), op)
        if ET[-1] == 'W':          # w trakcie pracy: swieca ciecze, szklo i okna
            for n_, s_ in op['swiatlo'].items():
                b_ = bpy.data.materials[n_].node_tree.nodes['Principled BSDF']
                if isinstance(s_, tuple):
                    for l_ in list(b_.inputs['Emission Color'].links): bpy.data.materials[n_].node_tree.links.remove(l_)
                    b_.inputs['Emission Color'].default_value = C(*s_[:3]); s_ = s_[3]
                b_.inputs['Emission Strength'].default_value = s_
        for o in list(SC.objects):
            if o.type == 'MESH' and o.parent is None: o.parent = root
        next(n for n in bpy.data.materials['ow_side'].node_tree.nodes if n.type == 'VECT_MATH' and n.name == 'Vector Math').inputs[0].default_value = C(70, 70, 70)[:3]
    NAZ = (lambda d, co: 'p%02d_%s%s.png' % (d, co, KON)) if ET else (lambda d, co: '%d_%s.png' % (d, co))
    def shot(n): SC.render.filepath = os.path.join(OUT, n); bpy.ops.render.render(write_still=True)
    KIER = [int(x) for x in os.environ.get('KIER', '0,1,2,3,4,5').split(',')]
    for d in KIER: root.rotation_euler.z = math.radians(-60*d); shot(NAZ(d, 'kolor'))
    if ET:                                         # cien na ziemi do .gms: biala plansza, budynek rzuca cien, ale go nie widac
        bm = bpy.data.materials.new('bez_biala'); bm.use_nodes = True; pl = siatka('Ziemia', [(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)], [(0, 1, 2, 3)], bm); tl = SC.world.node_tree.nodes['Background'].inputs[1]; tl.default_value = 0; bpy.data.objects['Wypelnienie'].hide_render = True; bry = [o for o in SC.objects if o.type == 'MESH' and o != pl]
        for o in bry: o.visible_camera = False
        for d in KIER: root.rotation_euler.z = math.radians(-60*d); shot(NAZ(d, 'cien'))
        for o in bry: o.visible_camera = True
        bpy.data.objects.remove(pl)
    SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'
    for m in bpy.data.materials:                   # przebieg danych: R = wysokosc/256, G = kolor strony
        if not m.use_nodes: continue
        t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); g, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
        u.operation = 'DIVIDE'; u.inputs[1].default_value = 256; t.links.new(g.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Z'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['WYTNIJ'].inputs[2] if 'WYTNIJ' in t.nodes else o.inputs['Surface'])
    for d in KIER: root.rotation_euler.z = math.radians(-60*d); shot(NAZ(d, 'dane'))
