"""python spakuj.py <katalog renderow> <katalog wyjsciowy>: american_rocket_long.gmz + .p16. Potem ../../_inne/ogien-rakiet/ogien_rakiet.py zapisz"""
import sys, os; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from gm_zapis import *; from gm_zapis import _blk
N = 'american_rocket_long'; kl = []; I, O = sys.argv[1:3]
for i in range(72):
    c, g = (_blk(read_png(os.path.join(I, '%02d_%s.png' % (i, n)))) for n in ('kolor', 'dane')); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .45; rgb = np.clip((c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6), 0, 255)
    s = m & ((g[..., 1] > 128).mean(2) >= .45); kl.append(dict(rgb=rgb, m=m, s=s, st=np.clip(np.rint(6+(rgb@LUM)*.19), 0, 23).astype(int)+1))
rampa = np.frombuffer(open(os.path.join(T, '..', '..', '..', '..', 'Vehicles', 'w-u-longrocket.p16'), 'rb').read(), '<u2')[:25]; p = paleta(kl, rampa); z = np.ones(kl[0]['m'].shape, np.uint8)
plik(os.path.join(O, N+'.gmz'), 'Z', [gmz(indeksy(f, p), z, (0, 0, 0)) for f in kl]); open(os.path.join(O, N+'.p16'), 'wb').write(p.tobytes()); print('kolor strony: pikseli', min(f['s'].sum() for f in kl), max(f['s'].sum() for f in kl))
