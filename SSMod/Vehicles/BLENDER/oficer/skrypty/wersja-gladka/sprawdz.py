"""blender.exe -b ../../../../../Vehicles/BLENDER/oficer/wersja-gladka/oficer.blend --python sprawdz.py : przenikanie nog przez plaszcz i punkt glowy, klatka po klatce (liczone w ukladzie bioder)"""
import bpy, sys
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
A = bpy.data.objects['Oficer_Szkielet']; tot = 0; big = 0; out = []
for a, fr in (('Gra_86', range(1, 87)), ('Upadek_12', range(1, 13))):
    A.animation_data.action = bpy.data.actions[a]; A.animation_data.action_slot = bpy.data.actions[a].slots[0]
    for f in fr:
        bpy.context.scene.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); HI = (A.matrix_world@A.pose.bones['Hip'].matrix@A.data.bones['Hip'].matrix_local.inverted()).inverted(); vs, fs = [], []
        def M(n): o = bpy.data.objects[n].evaluated_get(dg); m = o.to_mesh(); return [HI@o.matrix_world@v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons]
        for n in 'LR': v, p = M('plaszcz_pola_'+n); b = len(vs); vs += v; fs += [tuple(b+i for i in q) for q in p]
        T = BVHTree.FromPolygons(vs, fs); bad = 0; mx = 0; n = 0
        for S in 'LR':
            for ob in ('bryczesy_', 'but_cholewa_'):
                for p in M(ob+S)[0]:
                    if p.z > .95: continue
                    d = V((p.x*.6, p.y, 0)); 
                    if d.length < .03: continue
                    d.normalize(); n += 1
                    if T.ray_cast(p+d*.0005, d, .8)[0] is None:
                        h = T.ray_cast(p, -d, .09)
                        if h[0] is not None: bad += 1; mx = max(mx, h[3])
        hd = bpy.data.objects['HEAD_ANCHOR'].evaluated_get(dg).matrix_world.translation; out.append('%s%d:%d/%.0fmm gl(%.2f,%.2f,%.2f)' % (a[0], f-1, bad, mx*1000, *hd)); tot += bad; big = max(big, mx)
print('PRZENIKANIE wierzcholki', tot, 'max mm %.0f' % (big*1000)); print(' | '.join(out))
