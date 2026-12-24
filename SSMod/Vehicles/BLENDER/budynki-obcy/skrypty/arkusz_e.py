"""arkusz_e.py <katalog renderow> <katalog z paczek gry> <wynik.png> <kierunek> <kolumny> <powiekszenie> budynek[=wzor-z-gry[:klatka]] ...: pary oryginal | nowy, w skali gry"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
import podglad; from podglad import *; AY = podglad.AY = 140
R_, G_, OUT = sys.argv[1:4]; d, N, k = map(int, sys.argv[4:7]); KOL = (200, 40, 40); w = []
for q in sys.argv[7:]:
    b, _, u = q.partition('='); u, _, n = u.partition(':'); c = np.full((190, 390 if any('=' in z for z in sys.argv[7:]) else 200, 3), (104, 112, 80), np.uint8)
    if u: p = '%s/Buildings/%s/b-%s/b-%s_%d' % (G_, {'u': 'Us', 'a': 'Ar'}[u[0]], u, u, d); f = read_gmz(p+'.gmz'); f = f[min(int(n or 2), len(f)-1)]; paste(c, rgba(f, read_p16(p+'.p16', {0: KOL})), f[0][0]+90, f[0][1]+120)
    a = klatka('%s/%s' % (R_, b), d, KOL)[0]; paste(c, a, (285 if c.shape[1] > 200 else 97)-AX, 120-AY); w.append(c); m_ = a[..., 3] > 0; yy, xx = np.nonzero(m_); print(b, (xx.min()-AX, yy.min()-AY, xx.max()-AX, yy.max()-AY), 'brzeg' if m_[0].any() or m_[-1].any() or m_[:, 0].any() or m_[:, -1].any() else '')
while len(w) % N: w.append(np.full_like(w[0], (104, 112, 80)))
write_png(OUT, upscale(np.vstack([np.hstack(w[i:i+N]) for i in range(0, len(w), N)]), k))
