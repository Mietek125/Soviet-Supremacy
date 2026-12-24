"""Bierze lewa rakiete (L_rakieta_*) z ../../../../Vehicles/BLENDER/wyrzutnia/wyrzutnia.blend, zdejmuje z niej ustawienie na ramieniu i renderuje 72 kierunki
kamera wyrzutni, ale nizszym i mocniejszym sloncem (cieniowanie jak na starych rakietach gry). Zmienne: ELEW, MOC, TLO, KLATKI. blender -b ../../../../Vehicles/BLENDER/wyrzutnia/wyrzutnia.blend --python renderuj.py -- <katalog renderow>"""
import bpy, math, os, sys
from mathutils import Matrix as M, Vector
T = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[sys.argv.index('--')+1]); os.makedirs(OUT, exist_ok=True); SC = bpy.context.scene; bpy.context.view_layer.update()
odwr = (bpy.data.objects['L_wylot'].matrix_world @ M.Translation((-23, 0, 0))).inverted(); R = [o for o in SC.objects if o.name.startswith('L_rakieta_')]; W = {o.name: odwr @ o.matrix_world for o in R}
print('SL czesci', len(R), sorted({m.name for o in R for m in o.data.materials}))
for o in list(SC.objects):
    if o not in R and o.type not in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
r = bpy.data.objects.new('Rakieta', None); SC.collection.objects.link(r)
for o in R: o.parent = r; o.matrix_parent_inverse = M.Identity(4); o.matrix_basis = W[o.name]
bpy.context.view_layer.update(); P = [o.matrix_world @ v.co for o in R for v in o.data.vertices]; print('SL zasieg x %.1f..%.1f, y %.1f..%.1f, z %.1f..%.1f' % tuple(f(p[k] for p in P) for k in range(3) for f in (min, max)))
E = os.environ.get; el = math.radians(float(E('ELEW', 22))); k = math.hypot(.55, .40)
for o in SC.objects:
    if o.type == 'LIGHT':
        if o.name.startswith('Slonce'): o.data.energy = float(E('MOC', 4.6)); o.rotation_euler = Vector((.55/k*math.cos(el), .40/k*math.cos(el), -math.sin(el))).to_track_quat('-Z', 'Y').to_euler()
        else: o.data.energy = .05
SC.world.node_tree.nodes['Background'].inputs[1].default_value = float(E('TLO', .03))
for o in R:
    if 'statecznik' not in o.name and 'lotka' not in o.name:
        for q in o.data.polygons: q.use_smooth = True
KL = [int(q) for q in E('KLATKI', ','.join(map(str, range(72)))).split(',')]
s = bpy.data.materials['ow_side'].node_tree; v = tuple(((82/255+.055)/1.055)**2.4 for _ in range(3)); next(n for n in s.nodes if n.name == 'Vector Math').inputs[0].default_value = v
def przyciemnij(n, wyk, sila):      # ciemniejsze boki walca (zalezne od kata do kamery), jasny pas przez srodek
    t = bpy.data.materials[n].node_tree; N, L = t.nodes, t.links; b = N['Principled BSDF']; z = b.inputs['Base Color'].links[0].from_socket
    g, k, p, x, v = [N.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeVectorMath', 'ShaderNodeMath', 'ShaderNodeMath', 'ShaderNodeVectorMath')]; k.operation = 'DOT_PRODUCT'; p.operation = 'POWER'; p.inputs[1].default_value = wyk; p.use_clamp = True; x.operation = 'MULTIPLY'; x.inputs[1].default_value = sila; v.operation = 'SCALE'
    L.new(g.outputs['Normal'], k.inputs[0]); L.new(g.outputs['Incoming'], k.inputs[1]); L.new(k.outputs['Value'], p.inputs[0]); L.new(p.outputs[0], x.inputs[0]); L.new(z, v.inputs[0]); L.new(x.outputs[0], v.inputs['Scale']); L.new(v.outputs[0], b.inputs['Base Color'])
W1, W2 = float(E('WYK', 1.6)), float(E('SILA', 1.1)); przyciemnij('kadlub_rakiety', W1, W2); przyciemnij('ow_side', W1*.6, 1.); przyciemnij('stal_jasna', .5, float(E('JASNE', .75)))
if 0 in KL: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(T, '../../../../Vehicles/BLENDER/dluga-rakieta-us/dluga_rakieta_us.blend'))
def przebieg(co):
    for i in KL: r.rotation_euler.z = math.radians(90-5*i); SC.render.filepath = os.path.join(OUT, '%02d_%s.png' % (i, co)); bpy.ops.render.render(write_still=True)
przebieg('kolor'); SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01
for m in bpy.data.materials:      # przebieg danych: G = kolor strony
    if not m.node_tree: continue
    t = m.node_tree; o = next((q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'), None)
    if o: e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (0, float(m.name == 'ow_side'), 0, 1); t.links.new(e.outputs[0], o.inputs['Surface'])
przebieg('dane')
