"""arkusz_etapow.py <katalog renderow> <wynik.png> <kierunek> <powiekszenie> budynki...: kazdy wiersz to klatki jednego budynku po kolei"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
import gm_zapis, budynki; gm_zapis.AY = 140; from gm_zapis import *; from ow_sprites import write_png, upscale
R_, OUT = sys.argv[1:3]; d, k = map(int, sys.argv[3:5]); W = []; T = (104, 112, 80); ET = ('B1', 'B2', 'B3', 'M1', 'M1W', 'M2', 'M2W', 'M3')
for b in sys.argv[5:]:
    w = []
    for e in ET:
        if not os.path.exists('%s/%s/p%02d_dane_%s.png' % (R_, b, d, e)): continue
        f = klatka(R_+'/'+b, 'p%02d' % d, e); c = np.full((SH, SW, 3), T, float); c[f['cien'] & ~f['m']] *= .55; c[f['m']] = f['rgb'][f['m']]; q = f['s']; c[q] = (f['rgb'][q]@LUM)[:, None]*np.array((2.2, .5, .45)); w.append(np.clip(c, 0, 255).astype(np.uint8)[24:204, 16:192])
    while len(w) < 7: w.append(np.full((180, 176, 3), T, np.uint8))
    W.append(np.hstack(w[:7]))
write_png(OUT, upscale(np.vstack(W), k))
