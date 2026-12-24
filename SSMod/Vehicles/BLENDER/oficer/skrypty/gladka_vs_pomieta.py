"""python -B gladka_vs_pomieta.py <katalog wyjsciowy>: zolnierz, wersja gladka i pomieta z gotowych plikow, na trzech terenach"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pakuj import *
PE = HE+'/../../../../People/'; HD = read_gmz(PE+'m-1head.gmz'); hp = read_p16(PE+'m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN}); W, H = 72, 62
A = [(rd(p+'.gmz', b'Z'), rd(p+'.gms', b'S'), np.frombuffer(open(p+'.fst', 'rb').read(), '<u2')[1:].astype(int), read_p16(p+'.p16', {0: SIDE, 1: SKIN})) for p in (PE+'r-m-sol', HE+'/wersja-gladka/do-gry/r-m-ofi', HE+'/do-gry/r-m-ofi')]; rows = []
for bg in ((92, 104, 82), (196, 178, 140), (58, 44, 32)):
    for F, S, fs, p in A:
        r = []
        for d, i in ((3, 0), (0, 0), (1, 12), (3, 28), (4, 28), (2, 77), (1, 54), (5, 84)):
            k = d*86+i; c = np.full((H, W, 3), bg, np.uint8); ax, ay = 34, 50; s = S[fs[k]-1 if fs[k] else k]; m = dec_s(s[3], s[1], s[2]); y, x = np.nonzero(m); y += ay+s[0][1]; x += ax+s[0][0]; q = (y >= 0) & (y < H) & (x >= 0) & (x < W); c[y[q], x[q]] //= 2
            f = F[k]; pt = f[0]; paste(c, rgba(f, p), ax+pt[0], ay+pt[1]); h = HD[head_frame(d, i)]; paste(c, rgba(h, hp), ax+pt[2]+h[0][0], ay+pt[3]+h[0][1]); r.append(c)
        rows.append(np.hstack(r))
write_png(sys.argv[1]+'/gladka_vs_pomieta_x3.png', upscale(np.vstack(rows), 3))
def met(F, p):
    o = []
    for f in F[::7]:
        x = decode(f)[0]; m = x > 48; g = p[x].astype(float).mean(-1); d = np.concatenate([np.abs(g-np.roll(g, 1, a))[m & np.roll(m, 1, a)] for a in (0, 1)]); o.append((g[m].mean(), d.mean(), len(np.unique(x[m]))))
    return np.mean(o, 0).round(1).tolist()
for n, a in zip(('zolnierz', 'gladka', 'pomieta'), A): print(n, 'jasnosc, lokalny kontrast, kolorow na klatke:', met(a[0], a[3]))
