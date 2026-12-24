"""blender.exe -b model.blend --python podglad.py -- wyjscie.npz : 6 widokow stojac i 12 poz"""
import bpy, sys, os, math, numpy as np
from mathutils import Vector as V
OUT = sys.argv[-1]; SC = bpy.context.scene; AO = bpy.data.objects['Postac_Szkielet']; TMP = OUT+'.png'; r = SC.render
r.engine = 'BLENDER_EEVEE'; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = TMP; SC.eevee.taa_render_samples = 24; SC.view_settings.view_transform = 'Standard'
def sun(d, e, sh=True): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = .05; l.use_shadow = sh; o = bpy.data.objects.new('s', l); SC.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()
w = SC.world or bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.42, .5, .62, 1); bg.inputs[1].default_value = .75
sun((.5, .8, -.8), 3.2); sun((-.8, .5, -.3), 1., False); sun((.2, -1, -.4), 1.4, False)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.type = 'ORTHO'
def act(n, f): a = bpy.data.actions[n]; AO.animation_data.action = a; AO.animation_data.action_slot = a.slots[0]; SC.frame_set(f)
def shot(t, a, el, s, w, h):
    r.resolution_x, r.resolution_y = w, h; a, e = math.radians(a), math.radians(el); d = V((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e))); cam.location = V(t)+d*10; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cd.ortho_scale = s
    bpy.ops.render.render(write_still=True); im = bpy.data.images.load(TMP, check_existing=False); im.alpha_mode = 'CHANNEL_PACKED'; n = np.empty(w*h*4, np.float32); im.pixels.foreach_get(n); bpy.data.images.remove(im); n = n.reshape(h, w, 4)[::-1]; return (n[..., :3]*n[..., 3:]+np.array((112, 116, 108))/255*(1-n[..., 3:]))*255
for o in bpy.data.objects:      # podglad z glowa
    if o.name.startswith('glowa_') and 'dlugie' not in o.name:
        for at in ('hide_render', 'hide_viewport'): o.driver_remove(at); setattr(o, at, False)
_b = bpy.data.materials['ow_hair'].node_tree.nodes['Principled BSDF']; _b.inputs['Base Color'].default_value = (.045, .022, .010, 1)      # tylko podglad: wlosy brazowe zamiast znacznika
act('Gra_86', 1); W = np.hstack([shot((0, 0, .90), a, 4, 1.98, 480, 960) for a in (0, 40, 90, 145, 180, -90)]); R = []
for n, f in (('G', 0), ('G', 12), ('G', 27), ('G', 40), ('G', 50), ('G', 51), ('G', 52), ('G', 61), ('G', 74), ('G', 77), ('G', 81), ('G', 82), ('G', 84), ('G', 85), ('U', 2), ('U', 4), ('U', 6), ('U', 11)):
    act('Gra_86' if n == 'G' else 'Upadek_12', f+1); low = n == 'U' or 50 < f < 75; t = (0, -.35 if n == 'U' else .3, .6) if low else (0, -.05, .85); R.append(np.vstack([shot(t, a, e, 2.3, 320, 320) for a, e in ((-90, 6), (35, 22), (145, 30))]))
np.savez_compressed(OUT, w=W.astype(np.uint8), a=np.vstack([np.hstack(R[:9]), np.hstack(R[9:])]).astype(np.uint8)); os.remove(TMP)
