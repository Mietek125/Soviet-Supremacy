"""Render do gry. blender.exe -b ../../../../Vehicles/BLENDER/saperzy/r-m-sol.blend --python sprite_gry.py -- <katalog npz> <kierunki np. 0,1> [pozy klatki...]
Dla kazdej klatki: kolor, dane (glebia + rodzaj piksela) i cien; od razu zmniejszone do skali gry, zapisane w npz."""
import bpy, sys, os, math, numpy as np
from mathutils import Vector as V, Matrix
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = bpy.context.scene; AO = bpy.data.objects['Postac_Szkielet']; TMP = os.path.join(OUT, 'tmp_%s.png' % a[1].replace(',', '_'))
PX = 39.3; ELEV = math.asin(18/(28*math.sqrt(3)/2)); SHX, SHY = .35, .45     # cien dopasowany do oryginalnych .gms (cien_dopasuj.py)
W, H, AX, AY, K = 208, 144, 104, 88, 5
r = SC.render; r.engine = 'BLENDER_EEVEE'; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 0; r.filepath = TMP
def sun(d, e, sh=True):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = math.radians(3); l.use_shadow = sh; o = bpy.data.objects.new('s', l); SC.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()
w = SC.world or bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.42, .5, .62, 1)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.type = 'ORTHO'
def act(n, f):
    A = bpy.data.actions[n]
    if AO.animation_data.action != A: AO.animation_data.action = A; AO.animation_data.action_slot = A.slots[0]
    SC.frame_set(f)
def shot():
    bpy.ops.render.render(write_still=True); im = bpy.data.images.load(TMP, check_existing=False); im.alpha_mode = 'CHANNEL_PACKED'; n = np.empty(im.size[0]*im.size[1]*4, np.float32); im.pixels.foreach_get(n); s = im.size[1], im.size[0]; bpy.data.images.remove(im); return n.reshape(*s, 4)[::-1]
if len(a) > 2 and a[2] == 'pozy':        # duze podglady wybranych klatek
    bg.inputs[1].default_value = .6; sun((.5, .8, -.8), 3); sun((-.8, .5, -.3), 1, False); sun((.2, -1, -.4), 1.2, False); r.resolution_x, r.resolution_y = 380, 330; SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 16; res = []
    for it in a[4:]:
        n, f = ('Upadek_12', int(it[1:])+1) if it[0] == 'u' else ('Gra_86', int(it)+1); act(n, f); row = []; low = n[0] == 'U' or 50 < f < 76
        for az, el in ((-90, 6), (50, 22)):
            d = V((math.sin(math.radians(az))*math.cos(math.radians(el)), -math.cos(math.radians(az))*math.cos(math.radians(el)), math.sin(math.radians(el)))); t = V((0, -.5 if n[0] == 'U' else (.35 if low else 0), .6 if n[0] == 'U' else (.45 if low else .8))); cam.location = t+d*10; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cd.ortho_scale = 2.35 if low else 2.05; row.append(shot())
        res.append(np.vstack(row))
    np.savez_compressed(os.path.join(OUT, 'pozy_%s.npz' % a[3]), a=np.stack(res)); sys.exit()
r.resolution_x, r.resolution_y = W*K, H*K; t = math.pi/2-ELEV; cam.rotation_euler = (t, 0, 0); cam.location = (0, -20*math.sin(t), 20*math.cos(t)); cd.ortho_scale = W/PX; cd.shift_x = (W/2-AX)/W; cd.shift_y = (AY-H/2)/W
# swiatlo zmierzone na oryginale (swiatlo.py): jedno, z przodu z lewej (azymut -50, wysokosc 45), jasnosc = OT + KL*max(0, n.L) liczona wprost w kolorach ekranu
OT, KL, AZ, WY = .30, .42, -50, 45; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = OT; _a, _e = math.radians(AZ), math.radians(WY); sun((-math.cos(_e)*math.sin(_a), math.cos(_e)*math.cos(_a), -math.sin(_e)), KL*math.pi)
for m in bpy.data.materials:
    if not m.node_tree: continue
    nt = m.node_tree; o = next((q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'), None); p = next((q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'), None)
    if not (o and p): continue
    df, tr, gm, mu, em = [nt.nodes.new('ShaderNode'+q) for q in ('BsdfDiffuse', 'ShaderToRGB', 'Gamma', 'VectorMath', 'Emission')]; df.inputs[0].default_value = (1, 1, 1, 1); bc, no = p.inputs['Base Color'], p.inputs['Normal']; gm.inputs[1].default_value = 1/2.2; mu.operation = 'MULTIPLY'
    if bc.links: nt.links.new(bc.links[0].from_socket, gm.inputs[0])
    else: gm.inputs[0].default_value = bc.default_value
    if no.links: nt.links.new(no.links[0].from_socket, df.inputs['Normal'])
    nt.links.new(df.outputs[0], tr.inputs[0]); nt.links.new(tr.outputs[0], mu.inputs[0]); nt.links.new(gm.outputs[0], mu.inputs[1]); nt.links.new(mu.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.35 if p.inputs['Metallic'].default_value > .3 else 1.; nt.links.new(em.outputs[0], o.inputs['Surface'])
def scr(p): return p.x*PX, -(p.y*math.sin(ELEV)+p.z*math.cos(ELEV))*PX, p.z*PX*.5585
FR = [('Gra_86', f) for f in range(1, 87)]+[('Upadek_12', f) for f in range(1, 13)]
if os.environ.get('OF_KL'): FR = [FR[int(k)] for k in os.environ['OF_KL'].split(',')]      # proba na wybranych klatkach
PROG = .30 if 'upadek_obrot' in SC else .38      # jaka czesc piksela wystarcza na kolor strony; oficerka ma wezsze pagony
obr = lambda n, f: math.radians(SC['upadek_obrot'][f-1]) if n == 'Upadek_12' and 'upadek_obrot' in SC else 0.      # obrot ciala w czasie upadku
ng = bpy.data.node_groups['Ziemia'].nodes; blk = lambda q: q.reshape(H, K, W, K, -1).swapaxes(1, 2).reshape(H, W, K*K, -1)
def lin(x): return np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)
kier = [int(x) for x in a[1].split(',')]; R = {}; ang = lambda d: math.radians([60, 0, -60, -120, 180, 120][d]+90)
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; r.filter_size = .01   # nadprobkowanie 5x5 zalatwia wygladzanie
MZ = bpy.data.objects.get('karabin_hamulec'); CZAP = [o for o in bpy.data.objects if o.name.startswith('czapka_')]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ow_sprites as OS
ORG = OS.read_gmz(os.path.dirname(os.path.abspath(__file__))+'/../../../../People/'+OS.SOL+'.gmz') if CZAP else None; TILT = math.radians(float(os.environ.get('TILT', 25)))
def czapka(n, f, d):      # czapka dokladnie tam, gdzie gra dokleja glowe: punkt z oryginalu, obrot z numeru klatki glowy
    for o in CZAP:
        M = o.modifiers['Armature']; g = n == 'Gra_86'; M.show_render = M.show_viewport = not g
        if not g: o.parent = AO; o.matrix_parent_inverse.identity(); o.matrix_basis.identity(); continue
        i = f-1; h = OS.head_frame(d, i); p = bpy.data.objects['HEAD_ANCHOR'].matrix_world.translation.copy(); s = scr(p); q = ORG[d*86+i][0]
        p.x += (q[2]-s[0])/PX; p.y -= (q[3]-s[1])/PX/math.sin(ELEV); o.parent = None
        o.matrix_world = Matrix.Translation(p)@Matrix.Rotation(math.radians(150-10*(h % 36)), 4, 'Z')@Matrix.Rotation(TILT if h > 35 else 0., 4, 'X')@Matrix.Translation((0, 0, -1.50))
    if CZAP: bpy.context.view_layer.update()
for d in kier:
    AO.rotation_euler.z = ang(d)
    for i, (n, f) in enumerate(FR):
        AO.rotation_euler.z = ang(d)+obr(n, f); act(n, f); czapka(n, f, d); c = shot(); R[d, i] = [blk(c)]; M = AO.matrix_world; h = scr(bpy.data.objects['HEAD_ANCHOR'].matrix_world.translation)
        b = AO.pose.bones['Bron']; loc = b.bone.matrix_local.inverted()@(MZ.data.vertices[-1].co if MZ else V((0, -.60, .0538))); m = scr(M@(b.matrix@loc)) if AO['bron'] > .5 else (0, 0, 0); mn = scr(M@(b.matrix@(b.bone.matrix_local.inverted()@V((0, -.60, .0538))))) if AO['bron'] > .5 else m; R[d, i] += [h, tuple(x-y for x, y in zip(m, mn))]      # wylot: przesuniecie wzgledem dlugosci broni z oryginalu
for m in bpy.data.materials:      # przebieg danych: R = wysokosc/2.5 m, G = rodzaj (strona, skora, wlosy)
    if not m.node_tree: continue
    nt = m.node_tree; o = next((q for q in nt.nodes if q.type == 'OUTPUT_MATERIAL'), None)
    if not o: continue
    g, s, x, e, u = [nt.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]; u.operation = 'MULTIPLY'; u.inputs[1].default_value = .4
    nt.links.new(g.outputs['Position'], s.inputs[0]); nt.links.new(s.outputs['Z'], u.inputs[0]); nt.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = {'ow_side': .25, 'ow_skin': .5, 'ow_hair': .75, }.get(m.name, 1. if m.name.startswith('czapka') else 0.); nt.links.new(x.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs['Surface'])
SC.view_settings.view_transform = 'Raw'
for sh in (0, 1):
    if sh:      # oryginalny cien zawsze ma glowe, choc sama postac jej nie ma
        for o in bpy.data.objects:
            if o.name.startswith('glowa_'):
                for at in ('hide_render', 'hide_viewport'): o.driver_remove(at); setattr(o, at, False)
    ng['S'].outputs[0].default_value = float(sh)
    for d in kier:
        for i, (n, f) in enumerate(FR):
            AO.rotation_euler.z = ang(d)+obr(n, f); v = V((SHX, SHY, 0)); q = AO.rotation_euler.to_matrix().transposed()@v; ng['AX'].outputs[0].default_value, ng['AY'].outputs[0].default_value = q.x, q.y; act(n, f); czapka('' if sh else n, f, d); c = blk(shot()); R[d, i].append(c[..., 3].mean(2) > .5 if sh else c)
for d in kier:
    o = {k: [] for k in ('rgb', 'kl', 'gl', 'cien', 'glowa', 'wylot')}
    for i in range(len(FR)):
        c, h, m, dt, s = R[d, i]; al = c[..., 3] > .5; op = al.mean(2) > .30; kd = np.rint(dt[..., 1]*4).astype(int); cn = np.stack([((kd == k) & al).sum(2) for k in range(5)], -1)
        cl = np.where(cn[..., 1] >= PROG*K*K, 1, cn.argmax(-1)); ms = (kd == cl[..., None]) & al; nn = np.maximum(ms.sum(2), 1)
        o['rgb'].append(((c[..., :3]*ms[..., None]).sum(2)/nn[..., None]).astype(np.float32)); o['kl'].append(np.where(op, cl, -1).astype(np.int8)); o['gl'].append(np.where(op, np.clip(np.rint((dt[..., 0]*ms).sum(2)/nn*2.5*PX*.5585), 0, 255), 0).astype(np.uint8)); o['cien'].append(s); o['glowa'].append(h); o['wylot'].append(m)
    np.savez_compressed(os.path.join(OUT, 'k%d.npz' % d), **{k: np.array(x) for k, x in o.items()})
os.remove(TMP)
