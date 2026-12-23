# Material z faldami, plamami kamuflazu i ziarnem, liczony z polozenia spoczynkowego (atrybut fr), wiec nie plywa w animacji.
def _bump(x, c, w): return math.exp(-((x-c)/w)**2)
for o in OBJ:
    if not any(m_ and m_.name in TK for m_ in o.data.materials): continue
    me = o.data; at = [me.attributes.new(k, 'FLOAT_VECTOR', 'POINT') for k in ('fa', 'fz', 'fr')]
    for v in me.vertices:
        p = v.co; z = p.z; n = o.name; a = .8
        if n.startswith('spodnie'): a = .75+.8*_bump(z, .50, .09)+.7*_bump(z, .30, .06)+.5*_bump(z, .93, .06); f = (p.x/.065, p.y/.065, z/.042)
        elif n.startswith('rekaw'): a = .7+.6*_bump(z, 1.13, .07)+.4*_bump(z, 1.36, .05); f = (p.x/.065, p.y/.055, (z+.3*abs(p.x))/.040)
        elif n == 'tors': a = .6+.8*_bump(z, 1.10, .06)+.4*_bump(abs(p.x), .16, .05)*_bump(z, 1.32, .09); f = (p.x/.060, p.y/.070, (z-.6*abs(p.x))/.050)
        else: f = (p.x/.05, p.y/.05, z/.05)
        at[0].data[v.index].vector = f; at[1].data[v.index].vector = (a, 0, 0); at[2].data[v.index].vector = p
for name, (pl, k) in TK.items():
    m_ = bpy.data.materials[name]; nt = m_.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']; c = m_.diffuse_color[:3]
    def nd(t, **kw):
        q = N.new('ShaderNode'+t)
        for i, v in kw.items(): setattr(q, i, v)
        return q
    def ma(op, *a):
        q = nd('Math', operation=op)
        for i, v in enumerate(a):
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: L.new(v, q.inputs[i])
        return q.outputs[0]
    AT = {i: nd('Attribute', attribute_name=i) for i in ('fa', 'fz', 'fr')}; sp = nd('SeparateXYZ'); L.new(AT['fz'].outputs['Vector'], sp.inputs[0]); F = sp.outputs[0]
    def noise(vec, sc, det=1., dis=0.): q = nd('TexNoise'); L.new(AT[vec].outputs['Vector'], q.inputs['Vector']); q.inputs['Scale'].default_value = sc; q.inputs['Detail'].default_value = det; q.inputs['Distortion'].default_value = dis; return q.outputs[0]
    n1 = noise('fa', .5, 1.2, .5); rid = ma('MAXIMUM', ma('SUBTRACT', 1., ma('MULTIPLY', ma('ABSOLUTE', ma('SUBTRACT', n1, .5)), 7.)), 0.); n2 = noise('fr', 9., 2., 1.); n3 = noise('fr', 34.)
    h = ma('MULTIPLY', ma('ADD', ma('MULTIPLY', ma('SUBTRACT', n1, .5), 4.2), ma('MULTIPLY', ma('SUBTRACT', n2, .5), 1.6)), ma('MULTIPLY', F, k)); t = ma('SUBTRACT', ma('MULTIPLY', h, .42), ma('MULTIPLY', rid, ma('MULTIPLY', F, .24*k)))
    t = ma('ADD', t, ma('MULTIPLY', ma('SUBTRACT', n3, .5), .35)); f = ma('MINIMUM', ma('MAXIMUM', ma('POWER', 2.1, t), .32), 1.9)
    if pl:      # plamy kamuflazu: ciemne i jasne
        r = nd('ValToRGB'); r.color_ramp.elements[0].position = .40; r.color_ramp.elements[0].color = (*lin(pl[0]), 1); r.color_ramp.elements[1].position = .62; r.color_ramp.elements[1].color = (*lin(pl[1]), 1)
        for ps, co in ((.45, c), (.57, c)): e = r.color_ramp.elements.new(ps); e.color = (*co, 1)
        L.new(noise('fr', 13., 1., .6), r.inputs[0]); col = r.outputs[0]
    else: q = nd('RGB'); q.outputs[0].default_value = (*c, 1); col = q.outputs[0]
    vm = nd('VectorMath', operation='SCALE'); L.new(col, vm.inputs[0]); L.new(f, vm.inputs['Scale']); L.new(vm.outputs[0], b.inputs['Base Color'])
    u = nd('Bump'); u.inputs['Strength'].default_value = 1.; u.inputs['Distance'].default_value = .014*k; L.new(h, u.inputs['Height']); L.new(u.outputs['Normal'], b.inputs['Normal'])
