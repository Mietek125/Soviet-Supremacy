"""Podglad gotowych plikow gry obok oryginalu. python -B arkusze.py <katalog z r-m-ofi> <katalog wyjsciowy>"""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from pakuj import *
G, OUT = sys.argv[1:3]; PE = HE+'/../../../../../People/'; HD = read_gmz(PE+'m-1head.gmz'); hp = read_p16(PE+'m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
def cel(F, S, pal, fs, i, d, per, W, H, ax, ay, bg):
    c = np.full((H, W, 3), bg, np.uint8); k = d*per+i; s = S[fs[k]-1 if fs[k] else k]
    if s[1]: m = dec_s(s[3], s[1], s[2]); y, x = np.nonzero(m); y += ay+s[0][1]; x += ax+s[0][0]; q = (y >= 0) & (y < H) & (x >= 0) & (x < W); c[y[q], x[q]] = c[y[q], x[q]]//2
    f = F[k]; pt = f[0]; paste(c, rgba(f, pal), ax+pt[0], ay+pt[1])
    if len(pt) > 4:     # glowa z zasloneciem wg glebi
        h = HD[head_frame(d, i)]; hi, hd = decode(h); X, Y = ax+pt[2]+h[0][0], ay+pt[3]+h[0][1]; bi, bd = decode(f); Z = np.full((H, W), -999); 
        y, x = np.nonzero(bi); yy, xx = y+ay+pt[1], x+ax+pt[0]; q = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W); Z[yy[q], xx[q]] = bd[y[q], x[q]]
        y, x = np.nonzero(hi); yy, xx = y+Y, x+X; q = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W); y, x, yy, xx = y[q], x[q], yy[q], xx[q]; q = hd[y, x]+pt[4] >= Z[yy, xx]; c[yy[q], xx[q]] = hp[hi[y[q], x[q]]]
    return c
def load(p): fs = open(p+'.fst', 'rb').read(); return rd(p+'.gmz', b'Z'), rd(p+'.gms', b'S'), np.frombuffer(fs, '<u2')[1:].astype(int)
for suf, per, C in (('', 86, 16), ('-fal', 12, 12)):
    a, b = load(PE+'r-m-sol'+suf), load(G+'/r-m-ofi'+suf); R = {0: SIDE, 1: SKIN}; R.update({4: HAIR} if suf else {}); pa, pb = read_p16(PE+'r-m-sol'+suf+'.p16', R), read_p16(G+'/r-m-ofi'+suf+'.p16', R); W, H, ax, ay = (100, 84, 46, 58) if not suf else (130, 100, 64, 62)
    for d in (range(6) if not suf else (0,)):
        rows = []
        for r in (range(0, per, C) if not suf else range(6)):
            for F, S, fs, p in ((*a, pa), (*b, pb)): rows.append(np.hstack([cel(F, S, p, fs, i, d, per, W, H, ax, ay, (92, 104, 82)) if i < per else np.full((H, W, 3), (92, 104, 82), np.uint8) for i in range(r, r+C)] if not suf else [cel(F, S, p, fs, i, r, per, W, H, ax, ay, (92, 104, 82)) for i in range(12)]))
        write_png(OUT+('/gra_kierunek_%d.png' % d if not suf else '/gra_upadek.png'), upscale(np.vstack(rows), 1))
    if not suf:
        sel = (0, 12, 27, 30, 40, 51, 52, 61, 74, 77, 82, 84); write_png(OUT+'/gra_wybrane_x3.png', upscale(np.vstack([np.hstack([cel(F, S, p, fs, i, d, per, 88, 76, 42, 54, (92, 104, 82)) for i in sel[:6] if 1]+[]) if part == 0 else np.hstack([cel(F, S, p, fs, i, d, per, 88, 76, 42, 54, (92, 104, 82)) for i in sel[6:]]) for part in (0, 1) for d in (1, 3) for F, S, fs, p in ((*a, pa), (*b, pb))]), 3))
