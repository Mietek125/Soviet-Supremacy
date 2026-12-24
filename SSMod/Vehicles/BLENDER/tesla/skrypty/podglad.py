"""podglad.py <katalog z paczka> <katalog wyciagnietych oryginalow> <wynik.png>: wieza w grze (dym, ogien) i silnik na podwoziach, skladane wg glebi jak w silniku gry"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *; from dodaj_do_gry import *; NAZ = [l.split(None, 1)[1].strip().strip('"') for l in open(M+'/Data/GameInit/buildings_efects.txt', encoding='latin1').read().split('\n')[2:] if l[:1] in 'NPK' and len(l.split()) > 1]
def gma(p):
    d = open(p, 'rb').read(); q = 9; o = []
    for _ in range(struct.unpack_from('<H', d, 7)[0]):
        L, x, y, w, h, s = struct.unpack_from('<HhhHHI', d, q); q += 14; e = q+s; im = np.zeros((w*h, 4)); i = 0
        while q < e:
            c = d[q]; q += 1
            if c < 128: i += c
            else: v = d[q] | d[q+1] << 8; q += 2; im[i] = ((v >> 11)*8.2, ((v >> 5) & 63)*4, (v & 31)*8.2, (c & 127)/8); i += 1
        o.append((x, y, im.reshape(h, w, 4)))
    return o
P, X, OUT = sys.argv[1:4]; C = np.full((620, 780, 3), (110, 120, 90), float); Z = np.full(C.shape[:2], -1.); kol = (200, 40, 30)
def piks(a, x, y, z, pisz=True):
    for j, i in zip(*np.nonzero(a[..., 3])):
        if 0 <= y+j < C.shape[0] and 0 <= x+i < C.shape[1] and (z[j, i] if pisz else z) >= Z[y+j, x+i]:
            t = a[j, i, 3]; C[y+j, x+i] = C[y+j, x+i]*(1-t)+a[j, i, :3]*t
            if pisz: Z[y+j, x+i] = z[j, i]
def cien(p, n, x, y):
    d = open(p+'.gms', 'rb').read(); q = 9
    for _ in range(n+1): L, ox, oy, w, h, s = struct.unpack_from('<HhhHHI', d, q); q += 2+L+8 if L != 4 else 14; dane = d[q:q+s]; q += s
    m = np.concatenate([np.full(c & 127, c > 127) for c in dane]).reshape(h, w); ys, xs = np.nonzero(m); ys, xs = ys+y+oy, xs+x+ox; k = (ys >= 0) & (ys < C.shape[0]) & (xs >= 0) & (xs < C.shape[1]); C[ys[k], xs[k]] *= .5
def spr(p, n, x, y):
    f = read_gmz(p+'.gmz')[n]; a = rgba(f, read_p16(p+'.p16', {0: kol})).astype(float); a[..., 3] /= 255; piks(a, x+f[0][0], y+f[0][1], decode(f)[1].astype(float)+.1)
for st in range(6):
    for d in range(6) if st > 2 else (0,):
        x, y = (65+130*(st if st < 3 else d), 100+(0 if st < 3 else 125*(st-2))); b = P+'/Buildings/Ru/b-r-teslapower/b-r-teslapower_%d' % d; cien(b, st, x, y); spr(b, st, x, y)
        for i, (px, py, z, ef, *_) in enumerate(punkty(st, d)): g = gma(X+'/Buildings/efects/'+NAZ[ef]+('' if NAZ[ef].endswith('gma') else '.gma')); a = g[(6+i*3) % len(g)]; piks(a[2], x+px+a[0], y+py+a[1], z, False)
for i in range(3): b = P+'/Buildings_small/Ru/b-r-teslapower/b-r-teslapower_%d' % (i*2); cien(b, 3, 450+110*i, 100); spr(b, 3, 450+110*i, 100)
for i, (c, k) in enumerate((('mw', 2), ('mediumt', 8), ('heavyw', 32), ('heavyt', 27), ('heavyt', 40), ('mw', 20))): x, y = 65+130*i, 570; spr(X+'/Vehicles/p-r-'+c, k, x, y); spr(P+'/Vehicles/e-r-%s-solar' % c, k, x, y)
write_png(OUT, upscale(C.clip(0, 255).astype(np.uint8), 2))
