"""python -B porownaj.py <n-p>: wiersze: oryginal, zolnierz 3D, saper 3D (te same klatki)"""
import sys, os; os.environ['NACJA'], os.environ['PLEC'] = sys.argv[1][0], sys.argv[1][2]
from pakuj import *
import wzor
N = sys.argv[1]; GLOWA = os.environ.get('GLOWA', '1'); PE = wzor.PE; G = HE+'/do-gry/'; *_, HD, hp = wzor.zest(N); W, H, ax, ay = 76, 70, 34, 52
def load(p): fs = np.frombuffer(open(p+'.fst', 'rb').read(), '<u2')[1:].astype(int); return rd(p+'.gmz', b'Z'), rd(p+'.gms', b'S'), fs, read_p16(p+'.p16', {0: SIDE, 1: SKIN, **({WL: HAIR} if p.endswith('fal') else {})})
def cel(Z, d, i, per=86):
    F, S, fs, pal = Z; c = np.full((H, W, 3), wzor.BG, np.uint8); k = d*per+i; s = S[fs[k]-1 if fs[k] else k]; m = dec_s(s[3], s[1], s[2]); y, x = np.nonzero(m); y += ay+s[0][1]; x += ax+s[0][0]; q = (y >= 0) & (y < H) & (x >= 0) & (x < W); c[y[q], x[q]] //= 2
    f = F[k]; pt = f[0]; Z_ = np.full((H, W), -999); i_, d_ = decode(f); y, x = np.nonzero(i_); Y, X = y+ay+pt[1], x+ax+pt[0]; q = (Y >= 0) & (Y < H) & (X >= 0) & (X < W); c[Y[q], X[q]] = pal[i_[y[q], x[q]]]; Z_[Y[q], X[q]] = d_[y[q], x[q]]
    if per == 86:
        h = HD[head_frame(d, i)]; hi, hd = decode(h); y, x = np.nonzero(hi); Y, X = y+ay+pt[3]+h[0][1], x+ax+pt[2]+h[0][0]; q = (Y >= 0) & (Y < H) & (X >= 0) & (X < W); y, x, Y, X = y[q], x[q], Y[q], X[q]; q = hd[y, x]+pt[4] >= Z_[Y, X]; c[Y[q], X[q]] = hp[hi[y[q], x[q]]]
    return c
if __name__ == '__main__':
    M = [p for p in (PE+N+'-sol', G+N+'-mil') if os.path.exists(p+'-fal.p16')]; A = [(load(p), load(p+'-fal')) for p in M]
    write_png(HE+'/rendery/%s_gra_stanie_x5.png' % N, upscale(np.vstack([np.hstack([cel(a, d, 0)[:, 6:] for d in range(6)]) for a, _ in A]), 5))
    R = []
    for d in (1, 3, 5):
        for a, b in A: R.append(np.hstack([cel(a, d, i) for i in (12, 27, 50, 51, 52, 61, 74, 77, 82, 84)]+[cel(b, d, i, 12) for i in (4, 8)]))
    write_png(HE+'/rendery/%s_gra_pozy_x2.png' % N, upscale(np.vstack(R), 2))
