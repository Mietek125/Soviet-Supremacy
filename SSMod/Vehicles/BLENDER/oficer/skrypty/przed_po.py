"""python -B przed_po.py : wiersze: zolnierz z gry, oficer przed zmiana cieniowania, oficer po; to samo dla kobiety"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pakuj import *
PE = HE+'/../../../../People/'; W, H = 72, 64; out = []
for g, sol, ofi, st, no in (('m', 'r-m-sol', 'r-m-ofi', '/kopie/przed_cieniowaniem/do-gry/', '/do-gry/'), ('w', 'r-f-sol', 'r-f-ofi', '/kopie/przed_cieniowaniem/kobieta/do-gry/', '/kobieta/do-gry/')):
    HD = read_gmz(PE+g+'-1head.gmz'); hp = read_p16(PE+g+'-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
    for p in (PE+sol, HE+st+ofi, HE+no+ofi):
        F, S, fs, pl = rd(p+'.gmz', b'Z'), rd(p+'.gms', b'S'), np.frombuffer(open(p+'.fst', 'rb').read(), '<u2')[1:].astype(int), read_p16(p+'.p16', {0: SIDE, 1: SKIN}); r = []; D = []
        for f in F[::7]: x = decode(f)[0]; m = x > 48; y = pl[x].astype(float).mean(-1); D.append([y[m].mean(), np.mean([np.abs(y-np.roll(y, 1, a))[m & np.roll(m, 1, a)].mean() for a in (0, 1)])])
        print(p[-30:], 'jasnosc, kontrast', np.mean(D, 0).round(1).tolist())
        for d, i in ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (3, 28), (1, 12), (2, 77), (1, 54)):
            k = d*86+i; c = np.full((H, W, 3), (92, 104, 82), np.uint8); ax, ay = 32, 50; s = S[fs[k]-1 if fs[k] else k]; m = dec_s(s[3], s[1], s[2]); y, x = np.nonzero(m); y += ay+s[0][1]; x += ax+s[0][0]; q = (y >= 0) & (y < H) & (x >= 0) & (x < W); c[y[q], x[q]] //= 2
            f = F[k]; pt = f[0]; paste(c, rgba(f, pl), ax+pt[0], ay+pt[1]); h = HD[head_frame(d, i)]; paste(c, rgba(h, hp), ax+pt[2]+h[0][0], ay+pt[3]+h[0][1]); r.append(c)
        out.append(np.hstack(r))
write_png(HE+'/rendery/cieniowanie_przed_po_x3.png', upscale(np.vstack(out), 3))
