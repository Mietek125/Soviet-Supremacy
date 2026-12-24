"""porownaj.py <render ref.png> <wynik.png>: obrazek Mietka (wygladzony) obok renderu w tym samym ujeciu"""
import sys, numpy as np; from ow_sprites import *
a = read_png('obrazek_mietka.png')[..., :3].max(2).astype(float); k = np.exp(-np.linspace(-2.2, 2.2, 29)**2/2); k /= k.sum(); k2 = np.exp(-np.linspace(-2, 2, 11)**2/2); k2 /= k2.sum()
b = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, a); b = np.apply_along_axis(lambda v: np.convolve(v, k2, 'same'), 1, b); b = (np.clip(b/np.percentile(b, 99.5), 0, 1)**.75*255)[::2, ::2]
r = read_png(sys.argv[1]).astype(float); m = r[..., 3:]/255; r = r[..., :3]*m; g = r@[.3, .59, .11]; g = np.clip(g/np.percentile(g[g > 5], 98), 0, 1)*255; h = min(len(b), len(g)); w = min(b.shape[1], g.shape[1])
write_png(sys.argv[2], np.hstack([np.dstack([q[:h, :w]]*3) for q in (b, g)]))
