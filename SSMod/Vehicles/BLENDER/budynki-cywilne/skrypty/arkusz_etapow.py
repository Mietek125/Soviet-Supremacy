"""arkusz_etapow.py <katalog renderow> <wynik.png> <kierunek> <powiekszenie> budynki...: wiersz = klatki jednego budynku po kolei"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
import gm_zapis; gm_zapis.SW, gm_zapis.SH, gm_zapis.AX, gm_zapis.AY = 280, 240, 110, 160; from gm_zapis import *; from ow_sprites import write_png, upscale, ramp
R_, OUT = sys.argv[1:3]; d, k = map(int, sys.argv[3:5]); W = []; T = (104, 112, 80); rm = ramp((200, 40, 40))
for b in sys.argv[5:]:
    w = []
    for e in ('B1', 'B2', 'M1', 'M1W', 'M2', 'M2W', 'M3'):
        if not os.path.exists('%s/%s/p%02d_cien_%s.png' % (R_, b, d, e)): continue
        f = klatka(R_+'/'+b, 'p%02d' % d, e); c = np.full((SH, SW, 3), T, float); c[f['cien'] & ~f['m']] *= .55; c[f['m']] = f['rgb'][f['m']]; q = f['s']; c[q] = rm[f['st'][q]-1]; w.append(np.clip(c, 0, 255).astype(np.uint8)[:, 4:276])
    W.append(np.hstack(w))
write_png(OUT, upscale(np.vstack(W), k))
