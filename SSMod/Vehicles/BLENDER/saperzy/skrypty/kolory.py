import sys; from wzor import *
sys.argv += ['x']
def km(p, k):
    r = np.random.default_rng(1); c = p[r.choice(len(p), k, False)].astype(float)
    for _ in range(25): l = ((p[:, None]-c[None])**2).sum(2).argmin(1); c = np.array([p[l == j].mean(0) if (l == j).any() else c[j] for j in range(k)])
    n = np.bincount(l, minlength=k); return [(c[j].round().astype(int).tolist(), round(n[j]/len(p), 2)) for j in n.argsort()[::-1]]
for n in NAC:
    F, pal, *_ = zest(n)
    for nm, a, b in (('gora', -36, -24), ('nogi', -20, -8), ('buty', -5, 6)):
        px = []
        for d in range(6):
            f = F[d*86+81]; i, _ = decode(f); y, x = np.nonzero(i > 48); q = (y+f[0][1] >= a) & (y+f[0][1] < b); px.append(pal[i[y[q], x[q]]])
        print(n, nm, km(np.concatenate(px).astype(float), 5))
