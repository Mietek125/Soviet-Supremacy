"""Arkusze wszystkich klatek r-m-sol i r-m-sol-fal z numerami wierszy oraz tabela punktow (wzor/klatki.json)."""
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from ow_sprites import *
P = H+'/../../../../../People'; out = {}
for n in ('r-m-sol', 'r-m-sol-fal'):
    B = read_gmz(P+'/%s.gmz' % n); pal = read_p16(P+'/%s.p16' % n, {0: SIDE, 1: SKIN}); S = open(P+'/%s.fst' % n, 'rb').read(); k = struct.unpack_from('<H', S)[0]; fst = struct.unpack_from('<%dH' % k, S, 2)
    N = len(B)//6; print(n, len(B), 'na kierunek', N, 'dl. blokow', sorted({len(f[0]) for f in B}), 'typ fst', k, 'alias', [(i, a) for i, a in enumerate(fst) if a][:40])
    out[n] = [[list(f[0]), f[1], f[2]] for f in B]
    for d in ((1, 3) if n == 'r-m-sol' else range(6)):
        W, HH, ax, ay = 84, 78, 42, 58; rows = []
        C = 11 if n == 'r-m-sol' else 12
        for r in range(0, N, C):
            row = []
            for i in range(r, r+C):
                c = np.full((HH, W, 3), (90, 100, 80) if (i//C+i) % 2 else (100, 110, 90), np.uint8)
                if i < N:
                    f = B[d*N+i]; paste(c, rgba(f, pal), ax+f[0][0], ay+f[0][1]); c[ay, ax-2:ax+3] = (255, 255, 0)
                    if len(f[0]) > 4: x, y = ax+f[0][2], ay+f[0][3]; c[max(0, min(HH-1, y)), max(0, min(W-1, x))] = (0, 255, 255)
                row.append(c)
            rows.append(np.hstack(row))
        write_png(H+'/wzor/%s_kier%d.png' % (n, d), upscale(np.vstack(rows), 2))
    for i in range(N): print(i, B[N*3+i][0], B[N*3+i][1:3])
json.dump(out, open(H+'/wzor/klatki.json', 'w'))
