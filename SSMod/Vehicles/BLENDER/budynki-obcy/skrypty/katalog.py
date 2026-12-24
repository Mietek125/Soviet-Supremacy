"""katalog.py <katalog renderow> <wynik.png> <kierunek> <kolumny> budynki...: duze obrazki (2x skala gry) w siatce, bez podpisow"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
from ow_sprites import *
R_, OUT = sys.argv[1:3]; d, N = map(int, sys.argv[3:5]); w = []; T = np.array((104, 112, 80.))
for b in sys.argv[5:]:
    a = read_png('%s/%s/%d_kolor.png' % (R_, b, d)).astype(float); a = a.reshape(440, 2, 480, 2, 4); al = a[..., 3:]/255; a = (a[..., :3]*al+T*(1-al)).mean((1, 3)); y, x = (140-120)*2, (104-95)*2; c = a[y:y+400, x:x+380]; f = np.zeros((44, 380, 3))+(28, 32, 48); w.append(np.vstack([f, c]))
while len(w) % N: w.append(np.vstack([np.zeros((44, 380, 3))+(28, 32, 48), np.zeros((400, 380, 3))+T]))
write_png(OUT, np.vstack([np.hstack(w[i:i+N]) for i in range(0, len(w), N)]).round().astype(np.uint8))
