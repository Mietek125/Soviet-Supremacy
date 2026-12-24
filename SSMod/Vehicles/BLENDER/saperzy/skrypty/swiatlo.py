"""Dopasowanie swiatla: jasnosc pikseli oryginalu wzgledem normalnych modelu 3D."""
import sys, os; os.environ['NACJA'], os.environ['PLEC'] = sys.argv[1][0], sys.argv[1][2]
from pakuj import *
Z = np.load(sys.argv[2]); F = rd(HE+'/../../../../People/'+SOL+'.gmz', b'Z'); pal = read_p16(HE+'/../../../../People/'+SOL+'.p16', {0: SIDE, 1: SKIN}).astype(float); N, V_, C = [], [], []
for k in Z.files:
    d, i = map(int, k.split('_')); a = Z[k]; f = F[d*86+i]; x, _ = decode(f); im = np.zeros((144, 208), int); y0, x0 = 88+f[0][1], 104+f[0][0]; im[y0:y0+f[2], x0:x0+f[1]] = x; m = (a[..., 3] > 0) & (im > 0)
    for q in (np.roll(m, 1, 0), np.roll(m, -1, 0), np.roll(m, 1, 1), np.roll(m, -1, 1)): m = m & q
    N.append(a[m][:, :3]); idx = im[m]; c = np.where(idx < 25, 0, np.where(idx < 49, 1, 2)); g = pal[idx]; c[(c == 2) & (g[:, 1] <= g[:, 0]*1.12)] = 3; C.append(c); V_.append(g.max(1))
N, Vv, C = np.concatenate(N), np.concatenate(V_), np.concatenate(C); print('piksele wg klas', np.bincount(C)); Vn = Vv.copy()
for c in range(4): Vn[C == c] /= max(1, Vv[C == c].mean())
def fit(cols): X = np.stack([np.ones(len(N))]+cols, 1); b, *_ = np.linalg.lstsq(X, Vn, rcond=None); return 1-((Vn-X@b)**2).sum()/((Vn-Vn.mean())**2).sum(), b

import math; G = [(a, e, np.array((math.cos(math.radians(e))*math.sin(math.radians(a)), -math.cos(math.radians(e))*math.cos(math.radians(a)), math.sin(math.radians(e))))) for e in range(-20, 91, 10) for a in range(-180, 180, 15)]
R = sorted([(fit([np.maximum(N@l, 0)]), a, e) for a, e, l in G], key=lambda t: -t[0][0]); print('jedno swiatlo (azymut od kamery w prawo, wysokosc):', [(round(r[0][0], 3), r[1], r[2], r[0][1].round(2).tolist()) for r in R[:4]])
a1, e1 = R[0][1:]; l1 = next(l for a, e, l in G if (a, e) == (a1, e1)); R2 = sorted([(fit([np.maximum(N@l1, 0), np.maximum(N@l, 0)]), a, e) for a, e, l in G], key=lambda t: -t[0][0]); print('drugie:', [(round(r[0][0], 3), r[1], r[2], r[0][1].round(2).tolist()) for r in R2[:4]])
for c in range(4):
    m = C == c
    if m.sum() > 300: X = np.stack([np.ones(m.sum()), np.maximum(N[m]@l1, 0)], 1); b = np.linalg.lstsq(X, Vn[m], rcond=None)[0]; r = [(1-((Vn[m]-np.stack([np.ones(m.sum()), np.maximum(N[m]@l, 0)], 1)@np.linalg.lstsq(np.stack([np.ones(m.sum()), np.maximum(N[m]@l, 0)], 1), Vn[m], rcond=None)[0])**2).sum()/((Vn[m]-Vn[m].mean())**2).sum(), a, e) for a, e, l in G]; print('klasa', c, b.round(2).tolist(), 'najlepszy kierunek', max(r))
