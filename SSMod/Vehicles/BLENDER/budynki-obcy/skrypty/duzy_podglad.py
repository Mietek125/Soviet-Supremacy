"""duzy_podglad.py <katalog renderow> <katalog z paczek gry> <wynik.png> <kierunek>: rendery w czterokrotnej rozdzielczosci obok powiekszonych oryginalow USA (kolumny: oryginal, A, B, C)"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
from ow_sprites import *
R_, G_, OUT, d = sys.argv[1:5]; STY = os.environ.get('STYLE', 'ABC'); w = []; CH, CW, X0, Y0 = 205, 200, 97, 123
for b, u in (('magazyn', 'u-warehouse'), ('fabryka', 'u-factory')):
    p = '%s/Buildings/Us/b-%s/b-%s_%s' % (G_, u, u, d); f = read_gmz(p+'.gmz')[2]; c = np.full((CH, CW, 3), (104, 112, 80), np.uint8); paste(c, rgba(f, read_p16(p+'.p16', {0: (200, 40, 40)})), f[0][0]+X0, f[0][1]+Y0); r = [upscale(c, 4)]
    for s in STY:
        a = read_png('%s/%s_%s/%s_kolor.png' % (R_, s, b, d)).astype(float); y, x = (140-Y0)*4, (104-X0)*4; q = np.zeros((CH*4, CW*4, 4)); z = a[y:y+CH*4, x:x+CW*4]; q[:z.shape[0], :z.shape[1]] = z; al = q[..., 3:]/255; r.append((q[..., :3]*al+np.array((104, 112, 80))*(1-al)).astype(np.uint8))
    w.append(np.hstack(r))
write_png(OUT, np.vstack(w))
