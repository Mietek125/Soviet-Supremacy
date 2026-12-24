"""przy_fabryce.py <katalog z Buildings/Us z gry (fabryka)> <katalog z nowym Buildings> <wynik.png> [ident] [klatka dobudowki] [klatka fabryki] [katalog efektow]: dobudowka we wszystkich 5 miejscach fabryki, tak jak liczy je Ubases.get_ext_pos.
Dobudowka w kierunku d ma fabryke po stronie heksu nr d (0 = prawo-gora, 1 = prawo, dalej zgodnie z zegarem)."""
import sys; from dodaj_do_gry import *; from ow_sprites import *
from podglad_dymu import gms_czyt
ST = [(2, 3, 5), (4, 3, 1), (1, 4, 4), (5, 4, 2), (3, 4, 0)]; HX = [(14, -18), (28, 0), (14, 18), (-14, 18), (-28, 0), (-14, -18)]
SPR, NOW, OUT = sys.argv[1:4]; ID = sys.argv[4] if len(sys.argv) > 4 else 'u-rockettower'; KL, KF = (int(sys.argv[i]) if len(sys.argv) > i else j for i, j in ((5, 3), (6, 3))); EFK = sys.argv[7] if len(sys.argv) > 7 else None
def rysuj(C, G_, kat, id_, d, st, cx, cy, cien):
    b = '%s/b-%s/b-%s_%d' % (kat, id_, id_, d)
    fr = read_gmz(b+'.gmz'); st = min(st, len(fr)-1)
    if cien: x, y, s = gms_czyt(b+'.gms', st); yy, xx = np.nonzero(s); C[yy+y+cy, xx+x+cx] *= .55; return
    f = fr[st]; i, z = decode(f); a = rgba(f, read_p16(b+'.p16', {0: (30, 60, 220)})); yy, xx = np.nonzero(i); Y, X = yy+f[0][1]+cy, xx+f[0][0]+cx; g = Y+z[yy, xx]/GLEB*KZ; ok = g >= G_[Y, X]; C[Y[ok], X[ok]] = a[yy[ok], xx[ok], :3]; G_[Y[ok], X[ok]] = g[ok]
w = []
for F in range(6):
    C = np.full((470, 560, 3), (110, 120, 90), float); G_ = np.full(C.shape[:2], -1.); cx, cy = 280, 250; L = [(SPR, 'r-factory' if ID.startswith('r-') else 'u-factory', F, KF, cx, cy)]
    for a, n, o in ST: h = HX[(F+a) % 6]; L.append((NOW, ID, (F+o) % 6, KL, cx+h[0]*n, cy+h[1]*n))
    for c in (True, False):
        for q in L: rysuj(C, G_, *q, c)
    w.append(C)
write_png(OUT, np.vstack([np.hstack(w[:3]), np.hstack(w[3:])]).clip(0, 255).astype(np.uint8))
