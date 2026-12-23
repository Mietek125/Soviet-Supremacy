"""rendery/*.png -> american_artillery_shell.gmz + .p16. python spakuj.py <katalog wyjsciowy> <podglad.png>"""
import sys, os; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from gm_zapis import *; from gm_zapis import _blk
from ow_sprites import read_gmz, decode, read_p16, write_png, upscale
N = 'american_artillery_shell'; kl = []
for i in range(72):
    c = _blk(read_png(os.path.join(T, 'rendery', '%02d.png' % i))); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .45
    rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6); kl.append(dict(rgb=np.clip(rgb, 0, 255), m=m, s=np.zeros_like(m), st=np.zeros(m.shape, int)))
g = np.arange(25)*31//24; rampa = (g << 11 | (g*2) << 5 | g).astype('<u2'); rampa[0] = 0      # 1-24 (kolor strony) nieuzywane
p16 = paleta(kl, rampa); z = np.full(kl[0]['m'].shape, 2, np.uint8); O = sys.argv[1]; os.makedirs(O, exist_ok=True)
plik(os.path.join(O, N+'.gmz'), 'Z', [gmz(indeksy(f, p16), z, (0, 0, 0)) for f in kl]); open(os.path.join(O, N+'.p16'), 'wb').write(p16.tobytes())
F = read_gmz(os.path.join(O, N+'.gmz')); pal = read_p16(os.path.join(O, N+'.p16')); r = []; assert len(F) == 72 and os.path.getsize(os.path.join(O, N+'.p16')) == 512
for i, f in enumerate(F):
    I = decode(f)[0]; x, y = f[0][:2]; assert (I[I > 0] >= 25).all(); Y, X = np.nonzero(I); yy, xx = np.nonzero(I); u = (xx+x+.5)*np.sin(np.radians(i*5))-(yy+y+.5)*np.cos(np.radians(i*5))
    if i % 6 == 0: print(i, 'poz', f[0][:2], 'rozm', f[1:3], 'zasieg wzdluz lotu %.1f..%.1f' % (u.min(), u.max()))
    c = np.full((40, 40, 3), 110, np.uint8); c[20+y:20+y+I.shape[0], 20+x:20+x+I.shape[1]][I > 0] = pal[I][I > 0]; r.append(c)
write_png(sys.argv[2], upscale(np.concatenate([np.concatenate(r[k:k+12], 1) for k in range(0, 72, 12)]), 3))
