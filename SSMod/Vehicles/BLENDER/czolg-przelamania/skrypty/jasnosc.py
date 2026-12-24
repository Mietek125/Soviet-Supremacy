"""jasnosc.py <wynik.png> <katalog> [katalog...]: oryginalne ciezkie i kolejne wersje podwozia z dzialem, jedna pod druga"""
import sys; A = sys.argv; sys.argv = [A[0], A[2]]; from podglad import *
def z(T): return zest(T+'/Vehicles/', 'r-superheavy', 'wh-r-superheavy', 'comb', 'man')
S = dict(W=160, H=150, AX=80, AY=95); Z = [zest(WZ, 'r-heavyt', 'wh-r-heavtrack', 'comb', 'man')]+[z(T) for T in A[2:]]
write_png(A[1], upscale(np.vstack([np.hstack([rys(poj(q, n, br['w-r-gun']), **S) for n in (8, 12, 16, 20, 28, 32)]) for q in Z]), 2))
for q in Z: F, P = q[0]; a = np.concatenate([decode(F[i])[0].ravel() for i in range(0, 36, 4)]); a = a[a > 24]; print(P[a].mean(0).round(), np.percentile(P[a]@np.array([.3, .59, .11]), [10, 25, 50, 75, 90]).round())
