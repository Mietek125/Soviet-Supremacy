"""podglad_mapy.py <mod> <katalog misji> <wynik.png> <x0> <y0> <szer> <wys>: sklada wycinek mapy z gotowych plikow moda (obraz, cien, glebia), zeby obejrzec budynki bez uruchamiania gry. Wspolrzedne w pikselach mapy: 28x-14y, 18y."""
import sys, os, re, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../budynki/skrypty')
from ow_sprites import read_gmz, decode, read_p16, rgba, write_png
M, MI, OUT = sys.argv[1:4]; X0, Y0, W, H = map(int, sys.argv[4:]); b = open(M+'/Data/GameInit/buildings.txt', 'rb').read().decode('latin1')
ID = {int(a): i for a, i in re.findall(r'(?ms)^ *BUILDING +(\d+) *\r?$.*?IDENT +(\S+)', b)}
r = np.random.default_rng(1); T = np.clip(np.array([104, 112, 80])+r.normal(0, 5, (H, W, 1)), 0, 255).astype(np.uint8)*np.ones((1, 1, 3), np.uint8); Z = np.full((H, W), -1e9); _p = {}
def pal(p): return read_p16(p+'.p16', {0: (200, 40, 40)})
def rys(i, d, kl, px, py, pre='b-', st=''):
    k = '%s/Buildings/Us/b-%s/%s%s%s_%d' % (M, i, pre, i, st, d); q = _p.setdefault(k, None) or (read_gmz(k+'.gmz'), pal(k)); _p[k] = q; f = q[0][kl]; a, z = decode(f); R = rgba(f, q[1])[..., :3]
    y, x = np.nonzero(a > 0); sy, sx = y+f[0][1]+py-Y0, x+f[0][0]+px-X0; w = (sy >= 0) & (sy < H) & (sx >= 0) & (sx < W); y, x, sy, sx = y[w], x[w], sy[w], sx[w]; g = z[y, x].astype(float)+py; w = g >= Z[sy, sx]; T[sy[w], sx[w]] = R[y[w], x[w]]; Z[sy[w], sx[w]] = g[w]
t = open(MI+'/map.txt', encoding='latin1').read(); U = []
for m in re.finditer(r'(?s)POS (\d+) (\d+) (\d)\s+SIDE 1\s+NATION 1\s+HP (\d+)\s+BUILDING\s+TYPE (\d+) LEVEL 1 BASE 0(?: PARAMS (\d+) (\d+))?.*?ACTION (\d+) T (\d+) (\d+)', t): U.append([int(v or 0) for v in m.groups()])
ile = {}
def klatka_(n, hp, akc, c, p):
    N = len(read_gmz('%s/Buildings/Us/b-%s/b-%s_0.gmz' % (M, ID[n], ID[n]))); bud = 3 if N == 6 else 2
    if akc == 18: return min(bud-1, int(p/c*bud))
    s = 0 if hp > 700 else 1 if hp > 300 else 2; return bud+(s if N < 7 else 2*s)
for x, y, d, hp, n, p1, p2, akc, c, p in sorted(U, key=lambda u: u[1]):
    px, py = 28*x-14*y, 18*y
    for i, dd in ((n, d),)+(((p1, (d+1) % 6), (p2, (d-1) % 6)) if p1 else ()): rys(ID[i], dd, klatka_(i, hp, akc, c, p), px, py)
    if n in (31, 32, 100) and akc != 18: rys(ID[n], d, 6*d, px, py, 'a-', '_%d' % (1 if hp > 700 else 2 if hp > 300 else 3))
write_png(OUT, T)
