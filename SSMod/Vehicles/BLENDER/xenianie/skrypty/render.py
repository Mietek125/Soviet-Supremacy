"""render.py: kamera, zblizenia i przebiegi kolor/cien/dane; klatki kadluba 0-35 obrot, 36-71 pochylosci"""
from styl import *; import katy
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def start(SC, OUT, N, blend, duzy, klatki, blok, zakryte, rzut, sz, skala, bron=None):
    cam = kamera(SC); swiatlo(SC, float(os.environ.get('MOC', 4.4)), .06, .035); SC.eevee.taa_render_samples = 5; SC.render.filter_size = .5; bpy.context.view_layer.update()      # 5 probek wystarczy, bo klatka i tak powstaje z obrazu 4x wiekszego
    for o in rzut: o.hide_render = True
    for o in zakryte: o.visible_camera = False
    root = wieszak(); root.rotation_mode = 'XYZ'
    if blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(blend), compress=True)
    if duzy:
        r = SC.render; r.resolution_x, r.resolution_y = 760, 640; cd = cam.data; cd.shift_x = cd.shift_y = 0; cd.ortho_scale = skala; SC.eevee.taa_render_samples = 32; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .3
        for n, az, el in (('przod', -50, 34), ('tyl', 140, 34)):
            A, E = math.radians(az), math.radians(el); d = V((math.cos(A)*math.cos(E), math.sin(A)*math.cos(E), math.sin(E))); cam.location = V((0, 0, sz))+d*1500; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); r.filepath = os.path.join(OUT, 'duzy_%s_%s.png' % (N, n)); bpy.ops.render.render(write_still=True)
        return
    def scal(L, n):      # jeden obiekt zamiast setek: duzo szybszy render
        dg = bpy.context.evaluated_depsgraph_get(); nowe = []
        for o in L: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q = bpy.data.objects.new(o.name, me); SC.collection.objects.link(q); q.matrix_world = o.matrix_world.copy(); nowe.append(q)
        for o in L: bpy.data.objects.remove(o)
        with bpy.context.temp_override(active_object=nowe[0], object=nowe[0], selected_objects=nowe, selected_editable_objects=nowe): bpy.ops.object.join()
        nowe[0].name = n; w = nowe[0].matrix_world.copy(); nowe[0].parent = root; nowe[0].matrix_world = w; return nowe[0]
    c = SC.cycles; SC.render.engine = 'CYCLES'; c.device = 'CPU'; c.samples = 6; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 1; c.diffuse_bounces = 0; c.glossy_bounces = 0; c.pixel_filter_type = 'BLACKMAN_HARRIS'; c.filter_width = .8; SC.render.use_persistent_data = True      # procesor zamiast karty graficznej
    SC.render.threads_mode = 'FIXED'; SC.render.threads = int(os.environ.get('WATKI', 5))
    zn = {o.name for o in zakryte}; rn = {o.name for o in rzut}; wsz = [o for o in SC.objects if o.type in ('MESH', 'CURVE')]
    for o in wsz: o.hide_render = False
    bpy.context.view_layer.update(); GR = [[o for o in wsz if o.name not in zn and o.name not in rn], [o for o in wsz if o.name in zn], [o for o in wsz if o.name in rn]]; GR = [scal(g, 'Grupa%d' % i) if g else None for i, g in enumerate(GR)]
    if GR[1]: GR[1].visible_camera = False
    rzut = [GR[2]] if GR[2] else []
    for o in rzut: o.hide_render = True
    pk = [o.matrix_world @ V(c) for o in GR if o for c in o.bound_box]; r = max(math.hypot(p.x, p.y) for p in pk)+3; zg = max(p.z for p in pk)+3; zd = r*.25; zc = 60 if rzut else 0      # wycinek obrazu wokol modelu, zapas na pochylenie i cien
    ky, kz = katy.KY, katy.KZ; q = SC.render; q.use_border = True; q.use_crop_to_border = False; q.border_min_x = max(0, (AX-r-zd-zc)/W); q.border_max_x = min(1, (AX+r+zd+zc)/W); q.border_min_y = max(0, 1-(AY+r*ky+zd*kz+4+zc)/H); q.border_max_y = min(1, 1-(AY-r*ky-(zg+zd)*kz-4)/H)
    KL = [i for i in range(len(klatki)) if i % int(os.environ.get('CO', 1)) == 0]; KL = [i for i in KL if int(os.environ.get('OD', 0)) <= i < int(os.environ.get('DO', 999))]
    root.rotation_mode = 'QUATERNION'; WEZ = []
    def ustaw(i):
        if bron:
            h, s, p = katy.opis(i, bron); R = M.Rotation(math.radians(h), 4, 'Z') @ M.Rotation(-math.radians(p), 4, 'Y'); root.matrix_world = R @ M.Rotation(math.radians(s), 4, 'Z'); return R.to_3x3() @ V((0, 0, 1))
        k, p = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); root.matrix_world = M.Rotation(math.radians(k), 4, 'Z') @ M.Rotation(math.radians(p), 4, 'Y'); return V((0, 0, 1))
    def shot(co, f=None):
        for i in KL:
            n = ustaw(i)
            if f: f(n)
            root.keyframe_insert('location', frame=i); root.keyframe_insert('rotation_quaternion', frame=i)
            for s, u in WEZ if f else (): s.inputs[1].keyframe_insert('default_value', frame=i); u.inputs[1].keyframe_insert('default_value', frame=i)
        P = os.path.join(OUT, '%s_%s_%d_' % (N, co, blok)); SC.frame_start, SC.frame_end, SC.frame_step = KL[0], KL[-1], KL[1]-KL[0] if len(KL) > 1 else 1; SC.render.filepath = P+'###'; SC.render.use_file_extension = True; bpy.ops.render.render(animation=True)
    shot('kolor')
    if rzut:
        br = [o for o in SC.objects if o.type in ('MESH', 'CURVE')]
        for o in rzut: o.hide_render = False
        pl = siatka('Ziemia', [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], bpy.data.materials.new('biala')); pl.parent = root; bg = SC.world.node_tree.nodes['Background'].inputs[1]; stl = bg.default_value; bg.default_value = 0; wy = bpy.data.objects['Wypelnienie']; wy.hide_render = True
        for o in br: o.visible_camera = False
        SC.cycles.samples = 2; shot('cien')
        for o in br: o.visible_camera = True
        bpy.data.objects.remove(pl); bg.default_value = stl; wy.hide_render = False
        for o in rzut: o.hide_render = True
    SC.view_settings.view_transform = 'Raw'; SC.cycles.samples = 1; SC.cycles.pixel_filter_type = 'BOX'; SC.cycles.filter_width = .01; SC.render.image_settings.color_depth = '16'
    for q in bpy.data.materials:      # R = (wysokosc+32)/256, G = kolor strony; przy broni wysokosc nad pochylona plaszczyzna kadluba
        if not q.node_tree: continue
        t = q.node_tree; o = next(k for k in t.nodes if k.type == 'OUTPUT_MATERIAL'); g, s, x, e, u = [t.nodes.new(k) for k in ('ShaderNodeNewGeometry', 'ShaderNodeVectorMath', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
        s.operation = 'DOT_PRODUCT'; s.inputs[1].default_value = (0, 0, 1); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = 1/256; u.inputs[2].default_value = 32/256; t.links.new(g.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Value'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(q.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface']); WEZ.append((s, u))
    def plaszcz(n):
        k = katy.KY/(n.y*-katy.KZ+n.z*katy.KY)
        for s, u in WEZ: s.inputs[1].default_value = tuple(n); u.inputs[1].default_value = k/256
    shot('dane', plaszcz if bron else None)
