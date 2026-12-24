"""Bryly, zniszczenia i przebiegi renderu wspolne dla wiezy i silnika Tesli (na wzor model-wiezyczki)."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
def P(r, st, z): return (r*math.cos(math.radians(st)), r*math.sin(math.radians(st)), z)
def rura(n, pts, r, mat, cykl=False, ostry=1):
    c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; c.resolution_u = 6; s = c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u = 3; s.use_endpoint_u = not cykl; s.use_cyclic_u = cykl
    for i, (p, q) in enumerate(zip(s.points, pts)): p.co = (*q, 1); p.radius = 1+(ostry-1)*i/(len(pts)-1)
    c.materials.append(mat); o = bpy.data.objects.new(n, c); bpy.context.scene.collection.objects.link(o); return o
def toczony(n, prof, mat, seg=24, a0=0, a1=360, gr=0, mtx=None, gladki=True):      # profil (r, z) od dolu do gory, obrocony wokol osi
    pel = a1-a0 >= 360; k = seg if pel else seg+1; v = [P(r, a0+(a1-a0)*i/seg, z) for r, z in prof for i in range(k)]
    o = siatka(n, v, [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(prof)-1) for i in range(k if pel else k-1)], mat, mtx)
    if gladki: o.data.shade_auto_smooth(use_auto_smooth=True, angle=math.radians(40)) if hasattr(o.data, 'shade_auto_smooth') else None
    if gr: q = o.modifiers.new('Grubosc', 'SOLIDIFY'); q.thickness = gr; q.offset = 1
    return o
def torus(n, R, r, z, mat, mtx=None, seg=36, k=10): return toczony(n, [(R+r*math.cos(2*math.pi*i/k), z+r*math.sin(2*math.pi*i/k)) for i in range(k+1)], mat, seg, mtx=mtx)
def kula(n, p, r, mat):
    return toczony(n, [(r*math.sin(math.pi*i/8), -r*math.cos(math.pi*i/8)) for i in range(9)], mat, 14, mtx=M.Translation(p))
def swieci(n, kol, sila): m = material(n, kol, .05, .3, None, 0, .3, 0); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = kol; b.inputs['Emission Strength'].default_value = sila; return m
def usun(*pre):
    for o in [o for o in bpy.context.scene.objects if o.name.startswith(pre)]: bpy.data.objects.remove(o)
def pochyl(pre, osie, pkt, prz=(0, 0, 0)):
    m = M.Translation(V(pkt)+V(prz)) @ M.Rotation(math.radians(osie[2]), 4, 'Z') @ M.Rotation(math.radians(osie[1]), 4, 'Y') @ M.Rotation(math.radians(osie[0]), 4, 'X') @ M.Translation(-V(pkt)); bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.name.startswith(pre): o.matrix_world = m @ o.matrix_world
def osmal(prog, dno, pomin=('ow_side',)):
    for m in list(bpy.data.materials):
        if not m.node_tree or m.name in pomin: continue
        t = m.node_tree; b = t.nodes.get('Principled BSDF'); li = b and b.inputs['Base Color'].links
        if not li: continue
        src = li[0].from_socket; tc = t.nodes.new('ShaderNodeNewGeometry'); no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .085; no.inputs['Detail'].default_value = 3; mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = prog-.06; mr.inputs[2].default_value = prog+.06; mr.inputs[3].default_value = dno; vm = t.nodes.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'
        t.links.new(tc.outputs['Position'], no.inputs['Vector']); t.links.new(no.outputs[0], mr.inputs[0]); t.links.new(src, vm.inputs[0]); t.links.new(mr.outputs[0], vm.inputs['Scale']); t.links.new(vm.outputs[0], b.inputs['Base Color'])
r3 = random.Random(11)
def gruz(n, ile, r0, r1, mats):
    for i in range(ile):
        x, y, _ = P(r3.uniform(r0, r1), r3.uniform(0, 360), 0); q = r3.uniform(1.6, 3.8); klocek('%s%02d' % (n, i), -q, q, -q*.6, q*.6, 0, q*.7, r3.choice(mats), M.Translation((x, y, r3.uniform(0, 1.2))) @ M.Rotation(r3.uniform(0, 6.3), 4, 'Z') @ M.Rotation(r3.uniform(-.5, .5), 4, 'X'), .3)
def wieszak():      # wszystko pod jednym obiektem, ktorym obraca render
    sc = bpy.context.scene; r = bpy.data.objects.new('Calosc', None); sc.collection.objects.link(r); bpy.context.view_layer.update()
    for o in list(sc.objects):
        if o.type in ('MESH', 'CURVE'): w = o.matrix_world.copy(); o.parent = r; o.matrix_world = w
    return r
def zblizenie(OUT, cam, z, skala):
    SC = bpy.context.scene; sc = SC.render; sc.resolution_x, sc.resolution_y = 1000, 1100; cd = cam.data; cd.shift_x = cd.shift_y = 0; cd.ortho_scale = skala; SC.eevee.taa_render_samples = 48; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .3
    for n, az, el in (('przod', -60, 34), ('tyl', 120, 30)):
        A, E = math.radians(az), math.radians(el); d = V((math.cos(A)*math.cos(E), math.sin(A)*math.cos(E), math.sin(E))); cam.location = V((0, 0, z))+d*1500; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.filepath = os.path.join(OUT, 'duzy_%s.png' % n); bpy.ops.render.render(write_still=True)
def przebiegi(OUT, KON, klatki, ustaw, cien=True):      # klatki: [(nazwa, dane)], ustaw(dane) obraca model
    SC = bpy.context.scene
    def shot(co):
        for n, d in klatki: ustaw(d); SC.render.filepath = os.path.join(OUT, '%s_%s_%s.png' % (n, co, KON)); bpy.ops.render.render(write_still=True)
    s = bpy.data.materials['ow_side'] if 'ow_side' in bpy.data.materials else None
    if s: next(n for n in s.node_tree.nodes if n.type == 'VECT_MATH').inputs[0].default_value = C(82, 82, 82)[:3]
    shot('kolor'); br = [o for o in SC.objects if o.type in ('MESH', 'CURVE')]
    if cien:
        pl = siatka('Ziemia', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], bpy.data.materials.new('biala')); tl = SC.world.node_tree.nodes['Background'].inputs[1]; stl = tl.default_value; wy = bpy.data.objects['Wypelnienie']; wy.hide_render = True; tl.default_value = 0
        for o in br: o.visible_camera = False
        shot('cien')
        for o in br: o.visible_camera = True
        bpy.data.objects.remove(pl); wy.hide_render = False; tl.default_value = stl
    SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'
    for m in bpy.data.materials:                   # R = wysokosc/256, G = kolor strony
        if not m.node_tree: continue
        t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); g, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
        u.operation = 'DIVIDE'; u.inputs[1].default_value = 256; t.links.new(g.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Z'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface'])
    shot('dane')
