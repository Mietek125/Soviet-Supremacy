"""python -B trojka.py <katalog r-f-ofi> <katalog wyjsciowy>: zolnierka, oficerka i oficer obok siebie"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pakuj import *
PE = HE+'/../../../../People/'; W, H = 72, 62; rows = []
def hd(c): return read_gmz(PE+c+'-1head.gmz'), read_p16(PE+c+'-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
def met(F, p):
    o = []
    for f in F[::7]: x = decode(f)[0]; m = x > 48; g = p[x].astype(float).mean(-1); d = np.concatenate([np.abs(g-np.roll(g, 1, a))[m & np.roll(m, 1, a)] for a in (0, 1)]); o.append((g[m].mean(), d.mean(), ((x > 0) & (x < 25)).sum()))
    return np.mean(o, 0).round(1).tolist()
for n, p, h in (('zolnierka', PE+'r-f-sol', 'w'), ('oficerka', sys.argv[1]+'/r-f-ofi', 'w'), ('oficer', HE+'/do-gry/r-m-ofi', 'm')):
    F, S, fs, pl = rd(p+'.gmz', b'Z'), rd(p+'.gms', b'S'), np.frombuffer(open(p+'.fst', 'rb').read(), '<u2')[1:].astype(int), read_p16(p+'.p16', {0: SIDE, 1: SKIN}); D, hp = hd(h); r = []; print(n, 'jasnosc, kontrast, piksele strony', met(F, pl), 'szerokosc stojac', np.mean([F[d*86][1] for d in range(6)]).round(1))
    for d, i in ((3, 0), (2, 0), (0, 0), (1, 12), (3, 28), (4, 28), (2, 77), (1, 54), (5, 84)):
        k = d*86+i; c = np.full((H, W, 3), (92, 104, 82), np.uint8); ax, ay = 34, 50; s = S[fs[k]-1 if fs[k] else k]; m = dec_s(s[3], s[1], s[2]); y, x = np.nonzero(m); y += ay+s[0][1]; x += ax+s[0][0]; q = (y >= 0) & (y < H) & (x >= 0) & (x < W); c[y[q], x[q]] //= 2
        f = F[k]; pt = f[0]; paste(c, rgba(f, pl), ax+pt[0], ay+pt[1]); g = D[head_frame(d, i)]; paste(c, rgba(g, hp), ax+pt[2]+g[0][0], ay+pt[3]+g[0][1]); r.append(c)
    rows.append(np.hstack(r))
write_png(sys.argv[2]+'/zolnierka_oficerka_oficer_x3.png', upscale(np.vstack(rows), 3))
