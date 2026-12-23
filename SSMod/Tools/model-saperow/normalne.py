"""blender -b model --python normalne.py -- wyj.npz : normalne w skali gry + rodzaj piksela, 6 kierunkow, wybrane klatki"""
import bpy, sys, math, numpy as np
OUT = sys.argv[-1]; SC = bpy.context.scene; AO = bpy.data.objects['Postac_Szkielet']; r = SC.render; r.engine = 'BLENDER_EEVEE'; r.film_transparent = True; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_mode = 'RGBA'; r.filepath = OUT+'.exr'; SC.eevee.taa_render_samples = 1; r.filter_size = .01; SC.view_settings.view_transform = 'Raw'
PX = 39.3; EL = math.asin(18/(28*math.sqrt(3)/2)); W, H, AX, AY, K = 208, 144, 104, 88, 4; cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.type = 'ORTHO'; r.resolution_x, r.resolution_y = W*K, H*K; t = math.pi/2-EL; cam.rotation_euler = (t, 0, 0); cam.location = (0, -20*math.sin(t), 20*math.cos(t)); cd.ortho_scale = W/PX; cd.shift_x = (W/2-AX)/W; cd.shift_y = (AY-H/2)/W
for m in bpy.data.materials:
    if not m.node_tree: continue
    nt = m.node_tree; o = next((q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'), None)
    if o: g, e = nt.nodes.new('ShaderNodeNewGeometry'), nt.nodes.new('ShaderNodeEmission'); a = nt.nodes.new('ShaderNodeVectorMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = (.5,)*3; a.inputs[2].default_value = (.5,)*3; nt.links.new(g.outputs['Normal'], a.inputs[0]); nt.links.new(a.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs['Surface'])
R = {}
for f in (0, 5, 12, 20, 27, 40, 52, 60, 77, 81, 82):
    AO.animation_data.action = bpy.data.actions['Gra_86']; AO.animation_data.action_slot = bpy.data.actions['Gra_86'].slots[0]
    for d in range(6):
        AO.rotation_euler.z = math.radians([60, 0, -60, -120, 180, 120][d]+90); SC.frame_set(f+1); bpy.ops.render.render(write_still=True); im = bpy.data.images.load(OUT+'.exr', check_existing=False); n = np.empty(W*K*H*K*4, np.float32); im.pixels.foreach_get(n); bpy.data.images.remove(im); n = n.reshape(H*K, W*K, 4)[::-1].reshape(H, K, W, K, 4).swapaxes(1, 2).reshape(H, W, K*K, 4); al = n[..., 3:]; v = ((n[..., :3]*2-1)*al).sum(2); R['%d_%d' % (d, f)] = np.dstack([v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6), al[..., 0].mean(2) > .75]).astype(np.float32)
np.savez_compressed(OUT, **R)
