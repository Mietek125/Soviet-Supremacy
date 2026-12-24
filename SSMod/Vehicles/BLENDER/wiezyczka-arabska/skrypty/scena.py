"""Wspolne: kamera i swiatlo gry, materialy z ziarnem, pomocnicze bryly. 1 jednostka = 1 piksel gry (heks = 28)."""
import bpy, math, numpy as np
from mathutils import Vector as V, Matrix as M
ELEV = math.asin(18/(28*math.sqrt(3)/2)); W, H, AX, AY, K = 192, 208, 96, 164, 4      # plotno, punkt zaczepienia, nadprobkowanie
SLONCE = (.55, .40, -1)      # kierunek zmierzony na cieniach z gry
C = lambda *c: tuple((x/255/12.92 if x/255 <= .04045 else ((x/255+.055)/1.055)**2.4) for x in c)+(1,)

def czysto():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE'; return s

def material(n, kol, ziarno=.25, skala=.35, rysy=None, metal=.0, szorst=.6, wyp=.25):
    """ziarno = sila plam; rysy = (dlugosc, wysokosc, sila) ciemne kreski w ukladzie obiektu, jak na blachach z gry"""
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = szorst
    tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = skala; no.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], no.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = 1-ziarno; mr.inputs[4].default_value = 1+ziarno*.5; L.new(no.outputs[0], mr.inputs[0]); f = mr.outputs[0]
    if rysy:
        d, h, sila = rysy; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1/d, 1/h, 1/h); L.new(tc.outputs['Object'], mp.inputs[0])
        vo = N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value = 1; vo.inputs['Detail'].default_value = 1; L.new(mp.outputs[0], vo.inputs['Vector'])
        r2 = N.new('ShaderNodeMapRange'); r2.inputs[1].default_value = .36; r2.inputs[2].default_value = .46; r2.inputs[3].default_value = 1-sila; r2.inputs[4].default_value = 1; L.new(vo.outputs[0], r2.inputs[0])
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(f, mu.inputs[0]); L.new(r2.outputs[0], mu.inputs[1]); f = mu.outputs[0]
    vm = N.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; vm.inputs[0].default_value = kol[:3]; L.new(f, vm.inputs['Scale']); L.new(vm.outputs[0], b.inputs['Base Color'])
    bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = wyp; L.new(f, bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); return m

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
def pret(n, p, q, r, mat, k=8):
    p, q = V(p), V(q); d = q-p; mt = M.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return graniasto(n, [(r*math.cos(2*math.pi*i/k), r*math.sin(2*math.pi*i/k)) for i in range(k)], 0, d.length, mat, mt)
def obrot(st): return M.Rotation(math.radians(st), 4, 'Z')

def kamera(sc):
    cd = bpy.data.cameras.new('Kamera_gry'); c = bpy.data.objects.new('Kamera_gry', cd); sc.collection.objects.link(c); sc.camera = c; cd.type = 'ORTHO'; cd.clip_end = 5000; m = max(W, H); cd.ortho_scale = m; cd.shift_x = (W/2-AX)/m; cd.shift_y = (AY-H/2)/m
    t = math.pi/2-ELEV; c.rotation_euler = (t, 0, 0); c.location = (0, -2000*math.sin(t), 2000*math.cos(t)); r = sc.render; r.resolution_x, r.resolution_y = W*K, H*K; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; return c
def swiatlo(sc, moc=3.3, wyp=.12, tlo=.035):
    for n, d, e, sh in (('Slonce', SLONCE, moc, True), ('Wypelnienie', (.3, .9, -.5), wyp, False)):
        l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.angle = math.radians(2); l.use_shadow = sh; o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()
    w = bpy.data.worlds.new('Otoczenie'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.42, .5, .62, 1); b.inputs[1].default_value = tlo; sc.view_settings.view_transform = 'Standard'
