"""blender.exe -b ../glowa-kaszkiet.blend --python glowa_podglad.py -- <wyjscie.png>: glowa z 4 stron"""
import bpy, sys, math; from mathutils import Vector as V
SC = bpy.context.scene; r = SC.render; r.engine = 'BLENDER_EEVEE'; r.resolution_x, r.resolution_y = 1920, 520; r.image_settings.file_format = 'PNG'; r.filepath = sys.argv[-1]; SC.view_settings.view_transform = 'Standard'; SC.eevee.taa_render_samples = 48
def sun(d, e, sh=True): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = .05; l.use_shadow = sh; o = bpy.data.objects.new('s', l); SC.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()
w = SC.world or bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.16, .17, .15, 1); b.inputs[1].default_value = 1.
sun((.5, .8, -.8), 3); sun((-.8, .5, -.3), .9, False)
E0 = bpy.data.objects['PUNKT_GLOWY']; obs = list(E0.children)
for k, a in enumerate((0, 40, 90, 150)):
    e = bpy.data.objects.new('e', None); SC.collection.objects.link(e); e.location = ((k-1.5)*.36, 0, 1.5); e.rotation_euler.z = math.radians(a)
    for o in obs: q = o.copy(); SC.collection.objects.link(q); q.parent = e; q.matrix_parent_inverse = E0.matrix_basis.inverted()
for o in obs: o.hide_render = True
c = bpy.data.cameras.new('c'); C = bpy.data.objects.new('c', c); SC.collection.objects.link(C); SC.camera = C; c.type = 'ORTHO'; c.ortho_scale = 1.44; d = V((0, -1, .12)).normalized(); C.location = V((0, 0, 1.645))+d*5; C.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
bpy.ops.render.render(write_still=True)
