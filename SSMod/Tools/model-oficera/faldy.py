# Pomiety material: faldy, szwy i ziarno liczone z polozenia spoczynkowego (atrybuty wierzcholkow), wiec nie plywaja w animacji.
# Wywolywane z zbuduj_oficera.py. fa = wspolrzedne szumu faldy, fz = (sila faldy, szew/krawedz, 0), fr = polozenie spoczynkowe.
import bpy, math
from mathutils import Vector as V
_ao = AO
def _seg(p, a, b): d = b-a; t = max(0, min(1, (p-a).dot(d)/d.length_squared)); return t, (p-(a+d*t))
def _bump(x, c, w): return math.exp(-((x-c)/w)**2)
def _arm(p, S):
    ua, la = _ao.data.bones['UpperArm.'+S], _ao.data.bones['LowerArm.'+S]; L = ua.length; t1, r1 = _seg(p, ua.head_local, ua.tail_local); t2, r2 = _seg(p, la.head_local, la.tail_local)
    al, r = (t1*L, r1) if r1.length <= r2.length else (L+t2*la.length, r2); u = r.normalized() if r.length > 1e-6 else V((0, 0, 0)); k = al/(L+la.length)
    return V((u.x*.75, u.y*.75, (al+.022*u.y+.012*u.x)/.036)), .55+.75*_bump(al, L, .09)+.45*_bump(al, .06, .07)+.35*_bump(k, .93, .08), .0
def _pole(n, p):
    x, y, z = p; sg = 1 if x > 0 else -1
    if n.startswith(('rekaw', 'mankiet')): return _arm(p, 'L' if x > 0 else 'R')
    if n.startswith('plaszcz_pola'):
        h = max(0, min(1, (1.0-z)/.55)); sz = max(_bump(z, SKZ, .022), .8*_bump(abs(x), 0, .012)*(y > 0), .7*_bump(y, .02, .012)); return V((x/.052, y/.052, z/.26+.5*x)), .65+.55*h, sz
    if n.startswith('plaszcz_tors'):
        w = _bump(z, 1.09, .07); return V((x/.06, y/.07, (z-.75*abs(x))/.050)), .6+.55*w+.5*_bump(abs(x), .19, .06)*_bump(z, 1.30, .10), max(.7*_bump(abs(x), .0, .010)*(y > 0), .6*_bump(y, .0, .012)*(abs(x) > .1))
    if n.startswith('bryczesy'): return V((x/.07, y/.07, z/.045)), 1., 0.
    if n.startswith('but'): return V((x/.09, y/.09, (z+.2*y)/.032)), .35+.9*_bump(z, .16, .07)+.3*_bump(z, .36, .06), 0.
    return V((x/.05, y/.05, z/.05)), .7, 0.
_sk = [o for o in bpy.data.objects if o.name.startswith('plaszcz_pola')]; SKZ = min((o.matrix_world@v.co).z for o in _sk for v in o.data.vertices)
_MT = {'of_plaszcz': 1., 'of_kolnierz': .7, 'of_bryczesy': .9, 'of_buty': .9, 'of_bluza': .6, 'of_skora_pasy': .5, 'of_skora_kabura': .5}
for o in bpy.data.objects:
    if o.type != 'MESH' or not any(m and m.name in _MT for m in o.data.materials): continue
    me = o.data; at = [me.attributes.new(k, 'FLOAT_VECTOR', 'POINT') for k in ('fa', 'fz', 'fr')]
    for v in me.vertices:
        p = o.matrix_world@v.co; f, a, z = _pole(o.name, p); at[0].data[v.index].vector = f; at[1].data[v.index].vector = (a, z, 0); at[2].data[v.index].vector = p
KF, KZ, KS = float(os.environ.get('KF', 1.2)), float(os.environ.get('KZ', .5)), float(os.environ.get('KS', .5))      # sila fald, sila ziarna, gestosc fald
for name, k in _MT.items():
    m = bpy.data.materials[name]; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']; c = m.diffuse_color[:3]
    for q in list(N):
        if q.type not in ('BSDF_PRINCIPLED', 'OUTPUT_MATERIAL'): N.remove(q)
    def nd(t, **kw):
        q = N.new('ShaderNode'+t)
        for i, v in kw.items(): setattr(q, i, v)
        return q
    def ma(op, a, b_=None, c_=None):
        q = nd('Math', operation=op)
        for i, v in enumerate((a, b_, c_)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: L.new(v, q.inputs[i])
        return q.outputs[0]
    A = {i: nd('Attribute', attribute_name=i) for i in ('fa', 'fz', 'fr')}; sp = nd('SeparateXYZ'); L.new(A['fz'].outputs['Vector'], sp.inputs[0])
    def noise(vec, sc, det, dis): q = nd('TexNoise'); L.new(A[vec].outputs['Vector'], q.inputs['Vector']); q.inputs['Scale'].default_value = sc; q.inputs['Detail'].default_value = det; q.inputs['Distortion'].default_value = dis; return q.outputs['Fac'] if 'Fac' in q.outputs else q.outputs[0]
    n1 = noise('fa', KS, 1.2, .5); rid = ma('SUBTRACT', 1., ma('MULTIPLY', ma('ABSOLUTE', ma('SUBTRACT', n1, .5)), 7.)); n2 = noise('fr', 9., 2., 1.); n3 = noise('fr', 34., 1., 0.)
    # h ok. -1..1: szeroka falda + ostry zalom + zagniecenia
    h = ma('ADD', ma('MULTIPLY', ma('SUBTRACT', n1, .5), 4.2), ma('MULTIPLY', ma('SUBTRACT', n2, .5), 1.6)); h = ma('MULTIPLY', h, ma('MULTIPLY', sp.outputs[0], k*KF)); crease = ma('MULTIPLY', ma('MAXIMUM', rid, 0.), ma('MULTIPLY', sp.outputs[0], .22*k*KF))
    t = ma('ADD', ma('SUBTRACT', ma('MULTIPLY', h, .42), crease), ma('MULTIPLY', ma('SUBTRACT', n3, .5), 1.5*KZ)); t = ma('SUBTRACT', t, ma('MULTIPLY', sp.outputs[1], .55)); f = ma('MINIMUM', ma('MAXIMUM', ma('POWER', 2.2, t), .30), 1.95)
    # odcien: raz bardziej zielony, raz brunatny
    mix = nd('Mix', data_type='RGBA'); mix.inputs['Factor'].default_value = .5; L.new(noise('fr', 21., 1., 0.), mix.inputs['Factor']); g = .08 if name in ('of_plaszcz', 'of_kolnierz') else .06
    mix.inputs[6].default_value = (c[0]*(1+g), c[1]*(1-g*.35), c[2]*(1-g), 1); mix.inputs[7].default_value = (c[0]*(1-g), c[1]*(1+g*.5), c[2]*(1-g*.4), 1)
    vm = nd('VectorMath', operation='SCALE'); L.new(mix.outputs[2], vm.inputs[0]); L.new(f, vm.inputs['Scale']); L.new(vm.outputs[0], b.inputs['Base Color'])
    u = nd('Bump'); u.inputs['Strength'].default_value = 1.; u.inputs['Distance'].default_value = .016*k*KF; L.new(h, u.inputs['Height']); L.new(u.outputs['Normal'], b.inputs['Normal'])
