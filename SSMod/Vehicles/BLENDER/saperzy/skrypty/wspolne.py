"""Wspolne narzedzia modelarskie (z modelu oficera): materialy, siatki, rzutowanie latek na cialo."""
import bpy, bmesh, math, os
from math import sin, cos, pi, radians, degrees, sqrt, atan2, acos
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__))
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene
COL = bpy.data.collections.new('Postac'); SC.collection.children.link(COL)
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
def ss(a, b, x):
    t = max(0., min(1., (x-a)/(b-a))) if a != b else float(x > a); return t*t*(3-2*t)
def w_torso(p):
    s = ss(1.05, 1.17, p.z); c = ss(1.17, 1.31, p.z); w = {'Hip': 1-s, 'Spine': s*(1-c), 'Chest': s*c}
    k = ss(.10, .22, abs(p.x))*ss(1.30, 1.42, p.z)*.75
    if k > 0:
        w = {a: b*(1-k) for a, b in w.items()}; w['Shoulder.'+('L' if p.x > 0 else 'R')] = k
    return w
def rigid(w): return lambda p: w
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
def bvh(obs):
    vs, fs = [], []
    for o in obs:
        b = len(vs); vs += [v.co.copy() for v in o.data.vertices]; fs += [tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs, fs)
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
def around(pts, n=9):
    out = []
    for a, b in zip(pts, pts[1:]): out += [a.lerp(b, k/n) for k in range(n)]
    return out+[pts[-1]]
