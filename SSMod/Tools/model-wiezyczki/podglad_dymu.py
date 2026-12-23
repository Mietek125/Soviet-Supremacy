"""podglad_dymu.py <katalog z Buildings> <katalog efects> <wynik.png> [klatka]: sklada wiezyczke w grze (cien, podstawa, glowica, bron, dym, ogien) z gotowych plikow, z ta sama glebia co silnik"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *; from dodaj_do_gry import *; NAZ = [l.split(None, 1)[1].strip().strip('"') for l in open(G+'buildings_efects.txt', encoding='latin1').read().split('\n')[2:] if l[:1] in 'NPK' and len(l.split()) > 1]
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
def scena(K, EF, C, Z, X, Y, st, d, kat, kl, bron=None, kol=(200, 40, 30)):
    def piks(a, x, y, z, al=None):
        for j, i in zip(*np.nonzero(a[..., 3])):
            if 0 <= y+j < C.shape[0] and 0 <= x+i < C.shape[1] and (z[j, i] if hasattr(z, 'shape') else z) >= Z[y+j, x+i]:
                t = a[j, i, 3] if al is None else al; C[y+j, x+i] = C[y+j, x+i]*(1-t)+a[j, i, :3]*t
                if al is None and hasattr(z, 'shape'): Z[y+j, x+i] = z[j, i]
    def spr(p, n, dx=0, dy=0, dz=0):
        f = read_gmz(p+'.gmz')[n]; a = rgba(f, read_p16(p+'.p16', {0: kol})).astype(float); a[..., 3] /= 255; piks(a, X+dx+f[0][0], Y+dy+f[0][1], decode(f)[1].astype(float)+dz); return f[0]
    spr(K+'b-%s_%d' % (NAZWA, d), 2+st)
    h = spr(K+'a-%s_%d_%d' % (NAZWA, st, d), kat)
    if bron: spr(bron, kat, h[2], h[3], h[4])
    for x, y, z, ef, *_ in punkty(2+st+0, d):
        g = gma(EF+'/'+NAZ[ef]); a = g[(kl+x*3) % len(g)]; piks(a[2], X+x+a[0], Y+y+a[1], z)
if __name__ == '__main__':
    B, EF, OUT = sys.argv[1:4]; kl = int(sys.argv[4]) if len(sys.argv) > 4 else 6; print([(i, NAZ[i]) for i in (131, 136, 138, 153, 199, 200, 201)]); C = np.full((390, 600, 3), (110, 120, 90), float)
    for st in (1, 2, 3):
        for d in range(6): Z = np.full(C.shape[:2], -1.); scena(B+'/Ar/b-%s/' % NAZWA, EF, C, Z, 52+99*d, 80+128*(st-1), st, d, (4+7*d) % 36, kl, os.path.dirname(os.path.abspath(__file__))+'/wzor/Vehicles/'+('w-a-gun', 'w-a-mmb', 'w-a-lg')[d % 3])
    write_png(OUT, upscale(C.clip(0, 255).astype(np.uint8), 3))
