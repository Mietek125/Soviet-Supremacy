"""Etapy budowy i uszkodzenia dla dowolnego modelu: ciecie i dziury liczy material, wiec siatki modelu zostaja nietkniete."""
from scena import *; import random
CIECIE = {'B1': .16, 'B2': .5, 'B3': .8}
def etap(SC, root, et, op):
    R = obrot(op['ob']); ciosy = [(R @ V(c[:3]), c[3]) for c in op.get(et, ())]; h = op['h']; tnij = h*(op.get('b3', .8) if et == 'B3' else CIECIE[et]) if et in CIECIE else (op['tnij'] if et == 'M3' else None); rnd = random.Random(op['nr'])
    bryly = [o for o in SC.objects if o.type == 'MESH']; pts = [o.matrix_world @ v.co for o in bryly for v in o.data.vertices]
    if et[0] == 'B':          # rusztowanie po obrysie
        from mathutils.geometry import convex_hull_2d
        q = [V((p.x, p.y)) for p in pts if p.z < h*.7]; hu = [q[i]*(1.0 if os.environ.get('BUD') == 'hangar' else 1.04) for i in convex_hull_2d(q)]; m = material('bez_rusztowanie', C(176, 150, 96), .3, .4); top = min(tnij+12, h*.95); sl = []
        for i in range(len(hu)):
            a, b = hu[i], hu[(i+1) % len(hu)]
            if not sl or (a-sl[-1]).length > 12: sl.append(a)
            for k in range(1, int((b-a).length/20)+1): c = a.lerp(b, k/(int((b-a).length/20)+1)); sl.append(c)
        for i, a in enumerate(sl):
            b = sl[(i+1) % len(sl)]; pret('bez_slup%d' % i, (*a, 0), (*a, top), .8, m, 6)
            for z in np.arange(12, top, 16): pret('bez_por%d_%d' % (i, z), (*a, z), (*b, z), .55, m, 6)
            if i % 2 == 0: pret('bez_uko%d' % i, (*a, 0), (*b, min(top, 28)), .45, m, 6)
    if et in ('M2', 'M3'):    # gruz pod dziurami
        m = [material('bez_gruz%d' % i, C(*k), .4, .3) for i, k in enumerate(((52, 50, 50), (92, 92, 94), (24, 22, 22)))]
        for c, r in ciosy:
            for i in range(4 if et == 'M2' else 9):
                w = math.atan2(c.y, c.x)+rnd.uniform(-.7, .7); d = V((c.x, c.y)).length+rnd.uniform(-4, 9); s = [rnd.uniform(1, 4.6) for _ in 'xyz']; s[2] *= .5
                klocek('bez_gruz', -s[0], s[0], -s[1], s[1], -s[2], s[2], rnd.choice(m), M.Translation((d*math.cos(w), d*math.sin(w), s[2]+.6)) @ M.Rotation(rnd.uniform(0, 3), 4, 'Z') @ M.Rotation(rnd.uniform(-.5, .5), 4, 'X'))
    for m in bpy.data.materials:
        if m.name.startswith('bez_') or not m.use_nodes or not (ciosy or tnij): continue
        t = m.node_tree; N = t.nodes; L = t.links; bs = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); tc.object = root; p = tc.outputs['Object']
        def mat(op_, a, b=None):
            q = N.new('ShaderNodeMath'); q.operation = op_
            for i, x in enumerate((a, b)):
                if x is None: continue
                if isinstance(x, (int, float)): q.inputs[i].default_value = x
                else: L.new(x, q.inputs[i])
            return q.outputs[0]
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .16; n.inputs['Detail'].default_value = 5; L.new(p, n.inputs['Vector']); sz = mat('SUBTRACT', n.outputs[0], .5); D = None
        for c, r in ciosy: v = N.new('ShaderNodeVectorMath'); v.operation = 'DISTANCE'; L.new(p, v.inputs[0]); v.inputs[1].default_value = c; d = mat('SUBTRACT', v.outputs['Value'], r); D = d if D is None else mat('MINIMUM', D, d)
        if D is not None: D = mat('ADD', D, mat('MULTIPLY', sz, 16.)); sad = N.new('ShaderNodeMapRange'); sad.inputs[1].default_value = 0; sad.inputs[2].default_value = 11 if et == 'M2' else 20; sad.inputs[3].default_value = .12; sad.inputs[4].default_value = 1; L.new(D, sad.inputs[0]); sadza = sad.outputs[0]
        if tnij: s = N.new('ShaderNodeSeparateXYZ'); L.new(p, s.inputs[0]); d = mat('ADD', mat('SUBTRACT', tnij, s.outputs['Z']), mat('MULTIPLY', sz, 14. if et[0] == 'B' else 24.)); D = d if D is None else mat('MINIMUM', D, d)
        if ciosy:
            k = bs.inputs['Base Color'].links[0].from_socket; vm = N.new('ShaderNodeVectorMath'); vm.operation = 'SCALE'; L.new(k, vm.inputs[0]); L.new(sadza if et == 'M2' else mat('MULTIPLY', sadza, .86), vm.inputs['Scale']); L.new(vm.outputs[0], bs.inputs['Base Color'])
        g = N.new('ShaderNodeNewGeometry'); w = N.new('ShaderNodeBsdfDiffuse'); w.inputs[0].default_value = C(46, 41, 38) if et[0] == 'M' else C(48, 48, 52); mb = N.new('ShaderNodeMixShader'); L.new(g.outputs['Backfacing'], mb.inputs[0]); L.new(bs.outputs[0], mb.inputs[1]); L.new(w.outputs[0], mb.inputs[2])
        jest = mat('GREATER_THAN', D, 0.); jest.node.name = 'JEST'; tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); mx.name = 'WYTNIJ'; L.new(jest, mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(mb.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], next(q for q in N if q.type == 'OUTPUT_MATERIAL').inputs['Surface'])
def ksztalt(SC, plik):        # heksy zajete przez budynek w kierunku 0: (dx, dwiersz), srodek heksu x = 28(dx - dw/2), y = -24,25 dw
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); o = []
    for dw in range(-6, 7):
        for dx in range(-7, 8):
            X, Y = 28*(dx-dw/2), -28*3**.5/2*dw
            if math.hypot(X, Y) > 130: continue
            q = [(i*3., j*3.) for i in range(-4, 5) for j in range(-4, 5) if math.hypot(i, j) <= 4.3]; n = sum(1 for i, j in q if (lambda r: r[0] and r[1].z > 1.2)(SC.ray_cast(dg, V((X+i, Y+j, 400)), V((0, 0, -1))))); o.append((n/len(q), dx, dw))
    open(plik, 'w').write('\n'.join('%.2f %d %d' % x for x in o if x[0] > 0))
