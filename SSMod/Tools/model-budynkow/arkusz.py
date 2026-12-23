"""python arkusz.py <katalog renderow> <screen.png> <skala screena> <x,y punktu zaczepienia na screenie> <wynik> -> <wynik>_porownanie.png i <wynik>_6_kierunkow.png"""
import sys; from podglad import *
kat, scr, sk, xy, wy = sys.argv[1:6]; sk = float(sk); x0, y0 = map(int, xy.split(',')); T = (100, 108, 74); SW, SH, SY = map(int, (sys.argv[6] if len(sys.argv) > 6 else '90,170,138').split(','))
s = read_png(scr)[..., :3]; h, w = s.shape[:2]; a = klatka(kat, int(sys.argv[7]) if len(sys.argv) > 7 else 0)[0]; yy = np.floor((np.arange(h)-y0)/sk).astype(int)+AY; xx = np.floor((np.arange(w)-x0)/sk).astype(int)+AX
n = np.full((h, w, 3), T, np.uint8); ok = (yy >= 0) & (yy < H); ox = (xx >= 0) & (xx < W); q = a[yy.clip(0, H-1)][:, xx.clip(0, W-1)]; m = (q[..., 3] > 0) & ok[:, None] & ox[None]; n[m] = q[..., :3][m]
write_png(wy+'_porownanie.png', upscale(np.hstack([s, n]), 4))
r = []
for d in range(6): c = np.full((SH, SW, 3), T, np.uint8); paste(c, klatka(kat, d)[0], SW//2-AX, SY-AY); r.append(c)
write_png(wy+'_6_kierunkow.png', upscale(np.vstack([np.hstack(r[:3]), np.hstack(r[3:])]), 4))
