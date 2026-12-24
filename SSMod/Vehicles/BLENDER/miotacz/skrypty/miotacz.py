"""Arabski miotacz cieklego syberytu (bron 86): dwa podluzne zbiorniki z oknami, pompa, izolowana dysza z klatka oslonowa.
blender.exe -b --factory-startup --python miotacz.py -- <katalog renderow> [plik.blend]   (KATY=0,6 ogranicza klatki, DUZY=1 zblizenia)
1 jednostka = 1 piksel gry, bron patrzy w +X, (0,0,0) = mocowanie na pojezdzie. Uklad 216 klatek opisuje katy.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *; import katy
a = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(a[0]); os.makedirs(OUT, exist_ok=True); SC = czysto()
pia = material('blacha_piaskowa', C(214, 172, 116), .5, .3, (6., 1.2, .38), .1, .5, .6); braz = material('braz', C(150, 122, 86), .45, .35, None, .2, .5, .4)
zel = material('zelazo', C(104, 106, 98), .55, .4, None, .35, .42, .4); jas = material('stal_jasna', C(206, 208, 190), .4, .4, None, .3, .35, .3)
cie = material('zelazo_ciemne', C(62, 62, 54), .5, .45, None, .3, .5, .4); cza = material('czarny', C(30, 31, 30), .4, .5); strona = material('ow_side', C(205, 30, 26), .12, .3, None, 0, .6, .1)
syb = material('syberyt', C(104, 142, 50), .85, .34, None, 0, .18, .2)
def swiec(m, kol, moc):
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; b.inputs['Emission Strength'].default_value = moc; s = next(l.from_socket for l in L if l.to_socket == b.inputs['Base Color']); L.new(s, b.inputs['Emission Color'])
swiec(syb, None, .6); otw = material('otwor_dyszy', C(58, 86, 36), .6, .4, None, 0, .5, .1); swiec(otw, None, .15)
WX = M.Rotation(math.pi/2, 4, 'Y')
def w(o, m): o.matrix_world = m @ o.matrix_world; return o
def toczony(n, prof, mat, seg=20, mtx=None):      # profil (r, z) wokol osi Z
    v = [(r*math.cos(2*math.pi*i/seg), r*math.sin(2*math.pi*i/seg), z) for r, z in prof for i in range(seg)]
    f = [(j*seg+i, j*seg+(i+1) % seg, (j+1)*seg+(i+1) % seg, (j+1)*seg+i) for j in range(len(prof)-1) for i in range(seg)]; return siatka(n, v, f, mat, mtx)
def wx(n, prof, mat, x=0, y=0, z=0, seg=20): return toczony(n, prof, mat, seg, M.Translation((x, y, z)) @ WX)      # profil (r, x) wokol osi X
def rura(n, pts, r, mat, k=8):      # gladka rura przez punkty
    P = [V(p) for p in pts]; Q = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for t in (0, .25, .5, .75): Q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    Q.append(P[-1]); v = []
    for i, q in enumerate(Q):
        d = (Q[min(i+1, len(Q)-1)]-Q[max(i-1, 0)]).normalized(); u = d.cross(V((0, 0, 1)) if abs(d.z) < .9 else V((0, 1, 0))).normalized(); e = u.cross(d); v += [q+r*(math.cos(2*math.pi*j/k)*u+math.sin(2*math.pi*j/k)*e) for j in range(k)]
    f = [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(len(Q)-1) for j in range(k)]+[tuple(range(k))[::-1], tuple(range(len(v)-k, len(v)))]; return siatka(n, v, f, mat)
# ---------------- loze ----------------
toczony('Czop', [(0, -1.5), (6.5, -1.5), (7, -.5), (7, 1.6), (5.6, 2.8), (0, 2.8)], cie, 18)
klocek('Rama', -14, 8, -5.5, 5.5, 2.6, 5, cie, None, .5)
for s in (1, -1):
    rura('Szyna%d' % s, [(-15.5, s*7.8, 5.2), (-14, s*8.4, 4), (0, s*8.4, 4), (8, s*6.8, 5), (12, s*4, 7.5)], 1.05, zel)
    for x in (-12, -4, 3): klocek('Siodlo%d_%d' % (s, x), x-1, x+1, *sorted((s*2, s*10.6)), 4, 9.5, zel, None, .35)
# ---------------- zbiorniki ----------------
ZR, ZZ, ZY = 5.7, 13.6, 6.1
for s in (1, -1):
    p = 'Zbiornik%d_' % s; k = lambda n, prof, mat, seg=18: wx(p+n, prof, mat, 0, s*ZY, ZZ, seg)
    k('tyl', [(0, -18.4), (2, -18.2), (4.1, -17), (5.3, -15.2), (ZR, -13.2), (ZR, -10.2)], pia); k('przod', [(ZR, -1.6), (ZR, 1.4), (5.3, 3.4), (4.1, 5), (2, 6.2), (0, 6.4)], pia)
    k('szklo', [(5.1, -10.4), (5.35, -8), (5.35, -4), (5.1, -1.4)], syb)
    for x, m in ((-10.3, strona), (-1.5, strona)): k('opaska%d' % int(x), [(ZR, x-1.05), (ZR+.55, x-.95), (ZR+.55, x+.95), (ZR-.6, x+1.05)], m)
    for x in (-5.9,): k('obrecz%d' % int(x), [(5.2, x-.55), (ZR+.25, x-.5), (ZR+.25, x+.5), (5.2, x+.55)], cie)
    for i in range(6): t = math.radians(i*60+30); pret(p+'listwa%d' % i, (-10, s*ZY+5.6*math.cos(t), ZZ+5.6*math.sin(t)), (-1.8, s*ZY+5.6*math.cos(t), ZZ+5.6*math.sin(t)), .42, zel, 5)
    for x, rr in ((-14.6, 5.42), (3.5, 5.32)): k('spaw%d' % int(x), [(rr-.4, x-.35), (rr+.12, x-.3), (rr+.12, x+.3), (rr-.4, x+.35)], cie)
    for i in range(10):
        t = math.radians(i*36+18)
        for x in (-12.2, .6): toczony(p+'nit%d_%d' % (i, int(x)), [(.55, 0), (.5, .35), (0, .4)], zel, 6, M.Translation((x, s*ZY, ZZ)) @ M.Rotation(t, 4, 'X') @ M.Translation((0, 0, ZR-.05)))
    w(klocek(p+'lata', -16.4, -13, -1.9, 1.7, -.25, .28, braz, None, .15), M.Translation((0, s*ZY, ZZ)) @ M.Rotation(math.radians(-s*35), 4, 'X') @ M.Translation((0, 0, 5.5)) @ M.Rotation(math.radians(-14), 4, 'Y'))
    k('zawor', [(0, -20.2), (1.6, -20.2), (1.6, -19), (1, -18.8), (1, -17.8)], jas, 10); k('kolnierz', [(1.5, 5.6), (2.4, 5.8), (2.4, 7), (1.4, 7.2), (0, 7.2)], jas, 12)
    rura(p+'przewod', [(6.8, s*ZY, ZZ), (9.4, s*6.4, ZZ+.4), (12.4, s*5.4, 12.6), (15.4, s*3.2, 12.2), (17, s*2, 12)], 1.15, cie); rura(p+'odpowietrznik', [(-19.4, s*ZY, ZZ), (-19.8, s*4, 11), (-17.6, s*2.4, 7), (-13.8, s*2, 4.6)], .75, jas, 6)
wx('Kolektor', [(0, -9.5), (1.3, -9.5), (1.6, -8.8), (1.6, 1.2), (1.3, 2), (0, 2)], zel, 0, 0, 18.4, 12)
for x in (-7.2, .2): rura('Kolektor_odnoga%d' % int(x), [(x, 4, 19), (x, 2, 19.8), (x, -2, 19.8), (x, -4, 19)], .8, jas, 6)
toczony('Manometr', [(1, 0), (1, 1.4), (2, 1.5), (2, 2.6), (1.5, 2.7), (0, 2.5)], jas, 12, M.Translation((-3.4, 0, 19.4)))
# ---------------- pompa i dysza ----------------
OZ = 11.5
graniasto('Pompa', [(5, -4), (12, -4), (13.4, -2.6), (13.4, 2.6), (12, 4), (5, 4)], 4.6, 14.4, zel, None, .7); klocek('Pompa_glowica', 6.4, 11.6, -2.8, 2.8, 14.2, 16.2, braz, None, .5)
for i in range(3): klocek('Pompa_zeberko%d' % i, 6.7+i*1.9, 7.5+i*1.9, -3.1, 3.1, 14.6, 17, cza, None, .15)
wx('Rura', [(2.3, 13), (2.3, 23.4)], jas, 0, 0, OZ, 14)
for i in range(4): x = 14.4+i*2.1; wx('Zeberko%d' % i, [(2.2, x-.55), (3.5, x-.5), (3.5, x+.5), (2.2, x+.55)], braz if i % 2 else zel, 0, 0, OZ, 14)
wx('Dysza', [(2.3, 21.8), (3.6, 22.2), (3.9, 23), (3.9, 24.2), (3.2, 25), (3.5, 27), (4.3, 28.2), (3.6, 28.3), (2.8, 27)], cie, 0, 0, OZ, 16); wx('Dysza_strona', [(3.95, 22.9), (4.25, 23), (4.25, 24.1), (3.95, 24.2)], strona, 0, 0, OZ, 16); wx('Dysza_otwor', [(3, 27.3), (0, 26.6)], otw, 0, 0, OZ, 14)
for i in range(3):
    t = math.radians(90+i*120); q = lambda r, x: (x, r*math.cos(t), OZ+r*math.sin(t)); rura('Klatka%d' % i, [q(3.6, 13), q(5, 14.6), q(5, 21), q(4, 23.4)], .55, jas, 6)
klocek('Podpora', 12, 21, -1.2, 1.2, 6.6, 9, cie, None, .4); rura('Zapalnik', [(13, 0, 6.8), (20, 0, 6.6), (25, 0, 7), (28.6, 0, 8.6)], .7, jas, 6)
# ---------------- kamera, rendery ----------------
WYLOT = (27.5, 0., OZ); open(os.path.join(OUT, 'wylot.txt'), 'w').write(repr(WYLOT))
cam = kamera(SC); swiatlo(SC, 3.2, .2, .13); SC.eevee.taa_render_samples = 16; SC.render.filter_size = .5
r = bpy.data.objects.new('Miotacz_os', None); SC.collection.objects.link(r); bpy.context.view_layer.update()
for o in list(SC.objects):
    if o.type == 'MESH': m = o.matrix_world.copy(); o.parent = r; o.matrix_world = m
bpy.context.view_layer.update()
if len(a) > 1: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[1]))
if os.environ.get('DUZY'):
    sc = SC.render; sc.resolution_x, sc.resolution_y = 1100, 850; cd = cam.data; cd.shift_x = cd.shift_y = 0; cd.ortho_scale = 62; SC.eevee.taa_render_samples = 48; SC.world.node_tree.nodes['Background'].inputs[1].default_value = .3
    for n, az, el in (('przod', -35, 35), ('tyl', 215, 38)):
        A, E = math.radians(az), math.radians(el); d = V((math.cos(A)*math.cos(E), math.sin(A)*math.cos(E), math.sin(E))); cam.location = V((3, 0, 10))+d*1500; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.filepath = os.path.join(OUT, 'duzy_%s.png' % n); bpy.ops.render.render(write_still=True)
    sys.exit()
KATY = [int(x) for x in os.environ.get('KATY', ','.join(map(str, range(216)))).split(',') if x]
def ustaw(i):
    h, s, p = katy.opis(i); R = M.Rotation(math.radians(h), 4, 'Z') @ M.Rotation(-math.radians(katy.PRZECHYL[p]), 4, 'Y'); r.matrix_world = R @ M.Rotation(math.radians(s), 4, 'Z'); return R.to_3x3() @ V((0, 0, 1))
def przebieg(co, f=None):
    for i in KATY:
        n = ustaw(i)
        if f: f(n)
        SC.render.filepath = os.path.join(OUT, 'w%03d_%s.png' % (i, co)); bpy.ops.render.render(write_still=True)
next(n for n in strona.node_tree.nodes if n.type == 'VECT_MATH' and n.name == 'Vector Math').inputs[0].default_value = C(82, 82, 82)[:3]
przebieg('kolor')
SC.view_settings.view_transform = 'Raw'; SC.eevee.taa_render_samples = 1; SC.render.filter_size = .01; SC.render.image_settings.color_depth = '16'; WEZ = []
for m in bpy.data.materials:      # dane: R = wysokosc nad plaszczyzna kadluba/256 (przesunieta o 16), G = kolor strony
    t = m.node_tree; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); gg, s, x, e, u = [t.nodes.new(q) for q in ('ShaderNodeNewGeometry', 'ShaderNodeVectorMath', 'ShaderNodeCombineColor', 'ShaderNodeEmission', 'ShaderNodeMath')]
    s.operation = 'DOT_PRODUCT'; u.operation = 'MULTIPLY_ADD'; u.inputs[2].default_value = 16/256; t.links.new(gg.outputs['Position'], s.inputs[0]); t.links.new(s.outputs['Value'], u.inputs[0]); t.links.new(u.outputs[0], x.inputs[0]); x.inputs[1].default_value = float(m.name == 'ow_side'); x.inputs[2].default_value = 0; t.links.new(x.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs['Surface']); WEZ.append((s, u))
def plaszczyzna(n):      # glebia oryginalow = odleglosc od pochylonej plaszczyzny wzdluz promienia kamery (glebia_przechylu.py)
    k = katy.KY/(n.y*-katy.KZ+n.z*katy.KY)
    for s, u in WEZ: s.inputs[1].default_value = tuple(n); u.inputs[1].default_value = k/256
przebieg('dane', plaszczyzna)
