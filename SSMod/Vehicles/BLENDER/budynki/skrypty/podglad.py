"""Zmniejsza rendery do skali gry i sklada podglad. python podglad.py <katalog renderow> -> slownik klatek (rgb, maska, strona, wysokosc)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *
W, H, AX, AY, K = 240, 220, 104, 156, 4; blk = lambda q: q.reshape(H, K, W, K, -1).swapaxes(1, 2).reshape(H, W, K*K, -1).astype(np.float32); LUM = np.array([.3, .59, .11])
def klatka(kat, d, kol=(30, 60, 220), ostrz=.6):
    c = blk(read_png('%s/%d_kolor.png' % (kat, d))); g = blk(read_png('%s/%d_dane.png' % (kat, d))); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .42; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
    p = np.pad(rgb*m[..., None], ((1, 1), (1, 1), (0, 0))); w = np.pad(m*1., 1); roz = lambda q: sum(q[1+i:q.shape[0]-1+i, 1+j:q.shape[1]-1+j] for i in (-1, 0, 1) for j in (-1, 0, 1)); sr = roz(p)/np.maximum(roz(w), 1)[..., None]      # lekkie wyostrzenie
    rgb = np.clip((rgb+ostrz*(rgb-sr)-7)*1.03, 0, 255); s = m & ((g[..., 1] > 128).mean(2) >= .45); r = ramp(kol); L = rgb@LUM; k = np.clip(np.rint(10+L*.12), 0, 23).astype(int); rgb = np.where(s[..., None], r[k], rgb); z = np.where(g[..., 3] > 128, g[..., 0], 0).max(2)
    return np.dstack([rgb, m*255.]).astype(np.uint8), m, s, z
def staty(rgb, m): L = rgb[m][:, :3].astype(float)@LUM; return 'lum %.0f sd %.0f p5/25/50/75/95 %s rgb %s' % (L.mean(), L.std(), np.percentile(L, [5, 25, 50, 75, 95]).round(), rgb[m][:, :3].mean(0).round())
