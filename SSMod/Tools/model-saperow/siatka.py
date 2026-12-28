"""siatka.py <prefiks -fal> <wyj.png> <klatki>: chmura punktow klatki z boku (przod w lewo), z przodu i z gory (przod w gore) na siatce co 0.25 m; grubsze linie co 1 m. Ustaw NACJA i PLEC."""
import sys; from chmura import *; from ow_sprites import write_png
M, W, H1, H2 = 200, 400, 380, 460        # 200 px na metr; x, y: -1..1 (z gory y od -1.5 do .8)
def obraz(P, C):
    out = []
    for w in range(3):
        H = H2 if w == 2 else H1; im = np.full((H, W, 3), (92, 104, 82), np.uint8)
        h = P[:, 1]+(1.3 if w == 0 else 0) if w == 0 else P[:, 0]+1; v = (1.5+P[:, 1]) if w == 2 else 1.88-P[:, 2]; o = P[:, 0]*-1 if w == 0 else -P[:, 1] if w == 1 else P[:, 2]
        for k in np.argsort(o):
            a, b = int(h[k]*M), int(v[k]*M)
            if 0 <= a < W-4 and 0 <= b < H-4: im[max(0, b-3):b+4, max(0, a-3):a+4] = C[k]
        for g in np.arange(-2, 2.01, .25):
            t = 2 if abs(g-round(g)) < .01 else 1; q = (255, 255, 0) if abs(g) < .01 else (190, 190, 190) if t == 2 else (130, 140, 120)
            a = int((g+(1.3 if w == 0 else 1))*M); b = int(((1.5+g) if w == 2 else 1.88-g)*M)
            if 0 <= a < W: im[::2, a:a+t] = q
            if 0 <= b < H: im[b:b+t, ::2] = q
        im[:, -2:] = 0; out.append(im)
    return np.vstack(out)
if __name__ == '__main__': write_png(sys.argv[2], np.hstack([obraz(*chmura(sys.argv[1], int(k))[:2]) for k in sys.argv[3].split(',')]))
