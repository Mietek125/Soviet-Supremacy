# Sylwetka kobieca: przeksztalca gotowa siatke i kosci ramion oficera. Wywolywane z zbuduj_oficera.py przy OF_PLEC=K (przed faldy.py i animacje.py).
import bpy, math
from mathutils import Vector as V
def _g(x, c, w): return math.exp(-((x-c)/w)**2)
def _l(tab, z):
    if z <= tab[0][0]: return tab[0][1:]
    for p, q in zip(tab, tab[1:]):
        if z <= q[0]: t = (z-p[0])/(q[0]-p[0]); return [a+(b-a)*t for a, b in zip(p[1:], q[1:])]
    return tab[-1][1:]
#        z     szer.  glebokosc
PROF = [(.0, 1., 1.), (.45, .97, .99), (.80, 1.0, 1.0), (.95, .97, .97), (1.03, .84, .85), (1.09, .74, .79), (1.15, .77, .82), (1.24, .87, .92), (1.32, .86, .93), (1.42, .84, .92), (1.47, .90, .94), (1.52, .94, .95), (2., 1., 1.)]
SH = .034           # ramiona do srodka [m]
def _cialo(p):
    a, b = _l(PROF, p.z); q = V((p.x*a, p.y*b, p.z)); f = max(0, min(1, (-p.y-.02)/.07)); q.y -= .040*f*sum(_g(p.x, s*.078, .058) for s in (1, -1))*_g(p.z, 1.285, .062); return q
def _os(p, a, b, k): d = b-a; t = (p-a).dot(d)/d.length_squared; c = a+d*t; return c+(p-c)*k
_B = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in ar.bones}
for o in OBJ:
    if o.name.startswith('glowa_'): continue
    gn = {g.index: g.name for g in o.vertex_groups}
    for v in o.data.vertices:
        w = {gn[g.group]: g.weight for g in v.groups}; t = sum(w.values()) or 1; p = v.co.copy(); q = V((0, 0, 0)); cw = 0
        for S, s in (('L', 1), ('R', -1)):
            for b, k in (('UpperArm.', .90), ('LowerArm.', .88), ('Hand.', .90), ('Bron', 1.)):
                n = b if b == 'Bron' else b+S
                if n == 'Bron' and S == 'L': continue
                if w.get(n): q += (_os(p, *_B[n], k)-V((s*SH, 0, 0)))*(w[n]/t); cw += w[n]/t
            for b, k in (('LowerLeg.', .90), ('Foot.', .92), ('Toe.', .92)):
                if w.get(b+S): q += _os(p, *_B[b+S], k)*(w[b+S]/t); cw += w[b+S]/t
            if w.get('UpperLeg.'+S): q += _os(p, *_B['UpperLeg.'+S], .94)*(w['UpperLeg.'+S]/t); cw += w['UpperLeg.'+S]/t
        v.co = q+_cialo(p)*(1-cw)
    o.data.update()
bpy.context.view_layer.objects.active = AO; bpy.ops.object.mode_set(mode='EDIT')
for S, s in (('L', 1), ('R', -1)):
    e = ar.edit_bones; e['Shoulder.'+S].tail.x -= s*SH
    for n in ('UpperArm.', 'LowerArm.', 'Hand.'): b = e[n+S]; r = b.roll; h, t = _B[n+S]; b.head = h-V((s*SH, 0, 0)); b.tail = t-V((s*SH, 0, 0)); b.roll = r
b = e['Bron']; r = b.roll; h, t = _B['Bron']; b.head = h+V((SH, 0, 0)); b.tail = t+V((SH, 0, 0)); b.roll = r
bpy.ops.object.mode_set(mode='OBJECT')
# dluzsze wlosy do klatek upadku (w pozostalych klatkach glowe dokleja gra)
rows = [[V((math.sin(2*math.pi*j/12)*a, .055+c+math.cos(2*math.pi*j/12)*d, z)) for j in range(12)] for z, a, d, c in ((1.70, .070, .045, 0), (1.62, .088, .052, .005), (1.54, .086, .046, .018), (1.46, .072, .034, .040), (1.42, .040, .018, .045))]
W = mk('glowa_wlosy_dlugie', *grid(rows, True, True), M_HAIR, rigid({'Neck': 1}) if 'Head' not in ar.bones else rigid({'Head': 1}), sub=1)
W.parent = AO; m = W.modifiers.new('Armature', 'ARMATURE'); m.object = AO; W.modifiers.new('Ziemia', 'NODES').node_group = ng
for at in ('hide_render', 'hide_viewport'): d = W.driver_add(at).driver; d.type = 'SCRIPTED'; pvar(d, 'v', 'glowa'); d.expression = 'v<0.5'
AO.scale = (.975,)*3; bpy.context.view_layer.update()
SC['upadek_obrot'] = [0., -20., -50., -85., -110., -120., -120., -120., -120., -120., -120., -120.]      # FALL_DIRECTIONS kobiet = 2: obraca sie i pada dwa kierunki dalej
