"""pokaz.py <mod> <gra> <wynik.png> <siatka 0|1> <ident>...: budynki z gotowych plikow moda (gotowy, w pracy) w 6 kierunkach; siatka rysuje heksy SHAPE i wejscia"""
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
from ow_sprites import *
from podglad_dymu import gms_czyt
M, OUT, SI = sys.argv[1], sys.argv[2], int(sys.argv[3]); txt = open(M+'/Data/GameInit/buildings.txt', 'rb').read().decode('latin1'); W = []
def hx(dx, dw, d):
    import math; X, Y = 28*(dx-dw/2), -28*3**.5/2*dw; a = math.radians(-60*d); X, Y = X*math.cos(a)-Y*math.sin(a), X*math.sin(a)+Y*math.cos(a); return round(X), round(-Y*18/(28*3**.5/2))
for n in sys.argv[4:]:
    w = []; s = re.search(r'BUILDING +\d+ *\r?\n(?:(?![ \t]*BUILDING +\d).*\n)*?[ \t]*IDENT +%s[ \r\n]' % n, txt).group(); hexy = [[int(q) for q in re.search(k+r' +\d+ +(.*)', s).group(1).split()] for k in ('SHAPE', 'ENTRANCES')]
    for d in range(6):
        b = '%s/Buildings/Ru/b-%s/b-%s_%d' % (M, n, n, d); f = read_gmz(b+'.gmz')[3]; c = np.full((240, 270, 3), (104, 112, 80), np.uint8); x, y, m = gms_czyt(b+'.gms', 3); yy, xx = np.nonzero(m); Y, X = yy+y+160, xx+x+105; ok = (Y < 240) & (X < 270) & (X >= 0) & (Y >= 0); c[Y[ok], X[ok]] = c[Y[ok], X[ok]]*.55; paste(c, rgba(f, read_p16(b+'.p16', {0: (200, 40, 40)})), 105+f[0][0], 160+f[0][1])
        if SI:
            for h, k in zip(hexy, ((255, 255, 0), (0, 255, 255))):
                for i in range(0, len(h), 2): x, y = hx(h[i], h[i+1], d); c[160+y-1:160+y+2, 105+x-1:105+x+2] = k
        w.append(c)
    W += [np.hstack(w[:3]), np.hstack(w[3:])]
write_png(OUT, upscale(np.vstack(W), 2))
