# Mnozniki grubosci ciala (wspolne dla postac.py i dopasuj.py). P0: punkty spoczynkowe, WB: wagi kosci, D: mnozniki.
import numpy as np
def ksztalt(P0, WB, jest_bron, D):
    Q = np.zeros_like(P0); cw = np.zeros(len(P0)); z = P0[:, 2]; zk = (.95, 1.10, 1.25, 1.40); kx = np.interp(z, zk, [D['x95'], D['x110'], D['x125'], D['x140']]); ky = np.interp(z, zk, [D['y95'], D['y110'], D['y125'], D['y140']]); gx = np.clip((z-1.45)/.05, 0, 1)
    kx, ky = kx*(1-gx)+gx, ky*(1-gx)+gx
    def os_(a, b, k): d = np.array(b)-np.array(a); t = ((P0-a)@d)/(d@d); c = a+t[:, None]*d; return c+(P0-c)*k
    for S, s in (('L', 1), ('R', -1)):
        for b, k in (('UpperArm.', 'ramie'), ('LowerArm.', 'przedramie'), ('Hand.', 'dlon'), ('UpperLeg.', 'udo'), ('LowerLeg.', 'lydka'), ('Foot.', 'stopa'), ('Toe.', 'stopa')):
            w = WB.get(b+S)
            if w is None or not w.any(): continue
            h, t = OSIE[b+S]; q = os_(np.array(h), np.array(t), D[k])
            if k == 'stopa': c = np.array((s*.108, -.05, 0)); q = c+(P0-c)*(D[k], D[k], 1.)
            if k in ('ramie', 'przedramie', 'dlon'): q = q-np.array((s*D['barki'], 0, 0))
            Q += q*w[:, None]; cw += w
    out = Q+np.stack([P0[:, 0]*kx, P0[:, 1]*ky, z], 1)*(1-cw)[:, None]; c = np.array((0, 0, .04)); out[jest_bron] = (c+(P0-c)*(D['bron'], 1, D['bron']))[jest_bron]; return out
