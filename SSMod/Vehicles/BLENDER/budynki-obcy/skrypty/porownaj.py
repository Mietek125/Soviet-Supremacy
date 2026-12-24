"""porownaj.py <katalog renderow> <katalog z paczek gry> <wynik.png> [kierunek] [powiekszenie]: wiersze = magazyn i fabryka, kolumny = oryginal USA, A, B, C"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
import podglad; from podglad import *; AY = podglad.AY = 140
R_, G_, OUT = sys.argv[1:4]; STY = os.environ.get('STYLE', 'ABC'); d = int(sys.argv[4]) if len(sys.argv) > 4 else 0; k = int(sys.argv[5]) if len(sys.argv) > 5 else 3; KOL = (200, 40, 40); w = []
for b, u in (('magazyn', 'u-warehouse'), ('fabryka', 'u-factory')):
    p = '%s/Buildings/Us/b-%s/b-%s_%d' % (G_, u, u, d); f = read_gmz(p+'.gmz')[2]; r = []
    for i, a in enumerate([rgba(f, read_p16(p+'.p16', {0: KOL}))]+[klatka('%s/%s_%s' % (R_, s, b), d, KOL)[0] for s in STY]):
        c = np.full((205, 200, 3), (104, 112, 80), np.uint8); paste(c, a, *((f[0][0]+97, f[0][1]+123) if i == 0 else (97-AX, 123-AY))); r.append(c)
        if i: print(b, STY[i-1], staty(a, a[..., 3] > 0))
    w.append(np.hstack(r))
write_png(OUT, upscale(np.vstack(w), k))
