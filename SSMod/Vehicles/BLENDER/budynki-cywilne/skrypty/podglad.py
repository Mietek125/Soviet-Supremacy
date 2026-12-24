"""podglad.py <katalog renderow> <wynik.png> <powiekszenie> <budynek>...: 6 kierunkow w skali gry; bez etapu czyta pliki <d>_kolor.png"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
import gm_zapis; gm_zapis.SW, gm_zapis.SH, gm_zapis.AX, gm_zapis.AY = 280, 240, 110, 160; from gm_zapis import *; from gm_zapis import _blk; from ow_sprites import write_png, upscale, ramp
R_, OUT, k = sys.argv[1], sys.argv[2], int(sys.argv[3]); T = (104, 112, 80); W = []; rm = ramp((200, 40, 40))
for b in sys.argv[4:]:
    w = []
    for d in range(6):
        p = '%s/%s/%d_kolor.png' % (R_, b, d)
        if not os.path.exists(p): continue
        c, g = _blk(read_png(p)), _blk(read_png(p.replace('kolor', 'dane'))); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .42; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
        q = np.pad(rgb*m[..., None], ((1, 1), (1, 1), (0, 0))); z = np.pad(m*1., 1); roz = lambda q: sum(q[1+i:q.shape[0]-1+i, 1+j:q.shape[1]-1+j] for i in (-1, 0, 1) for j in (-1, 0, 1)); rgb = np.clip((rgb+.6*(rgb-roz(q)/np.maximum(roz(z), 1)[..., None])-7)*1.03, 0, 255)
        s = m & ((g[..., 1] > 128).mean(2) >= .45); rgb = np.where(s[..., None], rm[np.clip(np.rint(10+(rgb@LUM)*.12), 0, 23).astype(int)], rgb); o = np.full((SH, SW, 3), T, float); o[m] = rgb[m]; w.append(o.astype(np.uint8)[6:234, 0:220])
    W += [np.hstack(w[:3]), np.hstack(w[3:])] if len(w) == 6 else [np.hstack(w)]
write_png(OUT, upscale(np.vstack(W), k))
