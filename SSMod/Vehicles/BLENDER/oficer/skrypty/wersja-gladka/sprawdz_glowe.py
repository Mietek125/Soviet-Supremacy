"""python -B sprawdz_glowe.py <katalog wyjsciowy png>: jak glowa siedzi na szyi, oficer obok oryginalu, wszystkie klatki i kierunki"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pakuj import *
PE = HE+'/../../../../../People/'; HD = read_gmz(PE+'m-1head.gmz'); hp = read_p16(PE+'m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
SETS = [('oryginal', rd(PE+'r-m-sol.gmz', b'Z'), read_p16(PE+'r-m-sol.p16', {0: SIDE, 1: SKIN})), ('oficer', rd(HE+'/do-gry/r-m-ofi.gmz', b'Z'), read_p16(HE+'/do-gry/r-m-ofi.p16', {0: SIDE, 1: SKIN}))]
N = 120
def lay(f, k):
    pt = f[0]; b, bd = decode(f); B = np.zeros((N, N), int); Z = np.full((N, N), -999); y, x = np.nonzero(b); y2, x2 = y+pt[1]-pt[3]+60, x+pt[0]-pt[2]+60; q = (y2 >= 0) & (y2 < N) & (x2 >= 0) & (x2 < N); B[y2[q], x2[q]] = b[y[q], x[q]]; Z[y2[q], x2[q]] = bd[y[q], x[q]]
    h = HD[k]; hi, hd = decode(h); y, x = np.nonzero(hi); y2, x2 = y+60+h[0][1], x+60+h[0][0]; v = hd[y, x]+pt[4] >= Z[y2, x2]; H = np.zeros((N, N), int); H[y2, x2] = 1; V = np.zeros((N, N), int); V[y2[v], x2[v]] = hi[y[v], x[v]]; return B, H, V
R = {}
for nm, F, p in SETS:
    r = []
    for d in range(6):
        for i in range(86):
            B, H, V = lay(F[d*86+i], head_frame(d, i)); hh = H > 0; dl = hh.copy(); [dl.__ior__(np.roll(hh, s, a)) for s in (1, -1) for a in (0, 1)]
            sk = (B > 24) & (B < 49); sk[:52] = sk[68:] = False; sk[:, :52] = sk[:, 68:] = False
            r.append(((dl & (B > 0)).sum(), (sk & (V == 0)).sum(), (hh & (V == 0)).sum()/hh.sum()*100))
    R[nm] = np.array(r, float); G = R[nm]; print(nm, 'styk glowy z cialem min/sr', G[:, 0].min(), G[:, 0].mean().round(1), '| zakryte % glowy sr/max', G[:, 2].mean().round(1), G[:, 2].max().round(1), '| klatki bez styku', [(j % 86, j//86) for j in np.flatnonzero(G[:, 0] < 4)][:10])
print('najbardziej zakryte u oficera (klatka,kierunek,%,oryg %)', [(int(j % 86), int(j//86), int(R['oficer'][j, 2]), int(R['oryginal'][j, 2])) for j in (R['oficer'][:, 2]-R['oryginal'][:, 2]).argsort()[::-1][:14]])
rows = []
for i in (0, 12, 28, 50, 54, 61, 78, 84):
    for nm, F, p in SETS:
        r = []
        for d in range(6):
            B, H, V = lay(F[d*86+i], head_frame(d, i)); c = np.full((N, N, 3), (92, 104, 82), np.uint8); c[B > 0] = p[B[B > 0]]; c[V > 0] = hp[V[V > 0]]; r.append(c[46:78, 42:78])
        rows.append(np.hstack(r))
write_png(sys.argv[1]+'/glowa_zblizenie_x5.png', np.hstack([upscale(np.vstack(rows[:8]), 5), upscale(np.vstack(rows[8:]), 5)]))
