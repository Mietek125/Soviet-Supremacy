"""Render/*.png -> efects/missiles/russian_rocket_long.gmz + .p16. python spakuj.py <katalog wyjsciowy>
Klatka gry i = nos pod katem i*5 stopni (0 = gora ekranu); w pliku .blend ten sam kierunek ma klatka i-6.
Kolor strony = pierscien przy dyszy (maska z .blend), jak na rakietach wyrzutni w-r-rocket, i pola szachownicy przy nosie (na zyczenie Mietka).
Potem uruchomic ../../_inne/ogien-rakiet/ogien_rakiet.py zapisz (przesuwa rakiete tak, zeby ogien byl za dysza)."""
import sys, os; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from gm_zapis import *; from gm_zapis import _blk
from ow_sprites import read_gmz, decode
N = 'russian_rocket_long'; kl = []
def plotno(n, i):      # 256x224 -> plotno 4x, punkt (0,0,0) modelu w punkcie zaczepienia
    q = read_png(os.path.join(T, 'Render', 'model_%04d%s.png' % ((i-6) % 72, n))); c = np.zeros((SH*K, SW*K, 4), np.uint8); h, w = q.shape[:2]; y, x = AY*K-112, AX*K-128
    if q.shape[2] == 3: q = np.dstack([q, np.full((h, w), 255, np.uint8)])
    c[y:y+h, x:x+w] = q; return _blk(c)
for i in range(72):
    c, b = plotno('', i), plotno('s', i); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .45; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
    s = m & (((b[..., 1] > 128) & (b[..., 0] < 128)).mean(2) >= .4); st = np.clip(np.rint(4+(rgb@LUM)*.075), 0, 23).astype(int)+1; kl.append(dict(rgb=np.clip(rgb, 0, 255), m=m, s=s, st=st))
rampa = np.zeros(25, '<u2'); g = np.arange(24); rampa[1:] = (g*31//23) << 11
p16 = paleta(kl, rampa); O = sys.argv[1]; z = np.ones(kl[0]['m'].shape, np.uint8)
plik(os.path.join(O, N+'.gmz'), 'Z', [gmz(indeksy(f, p16), z, (0, 0, 0)) for f in kl]); open(os.path.join(O, N+'.p16'), 'wb').write(p16.tobytes())
F = read_gmz(os.path.join(O, N+'.gmz')); assert len(F) == 72
print('pikseli koloru strony na klatke', min(int(f['s'].sum()) for f in kl), max(int(f['s'].sum()) for f in kl), 'odcienie', min(int(f['st'][f['s']].min()) for f in kl if f['s'].any()), max(int(f['st'][f['s']].max()) for f in kl if f['s'].any()))
