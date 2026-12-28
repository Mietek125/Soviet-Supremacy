# ziemia: nic nie schodzi ponizej z=0; S=1 rzutuje postac na ziemie jako cien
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
LK(ps.outputs[0], sx.inputs[0]); X, Y, Z = sx.outputs; h = .02; low = nm('MULTIPLY', nm('EXPONENT', nm('MINIMUM', nm('DIVIDE', nm('SUBTRACT', Z, h), h), 0.)), h); lt = nm('LESS_THAN', Z, h)
z2 = nm('ADD', nm('MULTIPLY', lt, low), nm('MULTIPLY', nm('SUBTRACT', 1., lt), Z)); VS, VX, VY = val('S', 0.), val('AX', 0.), val('AY', 0.); zs = nm('MULTIPLY', z2, VS)
LK(nm('MULTIPLY_ADD', zs, VX, X), cx.inputs[0]); LK(nm('MULTIPLY_ADD', zs, VY, Y), cx.inputs[1]); LK(nm('SUBTRACT', z2, zs), cx.inputs[2])
LK(gi.outputs[0], sp.inputs['Geometry']); LK(cx.outputs[0], sp.inputs['Position']); LK(sp.outputs[0], go.inputs[0])
for o in OBJ: o.modifiers.new('Ziemia', 'NODES').node_group = ng
