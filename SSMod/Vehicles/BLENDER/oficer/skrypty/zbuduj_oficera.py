"""Oficer (styl NKWD/KGB) do Original War: siatka od zera, szkielet, wagi, poza stojaca i chod.
Uruchomienie: blender.exe -b --factory-startup --python zbuduj_oficera.py
Jednostki: metry, postac patrzy w -Y, lewa strona postaci = +X. Skala gry: 1 m = 39.3 px."""
import bpy, bmesh, math, os
from math import sin, cos, pi, radians, degrees, sqrt, atan2, acos
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__))
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene
COL = bpy.data.collections.new('Oficer'); SC.collection.children.link(COL)

# ---------- materialy ----------
def lin(c): return tuple(((x/255)/12.92 if x/255 <= .04045 else ((x/255+.055)/1.055)**2.4) for x in c)
def mat(name, rgb, rough=.8, metal=0., grain=0., bump=0., scale=60., spec=.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = lin(rgb); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Specular IOR Level'].default_value = spec; m.diffuse_color = (*c, 1)
    if grain or bump:
        tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 4
        nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        if grain:
            r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
            r.color_ramp.elements[0].color = (*[x*(1-grain) for x in c], 1); r.color_ramp.elements[1].color = (*[min(1, x*(1+grain)) for x in c], 1)
            nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
        if bump:
            u = nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .004
            nt.links.new(n.outputs['Fac'], u.inputs['Height']); nt.links.new(u.outputs['Normal'], b.inputs['Normal'])
    return m
M_COAT = mat('of_plaszcz', (98, 100, 62), .92, grain=.09, bump=.25, scale=38, spec=.15)
M_COLL = mat('of_kolnierz', (66, 68, 42), .95, grain=.12, bump=.2, scale=60, spec=.1)
M_TUN = mat('of_bluza', (128, 118, 74), .9, grain=.1, spec=.15)
M_BREE = mat('of_bryczesy', (38, 47, 78), .9, grain=.15, spec=.15)
M_BOOT = mat('of_buty', (44, 40, 37), .62, spec=.3)
M_SOLE = mat('of_podeszwa', (24, 22, 20), .8)
M_GLOV = mat('of_rekawiczki', (38, 32, 28), .45, spec=.45)
M_LEA = mat('of_skora_pasy', (108, 62, 32), .5, grain=.12, spec=.4)
M_LEAD = mat('of_skora_kabura', (80, 46, 26), .5, grain=.12, spec=.4)
M_BRASS = mat('of_mosiadz', (214, 172, 84), .32, .75, spec=.5)
M_GOLD = mat('of_galon', (178, 134, 52), .7, .1)
M_SIDE = mat('ow_side', (176, 22, 26), .75, spec=.2)      # kolor strony, w grze indeksy 1-24
M_RED = mat('of_czerwien', (176, 22, 26), .7, spec=.2)       # stala czerwien: order, baretka, gwiazda klamry
M_SKIN = mat('ow_skin', (200, 150, 112), .6)              # kolor skory, w grze indeksy 25-48
M_WHITE = mat('of_podszyjnik', (214, 208, 190), .9)

# ---------- wagi ----------
def ss(a, b, x):
    t = max(0., min(1., (x-a)/(b-a))) if a != b else float(x > a); return t*t*(3-2*t)
def w_torso(p):
    s = ss(1.05, 1.17, p.z); c = ss(1.17, 1.31, p.z); w = {'Hip': 1-s, 'Spine': s*(1-c), 'Chest': s*c}
    k = ss(.10, .22, abs(p.x))*ss(1.30, 1.42, p.z)*.75
    if k > 0:
        w = {a: b*(1-k) for a, b in w.items()}; w['Shoulder.'+('L' if p.x > 0 else 'R')] = k
    return w
def w_skirt(p, sgn=0):
    side = sgn or (1 if p.x > 0 else -1)
    th = atan2(p.x, -p.y); f = .5+.5*cos(th); f = ss(.12, .88, f)
    h = ss(.90, 1.06, p.z); s2 = 1-ss(.60, .80, p.z)
    mid = ss(.72, .92, p.z) if p.y > 0 else ss(.64, .86, p.z)
    l = ss(-.09, .09, p.x); l = l*mid + (1. if side > 0 else 0.)*(1-mid)
    w = {'Hip': h}
    for S, sw in (('L', l), ('R', 1-l)):
        for F, fw in (('F', f), ('B', 1-f)):
            for n, nw in (('1', 1-s2), ('2', s2)): w['Skirt%s%s.%s' % (F, n, S)] = (1-h)*sw*fw*nw
    return w
def rigid(w): return lambda p: w

# ---------- siatki ----------
OBJ = []
def mk(name, vs, fs, mt, wf, sub=0, solid=0., smooth=True, bevel=0., offs=1.):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.validate()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if not solid: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); COL.objects.link(ob); me.materials.append(mt)
    if solid: m = ob.modifiers.new('g', 'SOLIDIFY'); m.thickness = solid; m.offset = offs
    if bevel: m = ob.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = 2; m.limit_method = 'ANGLE'
    if sub: m = ob.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = sub
    if ob.modifiers:
        dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data = n; bpy.data.meshes.remove(me); n.name = name; me = n
    if smooth: me.shade_smooth()
    if bevel or solid: me.set_sharp_from_angle(angle=radians(50))
    if wf:
        vg = {}
        for v in me.vertices:
            w = {a: b for a, b in wf(v.co).items() if b > .002}; t = sum(w.values())
            for a, b in w.items():
                if a not in vg: vg[a] = ob.vertex_groups.new(name=a)
                vg[a].add([v.index], b/t, 'REPLACE')
    OBJ.append(ob); return ob
def grid(rows, closed=False, caps=False):
    n = len(rows[0]); vs = [p for r in rows for p in r]; fs = []
    for i in range(len(rows)-1):
        for j in range(n if closed else n-1):
            k = (j+1) % n; fs.append((i*n+j, i*n+k, (i+1)*n+k, (i+1)*n+j))
    if caps: fs += [tuple(range(n))[::-1], tuple(range((len(rows)-1)*n, len(rows)*n))]
    return vs, fs
def se(a, b, th, n=2.4):
    s, c = sin(th), cos(th); return a*math.copysign(abs(s)**(2/n), s), -b*math.copysign(abs(c)**(2/n), c)
def lerp(tab, z):
    if z <= tab[0][0]: return tab[0][1:]
    for p, q in zip(tab, tab[1:]):
        if z <= q[0]:
            t = (z-p[0])/(q[0]-p[0]); return [x+(y-x)*t for x, y in zip(p[1:], q[1:])]
    return tab[-1][1:]
def tube(path, radii, n=16, up=V((0, -1, 0)), wob=None):
    rows = []
    for i, p in enumerate(path):
        t = (path[min(i+1, len(path)-1)]-path[max(i-1, 0)]).normalized(); u = (up-t*up.dot(t)).normalized(); s = t.cross(u); ra, rb = radii[i]
        rows.append([p+u*(rb*cos(2*pi*j/n))*(1+(wob(i, j) if wob else 0))+s*(ra*sin(2*pi*j/n))*(1+(wob(i, j) if wob else 0)) for j in range(n)])
    return rows
def box(name, c, size, mt, wf, rot=Matrix(), bevel=.004, taper=1.):
    x, y, z = [s/2 for s in size]; vs = []
    for k, tp in ((-z, taper), (z, 1)): vs += [V((-x*tp, -y, k)), V((x*tp, -y, k)), V((x*tp, y, k)), V((-x*tp, y, k))]
    vs = [V(c)+rot.to_3x3()@v for v in vs]
    return mk(name, vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mt, wf, bevel=bevel)

# tors plaszcza
TOR = [(1.03, .172, .132, .0), (1.08, .170, .130, .0), (1.15, .180, .138, -.002), (1.24, .197, .150, -.006), (1.32, .208, .152, -.006),
       (1.385, .207, .140, .0), (1.425, .185, .120, .006), (1.455, .145, .100, .010), (1.478, .100, .084, .012), (1.50, .074, .072, .012)]
rows = [[V((x, y+c, z)) for x, y in (se(a, b, 2*pi*j/32) for j in range(32))] for z, a, b, c in TOR]
tors = mk('plaszcz_tors', *grid(rows, True, False), M_COAT, w_torso, sub=2)

# spodnica plaszcza: dwie poly, rozciecie z przodu i z tylu
Z0, Z1 = 1.076, .455
SKA = [(0., .171, .131), (.10, .186, .146), (.24, .206, .164), (.55, .232, .192), (1., .264, .232)]
def sk_pt(th, t, sgn, extra=0.):
    a, b = lerp(SKA, t); r = 1+.062*t*cos(6*th+.6)+.02*t*cos(11*th)
    x, y = se((a+extra)*r, (b+extra)*r, th, 2.3); return V((sgn*x, y, Z0+(Z1-Z0)*t+.012*t*cos(3*th)))
def panel(sgn):
    rows = []; NT, NU = 14, 26
    for i in range(NT+1):
        t = i/NT; op = ss(.30, 1., t)
        f0 = radians((-17 if sgn > 0 else -2)*(1-op)+11*op); f1 = radians((185 if sgn > 0 else 180)-(14 if sgn > 0 else 9)*ss(.45, 1., t))
        row = []
        for j in range(NU+1):
            th = f0+(f1-f0)*j/NU; ex = (.007*(1-ss(.1, .4, th)) if sgn > 0 else -.003*(1-ss(.1, .4, th)))
            if sgn > 0: ex += .005*ss(pi-.3, pi, th)
            row.append(sk_pt(th, t, sgn, ex))
        rows.append(row)
    return rows
PAN = {s: panel(s) for s in (1, -1)}
for s, n in ((1, 'L'), (-1, 'R')):
    vs, fs = grid(PAN[s]); fs = fs if s < 0 else [f[::-1] for f in fs]
    mk('plaszcz_pola_'+n, vs, fs, M_COAT, lambda p, s=s: w_skirt(p, s), sub=1, solid=.007, offs=0)
    # kant w kolorze strony wzdluz przedniej krawedzi i dolu
    e = [r[0] for r in PAN[s]][1:]
    mk('kant_przod_'+n, *grid(tube(e, [(.0042, .0042)]*len(e), 6), True, True), M_SIDE, lambda p, s=s: w_skirt(p, s))

dg = bpy.context.evaluated_depsgraph_get()
def bvh(obs):
    vs, fs = [], []
    for o in obs:
        b = len(vs); vs += [v.co.copy() for v in o.data.vertices]; fs += [tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs, fs)
BODY = bvh(OBJ[:1]+[o for o in OBJ if 'pola' in o.name]); TB = bvh([tors])
def fr(x, z, back=False, off=0., tree=None):
    h = (tree or BODY).ray_cast(V((x, .6 if back else -.6, z)), V((0, -1 if back else 1, 0)))
    if h[0] is None: h = (tree or BODY).find_nearest(V((x, .1 if back else -.1, z)))
    n = h[1]; n = n if n.dot(V((0, 1 if back else -1, .001))) > 0 else -n; return h[0]+n*off, n
def patch(name, quad, mt, off, th, back=False, nu=6, nv=8, wf=w_torso, tree=None):
    """Czworokat (x,z) rzucony na powierzchnie: rogi TL, TR, BR, BL"""
    tl, tr, br, bl = [V((*q, 0)) for q in quad]; rows = []
    for i in range(nv+1):
        l, r = tl.lerp(bl, i/nv), tr.lerp(br, i/nv); rows.append([fr(*(l.lerp(r, j/nu)).xy, back, off, tree)[0] for j in range(nu+1)])
    vs, fs = grid(rows); c = (rows[1][0]-rows[0][0]).cross(rows[0][1]-rows[0][0]); 
    if (c.y < 0) == back: fs = [f[::-1] for f in fs]
    return mk(name, vs, fs, mt, wf, solid=th, offs=1, bevel=min(.002, th*.4))
def ribbon(name, pts, width, th, mt, off, wf, tree=None, closed=False):
    P = []
    for p in pts:
        h = (tree or BODY).find_nearest(p); n = (p-h[0]); n = n.normalized() if n.length > 1e-5 else h[1]; P.append((h[0]+n*off, n))
    for _ in range(3):
        Q = [((P[i-1][0]+P[i][0]*2+P[(i+1) % len(P)][0])/4, (P[i-1][1]+P[i][1]*2+P[(i+1) % len(P)][1]).normalized()) if closed or 0 < i < len(P)-1 else P[i] for i in range(len(P))]; P = [(q+n*max(0, (p-q).dot(n)), n) for (p, _), (q, n) in zip(P, Q)]
    rows = []; N = len(P)
    for i, (p, n) in enumerate(P):
        a, b = (P[(i-1) % N][0], P[(i+1) % N][0]) if closed else (P[max(i-1, 0)][0], P[min(i+1, N-1)][0])
        s = n.cross((b-a).normalized()).normalized()*width/2; rows.append([p-s, p+s, p+s+n*th, p-s+n*th])
    if closed: rows.append(rows[0])
    return mk(name, *grid(rows, True, not closed), mt, wf, bevel=.0012)
def disc(name, p, n, r, th, mt, wf, seg=12, dome=.5):
    q = n.to_track_quat('Z', 'Y'); rows = [[p+q@V((r*k*cos(2*pi*j/seg), r*k*sin(2*pi*j/seg), h*th)) for j in range(seg)] for k, h in ((1, 0), (1, .5), (.75, .85), (.3, 1))]
    return mk(name, *grid(rows, True, True), mt, wf)
def star(name, p, n, r, th, mt, wf, up=V((0, 0, 1))):
    x = up.cross(n).normalized(); y = n.cross(x); ring = [p+(x*sin(pi*k/5)+y*cos(pi*k/5))*(r if k % 2 == 0 else r*.42) for k in range(10)]
    vs = ring+[p+n*th]+[p-n*th*.3]; return mk(name, vs, [(k, (k+1) % 10, 10) for k in range(10)]+[((k+1) % 10, k, 11) for k in range(10)], mt, wf, smooth=False)

# wyciecie V: bluza, podszyjnik, klapy, zapiecie
patch('bluza', [(-.062, 1.478), (.062, 1.478), (.012, 1.335), (-.012, 1.335)], M_TUN, .002, .004, nv=10, tree=TB)
for s in (1, -1):
    patch('klapa_kant_%+d' % s, [(s*.056, 1.462), (s*.142, 1.418), (s*.104, 1.352), (s*.006, 1.318)], M_SIDE, .006, .006, nu=8, nv=10, tree=TB)
    patch('klapa_%+d' % s, [(s*.055, 1.474), (s*.135, 1.424), (s*.099, 1.358), (s*.010, 1.326)], M_COLL, .012, .005, nu=8, nv=10, tree=TB)
# zakladka plaszcza (lewa pola na prawa) i dwa rzedy guzikow
patch('zapiecie_kant', [(-.088, 1.335), (-.080, 1.335), (-.056, 1.085), (-.064, 1.085)], M_SIDE, .001, .005, nu=2, nv=12, tree=TB)
for i, z in enumerate((1.300, 1.235, 1.170, 1.115)):
    for s in (1, -1):
        p, n = fr(s*(.074-.0045*i), z, off=.004, tree=TB); disc('guzik_%d_%+d' % (i, s), p, n, .0125, .008, M_BRASS, w_torso)
for i, z in enumerate((.985, .915)):
    for s in (1, -1):
        p, n = fr(s*.072, z, off=.004); disc('guzik_dol_%d_%+d' % (i, s), p, n, .0125, .008, M_BRASS, rigid(w_skirt(p)))

# szyja (bez glowy) i kolnierz
mk('szyja', *grid([[V((r*sin(2*pi*j/20), y-r*1.05*cos(2*pi*j/20), z)) for j in range(20)] for z, r, y in ((1.40, .056, .012), (1.47, .054, .010), (1.515, .052, .004), (1.528, .046, .003), (1.532, .025, .003))], True, True), M_SKIN, lambda p: {'Neck': ss(1.44, 1.50, p.z), 'Chest': 1-ss(1.44, 1.50, p.z)}, sub=1)
mk('podszyjnik', *grid([[V((r*sin(2*pi*j/20), .008-r*1.05*cos(2*pi*j/20), z)) for j in range(20)] for z, r in ((1.44, .062), (1.478, .0590), (1.480, .056), (1.44, .057))], True), M_WHITE, w_torso)
def collar(o=0., f=0.):
    rows = []; N = 28
    for k in range(5):
        row = []
        for j in range(N+1):
            th = radians(24-f)+(2*pi-2*radians(24-f))*j/N; d = min(th, 2*pi-th); fw = 1-ss(.4, 1.5, d)
            r, z = [(.072, 1.462), (.074, 1.505), (.081+o, 1.519+o*.6), (.098+o, 1.500), (.124+o+.032*fw, 1.462-.030*fw-f*.0006)][k]
            row.append(V((r*1.04*sin(th), .012-r*cos(th)*(1.0+.06*fw), z+.008*(1-fw)*(k in (1, 2)))))
        rows.append(row)
    return rows
vs, fs = grid(collar()); kol = mk('kolnierz', vs, fs, M_COLL, w_torso, sub=1, solid=.006, offs=0)
cr = [r for r in collar(.003)[4]]; mk('kolnierz_kant', *grid(tube(cr, [(.004, .004)]*len(cr), 6, up=V((0, 0, 1))), True, True), M_SIDE, w_torso)
KB = bvh([kol])
for s in (1, -1):   # patki na kolnierzu
    rows, rg = [], []
    def kp(u, v, off):
        th = radians(27+34*u); r = .100+.034*v; g = V((s*r*1.04*sin(th), .012-r*cos(th)*1.05, 1.497-.055*v)); d = V((s*sin(th)*.6, -cos(th)*.6, .9)).normalized()
        h = KB.ray_cast(g+d*.08, -d); q = h[0] if h[0] else KB.find_nearest(g)[0]; return q+d*off, d
    for nm, a, b, off, th, mt in (('patka_zloto', 0., 1., .001, .003, M_GOLD), ('patka', .07, .93, .003, .004, M_SIDE)):
        g = [[kp(a+(b-a)*j/6, a+(b-a)*i/4, off)[0] for j in range(7)] for i in range(5)]; vs, fs = grid(g)
        mk('%s_%+d' % (nm, s), vs, fs if s > 0 else [f[::-1] for f in fs], mt, w_torso, solid=th, offs=1)
    for u in (.32, .68):
        p, d = kp(u, .5, .008); star('patka_gw_%+d_%.2f' % (s, u), p, d, .009, .004, M_BRASS, w_torso)

# rekawy, mankiety, rekawiczki
ARM = {}
for s, S in ((1, 'L'), (-1, 'R')):
    A = V((s*.180, .004, 1.402)); E = A+V((s*sin(radians(16)), 0, -cos(radians(16))))*.285; W = E+V((s*.17, -.26, -.95)).normalized()*.245
    ARM[S] = (A, E, W); up, lo = (E-A).normalized(), (W-E).normalized()
    path, rad = [], []
    for d, r in ((-.066, .012), (-.060, .036), (-.040, .060), (-.012, .074), (.03, .077), (.08, .073), (.14, .069), (.20, .066), (.25, .064)): path.append(A+up*d); rad.append((r*.94, r))
    path.append(E+(lo-up)*.004); rad.append((.061, .064))
    for d, r in ((.035, .062), (.09, .060), (.14, .057), (.19, .055), (.235, .056)): path.append(E+lo*d); rad.append((r*.95, r))
    def wa(p, A=A, E=E, up=up, lo=lo, S=S):
        k = (p-A).dot(up); e = ss(-.045, .045, (p-E).dot((up+lo).normalized())); sh = 1-ss(-.05, .045, k)
        return {'Shoulder.'+S: sh*.55, 'UpperArm.'+S: (1-sh*.55)*(1-e), 'LowerArm.'+S: e}
    fold = lambda i, j: .035*sin(i*2.1+cos(2*pi*j/18)*2.2)*(1 if 5 < i < 13 else 0)
    mk('rekaw_'+S, *grid(tube(path, rad, 18, wob=fold), True, True), M_COAT, wa, sub=1)
    c = [(.150, .060), (.152, .0665), (.200, .0655), (.247, .0665), (.250, .060), (.240, .050)]
    mk('mankiet_'+S, *grid(tube([E+lo*d for d, r in c], [(r*.95, r) for d, r in c], 18), True), M_COLL, rigid({'LowerArm.'+S: 1}), sub=1)
    c = [(.146, .060), (.147, .0675), (.155, .0675), (.156, .060)]
    mk('mankiet_kant_'+S, *grid(tube([E+lo*d for d, r in c], [(r*.95, r) for d, r in c], 18), True), M_SIDE, rigid({'LowerArm.'+S: 1}))
    # dlon: grzbiet na zewnatrz, palce lekko zgiete
    H = V((lo.x*.6, lo.y*.9, lo.z)).normalized(); out = (V((s, 0, 0))-H*(H.x*s)).normalized(); fwd = V((0, -1, 0)); fwd = (fwd-H*fwd.dot(H)-out*fwd.dot(out)).normalized()
    wh = rigid({'Hand.'+S: 1})
    pr = [(-.03, .026, .028), (0., .029, .033), (.03, .021, .040), (.065, .020, .044), (.092, .017, .041), (.10, .010, .034)]
    rows = [[W+H*d+out*(a*cos(2*pi*j/14))+fwd*(b*sin(2*pi*j/14)) for j in range(14)] for d, a, b in pr]
    mk('dlon_'+S, *grid(rows, True, True), M_GLOV, wh, sub=1)
    for f in range(4):
        L = (.066, .074, .070, .056)[f]; b0 = W+H*.086+fwd*(.030-.020*f); pth = [b0]; a = .25
        for q in range(4): pth.append(pth[-1]+(H*cos(a)-out*sin(a))*L/4); a += .33
        mk('palec_%s%d' % (S, f), *grid(tube(pth, [(.0105, .0105)]*3+[(.0095, .0095), (.005, .005)], 8, up=fwd), True, True), M_GLOV, wh, sub=1)
    t0 = W+H*.022+fwd*.028; mk('kciuk_'+S, *grid(tube([t0, t0+H*.024+fwd*.018-out*.006, t0+H*.050+fwd*.022-out*.014, t0+H*.066+fwd*.018-out*.018], [(.013, .013), (.0125, .0125), (.011, .011), (.005, .005)], 8, up=out), True, True), M_GLOV, wh, sub=1)
    # pagony
    wp = rigid({'Chest': .45, 'Shoulder.'+S: .55}); SB = bvh([tors, bpy.data.objects['rekaw_'+S]])
    def board(name, x0, x1, hw, off, th, mt, tip=.012):
        rows = []
        for i in range(11):
            t = i/10; x = x0+(x1-x0)*t; w = hw*(1 if t > .12 else .62+.38*t/.12); r = []
            for j in range(5):
                h = SB.ray_cast(V((s*x, .008+w*(j/2-1), 1.8)), V((0, 0, -1))); mid = SB.ray_cast(V((s*x, .008, 1.8)), V((0, 0, -1)))
                r.append(V((s*x, .008+w*(j/2-1), max(h[0].z, mid[0].z-.012)+off)))
            rows.append(r)
        z = [max(p.z for p in r) for r in rows]      # gorna obwiednia: gladki luk bez zapadania miedzy torsem a rekawem
        e = [max([z[i]]+[z[a]+(z[b]-z[a])*(i-a)/(b-a) for a in range(i) for b in range(i+1, 11)]) for i in range(11)]
        for i in range(11):
            for j in range(5): rows[i][j].z = e[i]-.004*(j/2-1)**2
        vs, fs = grid(rows); return mk(name, vs, fs if s > 0 else [f[::-1] for f in fs], mt, wp, solid=th, offs=1)
    board('pagon_'+S, .100, .216, .036, .002, .008, M_SIDE); board('pagon_galon_'+S, .106, .211, .0215, .009, .004, M_GOLD); board('pagon_przeswit_'+S, .108, .2105, .0070, .0125, .003, M_SIDE)
    GB = bvh([bpy.data.objects['pagon_przeswit_'+S]])
    for x in (.192, .158):
        h = GB.ray_cast(V((s*x, .008, 1.8)), V((0, 0, -1))); star('pagon_gw_%s_%.3f' % (S, x), h[0]+h[1]*.0005, h[1], .013, .005, M_BRASS, wp, up=V((0, -1, 0)))
    h = GB.ray_cast(V((s*.122, .008, 1.8)), V((0, 0, -1))); disc('pagon_guzik_'+S, h[0], h[1], .0095, .007, M_BRASS, wp)
# naszywka na lewym rekawie
A, E, W = ARM['L']; SL = bvh([bpy.data.objects['rekaw_L']]); c = A.lerp(E, .47)
for nm, r, off, mt in (('naszywka_zloto', .030, .001, M_GOLD), ('naszywka', .0255, .003, M_SIDE)):
    vs = []; 
    for q in range(17):
        k, a = (0, 0) if q == 16 else (1, 2*pi*q/16); g = c+V((.2, r*k*cos(a)*.85, r*k*sin(a)*1.15)); h = SL.ray_cast(g, V((-1, 0, 0))); vs.append(h[0]+h[1]*off)
    mk(nm, vs, [(q, (q+1) % 16, 16) for q in range(16)], mt, rigid({'UpperArm.L': 1}), solid=.003)
h = SL.ray_cast(c+V((.2, 0, 0)), V((-1, 0, 0))); star('naszywka_gw', h[0]+h[1]*.007, h[1], .014, .004, M_BRASS, rigid({'UpperArm.L': 1}))

# pas glowny, klamra, koalicyjka
def round_belt(z, off, n=48): return [V((x*1.3, y*1.3, z)) for x, y in (se(.25, .2, 2*pi*j/n) for j in range(n))]
ribbon('pas', round_belt(1.066, 0), .050, .006, M_LEA, .003, w_torso, closed=True)
p, n = fr(0, 1.066, off=.012); box('klamra', p, (.062, .010, .052), M_BRASS, rigid(w_torso(p)), bevel=.004); star('klamra_gw', p+V((0, -.005, 0)), V((0, -1, 0)), .019, .006, M_RED, rigid(w_torso(p)))
def around(pts, n=9):
    out = []
    for a, b in zip(pts, pts[1:]): out += [a.lerp(b, k/n) for k in range(n)]
    return out+[pts[-1]]
AC = bvh([tors]+[o for o in OBJ if o.name.startswith('klapa')])
ribbon('koalicyjka_przod', around([V((-.147, .0, 1.56)), V((-.150, -.10, 1.52)), V((-.108, -.24, 1.37)), V((.01, -.24, 1.21)), V((.120, -.21, 1.072))]), .026, .004, M_LEA, .005, w_torso, tree=AC)
ribbon('koalicyjka_tyl', around([V((-.147, .0, 1.56)), V((-.138, .12, 1.52)), V((-.08, .25, 1.36)), V((.03, .25, 1.21)), V((.11, .22, 1.072))]), .026, .004, M_LEA, .005, w_torso, tree=AC)
p, n = fr(-.052, 1.300, off=.012, tree=AC); box('koalicyjka_klamra', p, (.030, .006, .024), M_BRASS, rigid(w_torso(p)), rot=Matrix.Rotation(radians(30), 4, 'Y'), bevel=.002)
# odznaczenia
for i, (z, mt) in enumerate(((1.268, M_GOLD), (1.256, M_RED))): patch('baretki_%d' % i, [(.098, z+.006), (.142, z+.006), (.142, z-.006), (.098, z-.006)], mt, .002, .004, nu=4, nv=1, tree=TB)
p, n = fr(-.128, 1.235, off=.002, tree=TB); star('order_zloto', p, n, .021, .005, M_BRASS, w_torso); star('order', p+n*.002, n, .015, .007, M_RED, w_torso)
# tyl: dragon z guzikami, faldy
patch('dragon', [(-.095, 1.135), (.095, 1.135), (.095, 1.098), (-.095, 1.098)], M_COLL, .002, .006, back=True, nu=10, nv=2, tree=TB)
for s in (1, -1): p, n = fr(s*.078, 1.117, True, .008, TB); disc('dragon_guzik_%+d' % s, p, n, .012, .007, M_BRASS, w_torso)
# klapki kieszeni
for s in (1,): patch('kieszen_%+d' % s, [(s*.090, .945), (s*.165, .955), (s*.168, .915), (s*.092, .905)], M_COLL, .001, .006, wf=w_skirt, nu=6, nv=3)

# kabura (prawe biodro) i mapnik (lewe biodro, z tylu)
def at(deg, z, off):
    a = radians(deg); d = V((sin(a), -cos(a), 0)); h = BODY.ray_cast(V((0, 0, z))+d*.6, -d); return h[0]+d*off, d
def slab(name, deg, z, w, h, t, mt, tilt=0., taper=.8, off=0., wf=None):
    p, d = at(deg, z, t/2+off); x = V((0, 0, 1)).cross(d).normalized(); R = Matrix((x, -d, V((0, 0, 1)))).transposed() if False else Matrix((x, -d, x.cross(-d))).transposed()
    R = R @ Matrix.Rotation(radians(tilt), 3, 'Y'); return box(name, p, (w, t, h), mt, wf or rigid(w_skirt(V((p.x, p.y, .97)))), rot=R.to_4x4(), bevel=.010, taper=taper), p, d, R
wk = rigid(w_skirt(at(-50, .96, 0)[0]))
_, p, d, R = slab('kabura', -50, .955, .088, .175, .040, M_LEAD, tilt=-6, taper=.62, off=.006, wf=wk)
box('kabura_klapa', p+R@V((0, -.012, .050)), (.098, .030, .088), M_LEA, wk, rot=R.to_4x4(), bevel=.009, taper=.72); disc('kabura_zatrzask', p+R@V((0, -.027, .020)), d, .009, .006, M_BRASS, wk)
wm = rigid(w_skirt(at(108, .93, 0)[0]))
_, p, d, R = slab('mapnik', 108, .905, .165, .200, .030, M_LEAD, taper=.96, off=.008, wf=wm)
box('mapnik_klapa', p+R@V((0, -.010, .045)), (.172, .020, .118), M_LEA, wm, rot=R.to_4x4(), bevel=.007, taper=.9); disc('mapnik_zatrzask', p+R@V((0, -.021, -.002)), d, .010, .005, M_BRASS, wm)
for k in (-.055, .055): box('mapnik_pasek_%+.2f' % k, p+R@V((k, .002, .128)), (.018, .007, .090), M_LEA, wm, rot=R.to_4x4(), bevel=.002)

# kabura pusta (klapa odchylona), widoczna gdy pistolet jest w dloni
_, p, d, R = slab('kabura_wnetrze', -50, 1.036, .062, .012, .026, M_BOOT, tilt=-6, taper=1, off=.013, wf=wk)
_, p, d, R = slab('kabura_klapa_otwarta', -50, 1.005, .090, .075, .008, M_LEA, taper=.75, off=.052, wf=wk)

# pistolet w stylu TT i dlon zacisnieta na chwycie
M_STEEL = mat('of_stal', (92, 97, 104), .38, .6, spec=.5); M_GRIP = mat('of_okladziny', (52, 34, 24), .6)
A, E, W = ARM['R']; lo = (W-E).normalized(); H = V((lo.x*.6, lo.y*.9, lo.z)).normalized(); out = (V((-1, 0, 0))-H*(-H.x)).normalized(); fwd = V((0, -1, 0)); fwd = (fwd-H*fwd.dot(H)-out*fwd.dot(out)).normalized()
RP = Matrix((H, fwd.cross(H), fwd)).transposed(); wr = rigid({'Bron': 1}); PO = -.027
def pb(name, h, t, size, mt, tilt=0., o=PO, bevel=.003): return box(name, W+H*h+fwd*t+out*o, size, mt, wr, rot=(RP@Matrix.Rotation(radians(tilt), 3, 'Y')).to_4x4(), bevel=bevel)
pb('pistolet_zamek', .145, .058, (.225, .029, .032), M_STEEL, bevel=.005); pb('pistolet_szkielet', .135, .036, (.150, .025, .018), M_STEEL)
pb('pistolet_chwyt', .073, -.012, (.045, .029, .100), M_GRIP, tilt=8, bevel=.007); pb('pistolet_magazynek', .066, -.064, (.044, .025, .008), M_STEEL, tilt=8)
pb('pistolet_muszka', .245, .077, (.012, .006, .008), M_STEEL, bevel=.001); pb('pistolet_szczerbinka', .045, .077, (.010, .018, .008), M_STEEL, bevel=.001)
L0 = W+H*.262+fwd*.060+out*PO; mk('pistolet_lufa', *grid(tube([L0-H*.02, L0], [(.0085, .0085)]*2, 10, up=fwd), True, True), M_BOOT, wr)
kb = [W+H*h+fwd*t+out*PO for h, t in ((.098, .030), (.104, .008), (.125, .004), (.142, .012), (.146, .030))]; mk('pistolet_kablak', *grid(tube(kb, [(.004, .004)]*5, 6, up=out), True, True), M_STEEL, wr)
wh = rigid({'Hand.R': 1})
for f in range(1, 4):   # trzy palce wokol chwytu
    t = .030-.020*f; q = [(.088, .004), (.113, -.012), (.110, -.044), (.084, -.056), (.066, -.050)]
    mk('zacisk_R%d' % f, *grid(tube([W+H*h+fwd*(t-.006)+out*o for h, o in q], [(.0115, .0115)]*4+[(.006, .006)], 8, up=fwd), True, True), M_GLOV, wh, sub=1)
mk('zacisk_R0', *grid(tube([W+H*h+fwd*t+out*o for h, t, o in ((.086, .024, .004), (.112, .024, -.008), (.128, .020, -.018), (.134, .018, -.034))], [(.0115, .0115)]*3+[(.006, .006)], 8, up=fwd), True, True), M_GLOV, wh, sub=1)

# glowa tylko do sprite'ow upadku: w oryginale jest tam wrysowana na stale (skora = rampa 2, wlosy = rampa 5)
M_HAIR = mat('ow_hair', (0, 200, 196), .7); wg = rigid({'Head': 1}); GL = [(1.505, .045, .055, .0), (1.54, .052, .070, -.018), (1.575, .066, .088, -.018), (1.62, .076, .098, -.012), (1.67, .079, .102, -.004), (1.72, .070, .090, .002), (1.755, .045, .058, .004), (1.768, .015, .02, .004)]
gr = lambda e, a, b: [[V(((x+e)*sin(2*pi*j/18), c-(y+e)*cos(2*pi*j/18), z+e*(z > 1.7))) for j in range(18)] for z, x, y, c in GL[a:b]]
mk('glowa_twarz', *grid(gr(0, 0, 8), True, True), M_SKIN, wg, sub=1); mk('glowa_nos', *grid(tube([V((0, -.106, 1.665)), V((0, -.128, 1.628)), V((0, -.108, 1.618))], [(.010, .010), (.014, .012), (.010, .008)], 8, up=V((0, 0, 1))), True, True), M_SKIN, wg)
hr = [[V((q.x, q.y, q.z)) if q.y > -.045 or q.z > 1.70 else V((q.x*.9, q.y*.88, q.z)) for q in r] for r in gr(.007, 2, 8)]; mk('glowa_wlosy', *grid(hr, True, True), M_HAIR, wg, sub=1)

# nogi: bryczesy z lampasem, buty
HIP, KNEE, ANK = V((.092, .0, .915)), V((.098, -.012, .500)), V((.100, .012, .095))
for s, S in ((1, 'L'), (-1, 'R')):
    m = lambda v: V((s*v.x, v.y, v.z))
    def wl(p, S=S):
        k = 1-ss(.44, .56, p.z); h = ss(.86, 1.0, p.z)*.8; return {'Hip': h, 'UpperLeg.'+S: (1-h)*(1-k), 'LowerLeg.'+S: k}
    LEG = [(1.02, .075, .0, .078, .108), (.94, .088, .0, .090, .112), (.86, .098, .0, .092, .102), (.76, .106, -.002, .094, .094), (.66, .106, -.004, .086, .084), (.58, .101, -.008, .070, .072), (.50, .098, -.010, .058, .061), (.44, .098, -.006, .050, .053), (.40, .098, -.004, .046, .049)]
    mk('bryczesy_'+S, *grid([[m(V((cx+a*sin(2*pi*j/18), cy-b*cos(2*pi*j/18), z))) for j in range(18)] for z, cx, cy, a, b in LEG], True, True), M_BREE, wl, sub=1)
    LT = bvh([bpy.data.objects['bryczesy_'+S]]); rows = []
    for i in range(20):
        z = .95-.51*i/19; r = []
        for y in (-.013, 0, .013): h = LT.ray_cast(V((s*.5, y, z)), V((-s, 0, 0))); r.append(h[0]+V((s*.003, 0, 0)))
        rows.append(r)
    vs, fs = grid(rows); mk('lampas_'+S, vs, fs if s < 0 else [f[::-1] for f in fs], M_SIDE, wl, solid=.003, offs=0)
    wb = lambda p, S=S: (lambda f: {'LowerLeg.'+S: 1-f, 'Foot.'+S: f})(1-ss(.07, .14, p.z)) if p.y > -.075 else {'Foot.'+S: 1-ss(.10, .135, -p.y), 'Toe.'+S: ss(.10, .135, -p.y)}
    SH = [(.462, .058, .064, -.006), (.472, .061, .067, -.006), (.455, .0635, .069, -.005), (.40, .062, .069, .0), (.33, .059, .068, .006), (.26, .053, .060, .010), (.19, .046, .052, .013), (.13, .044, .053, .012), (.09, .044, .058, .008), (.05, .043, .060, .004), (.025, .043, .060, .004)]
    mk('but_cholewa_'+S, *grid([[m(V((.099+a*sin(2*pi*j/18), cy-b*cos(2*pi*j/18), z))) for j in range(18)] for z, a, b, cy in SH], True, True), M_BOOT, lambda p, S=S: (lambda f: {'LowerLeg.'+S: 1-f, 'Foot.'+S: f})(1-ss(.07, .14, p.z)), sub=1)
    FT = [(.070, .020, .040, .062), (.055, .036, .072, .058), (.01, .043, .110, .058), (-.04, .044, .108, .057), (-.085, .047, .080, .046), (-.125, .049, .064, .040), (-.165, .044, .055, .036), (-.195, .030, .046, .032), (-.208, .012, .036, .028)]
    rows = []
    for y, a, top, mid in FT:
        cx = .100+.02*ss(.02, .2, -y); r = []
        for j in range(16):
            c, q = cos(2*pi*j/16), sin(2*pi*j/16); zt = (top+.022)/2; r.append(m(V((cx+a*math.copysign(abs(q)**.8, q), y, max(.018, zt+(top-zt)*c)))))
        rows.append(r)
    mk('but_stopa_'+S, *grid(rows, True, True), M_BOOT, wb, sub=1)
    out = [(.074, .020), (.055, .038), (.01, .044), (-.04, .040), (-.085, .049), (-.125, .052), (-.165, .047), (-.198, .032), (-.212, .012)]
    ring = [V((.100+.02*ss(.02, .2, -y)+a-.004, y, 0)) for y, a in out]+[V((.100+.02*ss(.02, .2, -y)-a+.004, y, 0)) for y, a in out[::-1]]
    mk('podeszwa_'+S, *grid([[m(V((p.x, p.y, z if not (z == 0 and -.075 < p.y < -.0) else .008))) for p in ring] for z in (0, .022)], True, True), M_SOLE, wb, bevel=.002)
mk('miednica', *grid([[V((x, y+.0, z)) for x, y in (se(a, b, 2*pi*j/20) for j in range(20))] for z, a, b in ((.83, .06, .07), (.87, .13, .105), (.95, .155, .115), (1.04, .150, .115))], True, True), M_BREE, rigid({'Hip': 1}), sub=1)

# ---------- szkielet ----------
ar = bpy.data.armatures.new('Szkielet'); AO = bpy.data.objects.new('Oficer_Szkielet', ar); COL.objects.link(AO); bpy.context.view_layer.objects.active = AO
bpy.ops.object.mode_set(mode='EDIT')
def bone(n, h, t, par=None, z=(0, 1, 0), con=False):
    b = ar.edit_bones.new(n); b.head, b.tail = h, t; b.align_roll(V(z)); b.use_deform = n != 'Root'
    if par: b.parent = ar.edit_bones[par]; b.use_connect = con
UP = (0, -1, 0)
bone('Root', (0, .25, 0), (0, 0, 0), z=(0, 0, 1)); bone('Hip', (0, 0, .96), (0, 0, 1.08), 'Root', UP); bone('Spine', (0, 0, 1.08), (0, 0, 1.22), 'Hip', UP, True)
bone('Chest', (0, 0, 1.22), (0, .008, 1.46), 'Spine', UP, True); bone('Neck', (0, .008, 1.46), (0, .003, 1.53), 'Chest', UP, True); bone('Head', (0, .003, 1.53), (0, .003, 1.74), 'Neck', UP, True)
for s, S in ((1, 'L'), (-1, 'R')):
    m = lambda v: V((s*v[0], v[1], v[2])); A, E, W = ARM[S]
    bone('Shoulder.'+S, m((.03, .0, 1.43)), A, 'Chest', UP); bone('UpperArm.'+S, A, E, 'Shoulder.'+S); bone('LowerArm.'+S, E, W, 'UpperArm.'+S, con=True); bone('Hand.'+S, W, W+(W-E).normalized()*.16, 'LowerArm.'+S, con=True)
    bone('UpperLeg.'+S, m(HIP), m(KNEE), 'Hip'); bone('LowerLeg.'+S, m(KNEE), m(ANK), 'UpperLeg.'+S, con=True); bone('Foot.'+S, m(ANK), m((.112, -.115, .03)), 'LowerLeg.'+S, (0, 0, -1), True); bone('Toe.'+S, m((.112, -.115, .03)), m((.118, -.20, .025)), 'Foot.'+S, (0, 0, -1), True)
    for F, y in (('F', -1), ('B', 1)):
        bone('Skirt%s1.%s' % (F, S), m((.09, y*.10, 1.02)), m((.105, y*.165, .72)), 'Hip'); bone('Skirt%s2.%s' % (F, S), m((.105, y*.165, .72)), m((.115, y*.205, .455)), 'Skirt%s1.%s' % (F, S), con=True)
ar.edit_bones.new('Bron'); b = ar.edit_bones['Bron']; b.head, b.tail = ARM['R'][2], ARM['R'][2]+H*.2; b.align_roll(-fwd); b.parent = ar.edit_bones['Hand.R']
bpy.ops.object.mode_set(mode='OBJECT')
for o in OBJ: o.parent = AO; m = o.modifiers.new('Armature', 'ARMATURE'); m.object = AO
for pb in AO.pose.bones: pb.rotation_mode = 'XYZ'
for k, v in dict(bron=1., glowa=0., lezy=0., sf=0., sb=0.).items(): AO[k] = v      # sterowanie: pistolet w dloni, glowa upadku, lezenie, dopychanie pol plaszcza
def pvar(d, name, prop): q = d.variables.new(); q.name = name; q.type = 'SINGLE_PROP'; q.targets[0].id = AO; q.targets[0].data_path = '["%s"]' % prop
def drv(bn, expr, S, ax=0):
    d = AO.pose.bones[bn].driver_add('rotation_euler', ax).driver; d.type = 'SCRIPTED'
    for v, b, c in (('a', 'UpperLeg.'+S, 'ROT_X'), ('k', 'LowerLeg.'+S, 'ROT_X'), ('z', 'UpperLeg.'+S, 'ROT_Z')):
        if v in expr: q = d.variables.new(); q.name = v; q.type = 'TRANSFORMS'; t = q.targets[0]; t.id = AO; t.bone_target = b; t.transform_type = c; t.transform_space = 'LOCAL_SPACE'; t.rotation_mode = 'XYZ'
    for v, p in (('p', 'lezy'), ('F', 'sf'), ('B', 'sb')):
        if v in expr: pvar(d, v, p)
    d.expression = expr
for S in 'LR':   # poly plaszcza ida za udem i lydka (proste wyrazenia, dzialaja bez autoexec)
    drv('SkirtF1.'+S, 'min(0,a)*0.65+min(0,a+0.7)*0.45+max(0,a)*0.25+F', S)
    drv('SkirtF2.'+S, '(min(0.35,max(0,-a)*0.35+max(0,k)*0.10)+max(0,-a-0.7)*0.25)*(1-p)', S)
    drv('SkirtB1.'+S, 'max(0,a)*0.65+min(0,a)*0.25+max(0,a+k)*0.08*(1-p)+B', S)
    drv('SkirtB2.'+S, 'max(0,a+k-0.15)*0.30*(1-p)', S)
    for q in 'FB': drv('Skirt%s1.%s' % (q, S), 'z*0.85', S, 2)
def show(names, prop, on):
    for o in OBJ:
        if o.name.startswith(names):
            for at in ('hide_render', 'hide_viewport'): d = o.driver_add(at).driver; d.type = 'SCRIPTED'; pvar(d, 'v', prop); d.expression = 'v<0.5' if on else 'v>0.5'
show(('pistolet', 'zacisk_R', 'kabura_wnetrze', 'kabura_klapa_otwarta'), 'bron', True); show(('glowa_',), 'glowa', True); show(('palec_R', 'kabura_zatrzask'), 'bron', False)
for o in OBJ:
    if o.name == 'kabura_klapa':
        for at in ('hide_render', 'hide_viewport'): d = o.driver_add(at).driver; pvar(d, 'v', 'bron'); d.expression = 'v>0.5'
# ziemia: nic nie schodzi ponizej z=0 (tkanina uklada sie na gruncie); S=1 rzutuje postac na ziemie jako cien
ng = bpy.data.node_groups.new('Ziemia', 'GeometryNodeTree'); ng.is_modifier = True
for io in ('INPUT', 'OUTPUT'): ng.interface.new_socket('Geometry', in_out=io, socket_type='NodeSocketGeometry')
N = ng.nodes; LK = ng.links.new
def nm(op, a, b=None, c=None):
    n = N.new('ShaderNodeMath'); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: LK(v, n.inputs[i])
    return n.outputs[0]
def val(n, v): q = N.new('ShaderNodeValue'); q.name = n; q.outputs[0].default_value = v; return q.outputs[0]
gi, go, sp, ps, sx, cx = [N.new(t) for t in ('NodeGroupInput', 'NodeGroupOutput', 'GeometryNodeSetPosition', 'GeometryNodeInputPosition', 'ShaderNodeSeparateXYZ', 'ShaderNodeCombineXYZ')]
LK(ps.outputs[0], sx.inputs[0]); X, Y, Z = sx.outputs; h = .02; low = nm('MULTIPLY', nm('EXPONENT', nm('DIVIDE', nm('SUBTRACT', Z, h), h)), h); lt = nm('LESS_THAN', Z, h)
z2 = nm('ADD', nm('MULTIPLY', lt, low), nm('MULTIPLY', nm('SUBTRACT', 1., lt), Z)); VS, VX, VY = val('S', 0.), val('AX', 0.), val('AY', 0.); zs = nm('MULTIPLY', z2, VS)
LK(nm('MULTIPLY_ADD', zs, VX, X), cx.inputs[0]); LK(nm('MULTIPLY_ADD', zs, VY, Y), cx.inputs[1]); LK(nm('SUBTRACT', z2, zs), cx.inputs[2])
LK(gi.outputs[0], sp.inputs['Geometry']); LK(cx.outputs[0], sp.inputs['Position']); LK(sp.outputs[0], go.inputs[0])
for o in OBJ: o.modifiers.new('Ziemia', 'NODES').node_group = ng
# punkt zaczepienia glowy: 59 jednostek gry nad ziemia = 1.50 m
HA = bpy.data.objects.new('HEAD_ANCHOR', None); COL.objects.link(HA); HA.empty_display_size = .05; HA.parent = AO; HA.parent_type = 'BONE'; HA.parent_bone = 'Neck'
bpy.context.view_layer.update(); HA.matrix_world = Matrix.Translation((0, .0, 1.50))

if os.environ.get('OF_PLEC') == 'K': exec(compile(open(os.path.join(HERE, 'kobieta.py'), encoding='utf8').read(), 'kobieta.py', 'exec'))
if os.environ.get('OF_GLADKI') != '1': exec(compile(open(os.path.join(HERE, 'faldy.py'), encoding='utf8').read(), 'faldy.py', 'exec'))      # pomiety material; OF_GLADKI=1 = wersja gladka
exec(compile(open(os.path.join(HERE, 'animacje.py'), encoding='utf8').read(), 'animacje.py', 'exec'))
AO['opis'] = 'Oficer SSMod. Akcje: Gra_86 (klatki 1-86 = klatki gry 0-85), Upadek_12, Chod_16. ow_side = kolor strony, ow_skin = skora.'
AO.show_in_front = True; ar.display_type = 'STICK'
AO.animation_data.action = bpy.data.actions['Gra_86']; SC.frame_set(1)
print('OBIEKTY', len(OBJ), 'WIERZCHOLKI', sum(len(o.data.vertices) for o in OBJ), 'TROJKATY', sum(len(p.vertices)-2 for o in OBJ for p in o.data.polygons))
bad = [(o.name, sum(1 for v in o.data.vertices if not v.groups)) for o in OBJ]; print('BEZ WAG', [b for b in bad if b[1]])
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('OF_OUT', os.path.join(HERE, '../../../../Vehicles/BLENDER/oficer/oficer.blend')), compress=True)
