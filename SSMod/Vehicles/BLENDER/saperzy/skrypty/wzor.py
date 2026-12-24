"""Arkusze oryginalnych zolnierzy (6 wersji): stanie w 6 kierunkach i wybrane klatki, z doklejona glowa."""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from ow_sprites import *
PE = HE+'/../../../../People/'; NAC = ('u-m', 'a-m', 'r-m', 'u-f', 'a-f', 'r-f'); BG = (92, 104, 82)
R = {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN}
def cel(F, pal, HD, hp, d, i, W=56, H=64, ax=28, ay=52, head=True):
    c = np.full((H, W, 3), BG, np.uint8); f = F[d*86+i]; pt = f[0]; paste(c, rgba(f, pal), ax+pt[0], ay+pt[1])
    if head: h = HD[head_frame(d, i)]; paste(c, rgba(h, hp), ax+pt[2]+h[0][0], ay+pt[3]+h[0][1])
    return c
def zest(n): g = 'm-1head' if n[2] == 'm' else 'w-1head'; return read_gmz(PE+n+'-sol.gmz'), read_p16(PE+n+'-sol.p16', {0: SIDE, 1: SKIN}), read_gmz(PE+g+'.gmz'), read_p16(PE+g+'.p16', R)
if __name__ == '__main__':
    for g in (NAC[:3], NAC[3:]):
        write_png(HE+'/wzor/stanie_%s.png' % g[0][2], upscale(np.vstack([np.hstack([cel(*zest(n), d, 0) for d in range(6)]) for n in g]), 5))
    for n in NAC:
        z = zest(n); print(n, len(z[0]), [z[0][d*86][0][2:8] for d in (0, 3)], 'fal', len(read_gmz(PE+n+'-sol-fal.gmz')))
        write_png(HE+'/wzor/pozy_%s.png' % n, upscale(np.vstack([np.hstack([cel(*z, d, i, 72, 64, 36, 50) for i in range(r, r+11)]) for d in (1, 3) for r in (0, 25, 49, 60, 74)]), 2) if n in ('u-m', 'r-m') else upscale(np.hstack([cel(*z, 3, i, 72, 64, 36, 50) for i in (0, 12, 28, 52, 77, 82)]), 3))
