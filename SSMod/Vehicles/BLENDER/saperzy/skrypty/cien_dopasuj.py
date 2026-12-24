"""blender -b model --python cien_dopasuj.py : szuka kierunku cienia (SHX, SHY) najlepiej zgodnego z oryginalnym .gms, z glowa i bez."""
import bpy, sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pakuj import *
S = rd(HE+'/../../../../People/'+SOL+'.gms', b'S'); fs = np.frombuffer(open(HE+'/../../../../People/'+SOL+'.fst', 'rb').read(), '<u2')[1:].astype(int); AO = bpy.data.objects['Postac_Szkielet']; PX = 39.3; sE = 18/(28*math.sqrt(3)/2); KL = (0, 12, 28, 30, 52, 77, 84)
def orig(d, i): k = d*86+i; s = S[fs[k]-1 if fs[k] else k]; c = np.zeros((144, 208), bool); y, x = 88+s[0][1], 104+s[0][0]; c[y:y+s[2], x:x+s[1]] = dec_s(s[3], s[1], s[2]); return c
P = {}
AO.animation_data.action = bpy.data.actions['Gra_86']; AO.animation_data.action_slot = bpy.data.actions['Gra_86'].slots[0]
for i in KL:
    bpy.context.scene.frame_set(i+1); dg = bpy.context.evaluated_depsgraph_get()
    for g in (0, 1):
        q = []
        for o in bpy.data.objects:
            if o.type != 'MESH' or o.name.startswith('palec' if i < 81 else 'zacisk') or (o.name.startswith('glowa') and not g): continue
            m = o.evaluated_get(dg).to_mesh() if not o.name.startswith('glowa') else o.data; M = o.matrix_world if not o.name.startswith('glowa') else AO.pose.bones['Head'].matrix@AO.data.bones['Head'].matrix_local.inverted(); n = len(m.vertices); a = np.empty(n*3); m.vertices.foreach_get('co', a); a = a.reshape(-1, 3); a = a@np.array(M.to_3x3()).T+np.array(M.translation); q.append(a); e = np.empty(len(m.edges)*2, int); m.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); q.append((a[e[:, 0]]+a[e[:, 1]])/2)
        P[i, g] = np.concatenate(q)
O = {(d, i): orig(d, i) for d in range(6) for i in KL}; best = []
for g in (0, 1):
    for sx in np.arange(.2, .8, .05):
        for sy in np.arange(.1, .8, .05):
            t = []
            for d in range(6):
                a = math.radians([60, 0, -60, -120, 180, 120][d]+90)
                for i in KL:
                    p = P[i, g]; x = p[:, 0]*math.cos(a)-p[:, 1]*math.sin(a)+sx*p[:, 2]; y = p[:, 0]*math.sin(a)+p[:, 1]*math.cos(a)+sy*p[:, 2]; c = np.zeros((144, 208), bool); c[np.clip((88-y*sE*PX).astype(int), 0, 143), np.clip((104+x*PX).astype(int), 0, 207)] = 1
                    o = O[d, i]; t.append((c & o).sum()/(c | o).sum())
            best.append((np.mean(t), g, round(sx, 2), round(sy, 2)))
best.sort(reverse=True); print('NAJLEPSZE', best[:6]); print('obecne', [b for b in best if b[2:] == (.55, .4)])
