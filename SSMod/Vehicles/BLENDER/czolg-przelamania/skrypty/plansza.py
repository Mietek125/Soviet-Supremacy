"""plansza.py: zbiorczy podglad dla Mietka (obrazek i model w tym samym ujeciu, podwozie z przodu i z tylu)"""
import numpy as np; from ow_sprites import *
def na_tle(p, t=(96, 104, 72)): a = read_png(p).astype(float); m = a[..., 3:]/255; return (a[..., :3]*m+np.array(t)*(1-m)).astype(np.uint8)
o = read_png('obrazek_mietka.png')[::2, ::2, :3]; r = na_tle('rendery/ref/ref.png', (12, 12, 12)); h = min(len(o), len(r)); g = np.hstack([o[:h], r[:h]])
d = np.hstack([na_tle('rendery/duze/duzy_%s.png' % n)[130:850] for n in ('przod', 'tyl')]); w = min(g.shape[1], d.shape[1]); write_png('rendery/plansza.png', np.vstack([g[:, :w], d[:, :w]]))
