"""blender.exe -b ../../../../../Vehicles/BLENDER/oficer/wersja-gladka/oficer.blend --python renderuj.py -- podglad|zblizenia|chod|gra [kierunki]"""
import bpy, sys, os, math
from mathutils import Vector as V
HERE = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get('OF_TMP', os.path.join(HERE, 'rendery')); sys.path.insert(0, HERE)
mode = sys.argv[sys.argv.index('--')+1]; SC = bpy.context.scene; AO = bpy.data.objects['Oficer_Szkielet']
PX = 39.3; ELEV = math.degrees(math.asin(18/(28*math.sqrt(3)/2)))
SC.render.engine = 'BLENDER_EEVEE'; SC.eevee.taa_render_samples = 32; SC.view_settings.view_transform = 'Standard'; SC.render.film_transparent = True
SC.render.image_settings.file_format = 'PNG'; SC.render.image_settings.color_mode = 'RGBA'
def sun(d, e, sh=True, ang=3):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = math.radians(ang); l.use_shadow = sh; o = bpy.data.objects.new('s', l); SC.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
w = SC.world or bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.42, .5, .62, 1)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.type = 'ORTHO'
def aim(tgt, az, el, scale):
    a, e = math.radians(az), math.radians(el); d = V((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e))); cam.location = V(tgt)+d*10; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cd.ortho_scale = scale
def act(n, f): AO.animation_data.action = bpy.data.actions[n]; AO.animation_data.action_slot = bpy.data.actions[n].slots[0]; SC.frame_set(f)
def shot(name): SC.render.filepath = os.path.join(TMP, name); bpy.ops.render.render(write_still=True)
if mode in ('podglad', 'zblizenia', 'chod'):
    bg.inputs[1].default_value = .75; sun((.5, .8, -.8), 3.2); sun((-.8, .5, -.3), 1.0, False); sun((.2, -1, -.4), 1.2, False)
    act('Gra_86', 1)
    if mode == 'chod':
        SC.render.resolution_x, SC.render.resolution_y = 520, 640
        for f in (1, 5, 9, 13):
            act('Chod_16', f)
            for n, az in (('a', -90), ('b', 40), ('c', 150)): aim((0, 0, .79), az, 8, 1.72); shot('w_%s_%02d.png' % (n, f))
    elif mode == 'podglad':
        SC.render.resolution_x, SC.render.resolution_y = 560, 1040
        for n, az in (('przod', 0), ('34przod', 40), ('bok_lewy', 90), ('34tyl', 145), ('tyl', 180), ('bok_prawy', -90)): aim((0, 0, .79), az, 4, 1.68); shot('v_'+n+'.png')
    else:
        SC.render.resolution_x = SC.render.resolution_y = 800
        for n, t, az, el, s in (('gora', (0, 0, 1.33), 15, 12, .62), ('barki', (0, 0, 1.42), -35, 48, .6), ('pas', (0, 0, .98), -30, 8, .62), ('nogi', (0, 0, .35), 25, 8, .85)): aim(t, az, el, s); shot('z_'+n+'.png')
else:
    # kamera i slonce jak w OW-knowledge/tools/blender/ow_scene.py; obraca sie postac, swiatlo stoi
    G = .42      # oslabienie swiatla: sredni kolor jak u oryginalnego zolnierza, nie jak u budynkow
    bg.inputs[1].default_value = .3*G; sun((.38, -.12, -.92), 3.6*G); sun((.25, .75, -.6), 1.6*G, False)
    K = 8; W, H, AX, AY = 64, 72, 32, 56; SC.render.resolution_x, SC.render.resolution_y = W*K, H*K; SC.eevee.taa_render_samples = 8
    tilt = math.radians(90-ELEV); cam.rotation_euler = (tilt, 0, 0); cam.location = (0, -20*math.sin(tilt), 20*math.cos(tilt)); cd.ortho_scale = H/PX; cd.shift_y = (AY-H/2)/H
    import json; from bpy_extras.object_utils import world_to_camera_view as wc; piv = {}
    part = sys.argv[-1].split(',') if sys.argv[-1] != 'gra' else list('012345')
    for d in map(int, part):
        AO.rotation_euler.z = math.radians([60, 0, -60, -120, 180, 120][d]+90)
        for a, f in [('Gra_86', 1)]+[('Chod_16', k) for k in range(1, 17)]:
            act(a, f); shot('g_%d_%s_%02d.png' % (d, a[0], f)); q = wc(SC, cam, bpy.data.objects['HEAD_ANCHOR'].matrix_world.translation); piv['%d_%s_%02d' % (d, a[0], f)] = [round(q.x*W-AX), round((1-q.y)*H-AY)]
    json.dump(piv, open(os.path.join(TMP, 'pivot_%d.json' % int(part[0])), 'w'))
