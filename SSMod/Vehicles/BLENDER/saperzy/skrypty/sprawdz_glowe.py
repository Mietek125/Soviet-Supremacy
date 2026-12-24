"""python -B sprawdz_glowe.py : kontrola glow saperow w kazdej klatce i kierunku wzgledem oryginalnego zolnierza.
Liczy, ile pikseli glowy zaslania cialo/plecak (glebia ciala > glebia glowy) i jak daleko od glowy jest najblizszy piksel kolnierza."""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from ow_sprites import *; import pakuj as pk
PE = HE+'/../../../../People/'
def licz(path, H):
    F = pk.rd(path, b'Z'); R = []
    for n, f in enumerate(F):
        d, i = divmod(n, 86); ix, dp = decode(f); p = f[0]; h = H[head_frame(d, i)]; hi, hd = decode(h); y, x = np.nonzero(hi); Y = y+p[3]+h[0][1]-p[1]; X = x+p[2]+h[0][0]-p[0]
        q = (Y >= 0) & (X >= 0) & (Y < ix.shape[0]) & (X < ix.shape[1]); z = np.zeros(len(y), bool); z[q] = (ix[Y[q], X[q]] > 0) & (dp[Y[q], X[q]].astype(int) > hd[y[q], x[q]].astype(int)+p[4])
        by, bx = np.nonzero(ix); lo = Y.max(); m = (by-lo)**2+(bx-X[Y.argmax()])**2; R.append((z.mean(), m.min()**.5, p[2], p[3]))
    return np.array(R)
for v in sys.argv[1:] or ['u-m', 'u-f', 'a-m', 'a-f', 'r-m', 'r-f']:
    H = pk.read_gmz(PE+('m' if v[2] == 'm' else 'w')+'-1head.gmz'); A = licz(PE+v+'-sol.gmz', H)
    for k in ('sol', 'sap') if v[0] != 'u' else ('sol', 'bez', 'sap'):
        B = licz(HE+'/do-gry/%s-%s.gmz' % (v, k), H); w = (B[:, 0]-A[:, 0]).argsort()[::-1][:4]
        print(v, k, 'punkt glowy max roznica', np.abs(B[:, 2:]-A[:, 2:]).max(0), 'przerwa glowa-cialo max', B[:, 1].max().round(1), 'oryg', A[:, 1].max().round(1), 'zasloniete sr/max', B[:, 0].mean().round(3), B[:, 0].max().round(2), 'oryg', A[:, 0].mean().round(3), A[:, 0].max().round(2), 'najgorsze', [(int(n//86), int(n % 86), round(float(B[n, 0]), 2)) for n in w])
