"""72 klatki glowy do gry. blender.exe -b ../glowa-kaszkiet-<m|f>.blend --python glowa_gry.py -- <wyjscie.npz> ; potem python -B glowa_pakuj.py
Trzy przebiegi: swiatlo (biala rozproszona), strefa (rampa), wysokosc."""
import bpy, sys, os, math, numpy as np
from mathutils import Vector as V, Matrix
OUT = sys.argv[-1]; SC = bpy.context.scene; r = SC.render; TMP = OUT+'.png'; PX = 39.3; ELEV = math.asin(18/(28*math.sqrt(3)/2)); W, H, AX, AY, K = 32, 32, 16, 22, 8
r.engine = 'BLENDER_EEVEE'; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 0; r.filepath = TMP; r.resolution_x, r.resolution_y = W*K, H*K
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; r.filter_size = .01
w = SC.world or bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = .30
a, e = math.radians(-50), math.radians(45); l = bpy.data.lights.new('s', 'SUN'); l.energy = .42*math.pi; l.angle = math.radians(3); s = bpy.data.objects.new('s', l); SC.collection.objects.link(s); s.rotation_euler = V((-math.cos(e)*math.sin(a), math.cos(e)*math.cos(a), -math.sin(e))).to_track_quat('-Z', 'Y').to_euler()
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.type = 'ORTHO'; t = math.pi/2-ELEV; cam.rotation_euler = (t, 0, 0); cam.location = (0, -20*math.sin(t), 20*math.cos(t)); cd.ortho_scale = W/PX; cd.shift_x = (W/2-AX)/W; cd.shift_y = (AY-H/2)/W
KL = {'ow_czapka': 1, 'ow_skora': 2, 'ow_brwi': 2, 'ow_broda_Y': 4, 'ow_wlosy_M': 5, 'ow_wlosy_C': 6, 'ow_broda_O': 7}      # numer rampy; oczy = skora, za male na klatke
CIEMNE = {'ow_brwi': .5, 'oczy_teczowki': .5, 'oczy_bialka': .8, 'usta': .8, 'ow_futro': .62, 'nozdrza': .4, 'oczy_malpy': .5}
def shot():
    bpy.ops.render.render(write_still=True); im = bpy.data.images.load(TMP, check_existing=False); im.alpha_mode = 'CHANNEL_PACKED'; im.colorspace_settings.name = 'Non-Color'; n = np.empty(W*K*H*K*4, np.float32); im.pixels.foreach_get(n); bpy.data.images.remove(im); return n.reshape(H*K, W*K, 4)[::-1].reshape(H, K, W, K, 4).swapaxes(1, 2).reshape(H, W, K*K, 4)
P = bpy.data.objects['PUNKT_GLOWY']; TILT = math.radians(float(os.environ.get('TILT', 25))); R = [[], [], []]
for o in bpy.data.objects:
    if o.name == 'czapka_guzik' or o.name.startswith('czapka_troczek'): o.hide_render = True      # w tej skali bylby samotnym pikselem
    if o.name.startswith('czapka_daszek'): o.data = o.data.copy(); m = o.data.materials[0].copy(); m.name = 'daszek'; o.data.materials[0] = m
for o in bpy.data.objects:      # szyje ma juz cialo: w klatkach zostaje sama glowa, jak w oryginalach
    if o.name == 'glowa_twarz':
        import bmesh; b = bmesh.new(); o.data = o.data.copy(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < 1.527], context='VERTS'); b.to_mesh(o.data); b.free()
SKALA = Matrix.Diagonal((.94, .94, .86, 1))      # rozmiar dobrany do glow z gry
KL['ow_futro_czapki'] = 3; KL['daszek'] = 1; CIEMNE['daszek'] = .62      # daszek ciemniejszy, zeby bylo go widac w tej skali
def ust(fn):
    for m in bpy.data.materials:
        if not m.node_tree: continue
        nt = m.node_tree; o = next((q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'), None)
        if o: fn(m, nt, o)
def f0(m, nt, o):
    d, t, u, x = [nt.nodes.new(q) for q in ('ShaderNodeBsdfDiffuse', 'ShaderNodeShaderToRGB', 'ShaderNodeVectorMath', 'ShaderNodeEmission')]; d.inputs[0].default_value = (1, 1, 1, 1); u.operation = 'SCALE'; u.inputs['Scale'].default_value = CIEMNE.get(m.name, 1.)
    nt.links.new(d.outputs[0], t.inputs[0]); nt.links.new(t.outputs[0], u.inputs[0]); nt.links.new(u.outputs[0], x.inputs[0]); nt.links.new(x.outputs[0], o.inputs['Surface'])
def f1(m, nt, o): x = nt.nodes.new('ShaderNodeEmission'); x.inputs[0].default_value = (KL.get(m.name, 2)/8,)*3+(1,); nt.links.new(x.outputs[0], o.inputs['Surface'])
def f2(m, nt, o):
    g, s, u, x = [nt.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeMath', 'ShaderNodeEmission')]; u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1; u.inputs[2].default_value = .3      # P.z=0 w czasie renderu, wiec z od -0.1 do 0.35
    nt.links.new(g.outputs['Position'], s.inputs[0]); nt.links.new(s.outputs['Z'], u.inputs[0]); nt.links.new(u.outputs[0], x.inputs[0]); nt.links.new(x.outputs[0], o.inputs['Surface'])
for i, f in enumerate((f0, f1, f2)):
    ust(f)
    for k in range(72): P.matrix_world = Matrix.Rotation(math.radians(150-10*(k % 36)), 4, 'Z')@Matrix.Rotation(TILT if k > 35 else 0., 4, 'X')@SKALA; bpy.context.view_layer.update(); R[i].append(shot())
os.remove(TMP); A = R[0]; np.savez_compressed(OUT, al=np.array([q[..., 3] for q in A]) > .5, sw=np.array([q[..., 0] for q in A]), kl=np.rint(np.array([q[..., 0] for q in R[1]])*8).astype(np.int8), z=np.array([q[..., 0] for q in R[2]])-.3)
