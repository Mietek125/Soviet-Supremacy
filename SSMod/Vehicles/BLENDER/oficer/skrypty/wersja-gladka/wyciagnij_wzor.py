import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, '..', '..', '..', '..', '..', 'People')
B = read_gmz(P+'/r-m-sol.gmz'); pal = read_p16(P+'/r-m-sol.p16', {0: SIDE, 1: SKIN})
HD = read_gmz(P+'/m-1head.gmz'); hp = read_p16(P+'/m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
print(len(B), len(HD))
W, HH, ax, ay = 64, 72, 32, 56
def cell(fi, head):
    c = np.full((HH, W, 3), (90, 100, 80), np.uint8); f = B[fi]; pt = f[0]
    paste(c, rgba(f, pal), ax+pt[0], ay+pt[1])
    if head is not None:
        h = HD[head]; paste(c, rgba(h, hp), ax+pt[2]+h[0][0], ay+pt[3]+h[0][1])
    return c
for d in range(6):
    f = B[d*86]; i, dep = decode(f); m = i > 0
    print(d, f[0], f[1:3], 'glebia', dep[m].min(), dep[m].max(), 'idx strony %.2f skory %.2f' % ((m & (i < 25)).sum()/m.sum(), ((i > 24) & (i < 49)).sum()/m.sum()), 'lum', pal[i[m]].mean(0).round())
h = [HD[d*12] for d in range(6)]; print([(x[0], x[1], x[2]) for x in h])
A = np.vstack([np.hstack([cell(d*86, None) for d in range(6)]), np.hstack([cell(d*86, d*12) for d in range(6)])])
write_png(H+'/wzor/stanie_6_kierunkow_x4.png', upscale(A, 4))
A = np.vstack([np.hstack([cell(d*86+8+k, d*12) for k in range(0, 16, 2)]) for d in range(6)])
write_png(H+'/wzor/chod_x3.png', upscale(A, 3))
A = np.vstack([np.hstack([cell(k+r*12, None) for k in range(12)]) for r in range(7)])
write_png(H+'/wzor/kierunek0_klatki_0-83_x2.png', upscale(A, 2))
