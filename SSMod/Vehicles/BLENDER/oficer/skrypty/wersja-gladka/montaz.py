"""Sklada rendery w arkusze. python montaz.py <katalog z klatkami> <katalog wyjsciowy>"""
import sys, os, glob, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *
H = os.path.dirname(os.path.abspath(__file__)); T, OUT = sys.argv[1:3]; CZ = sys.argv[3] if len(sys.argv) > 3 else 'widoki zblizenia stanie chod duzy'; P = H+'/../../../../../People'
def flat(p, bg=(112, 116, 108)):
    a = read_png(p).astype(float); k = a[..., 3:]/255; return (a[..., :3]*k+np.array(bg)*(1-k)).astype(np.uint8)
def lin(x): x = x/255.; return np.where(x <= .04045, x/12.92, ((x+.055)/1.055)**2.4)
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x*12.92, 1.055*x**(1/2.4)-.055)*255
def down(p, K=8, sharp=.5):
    a = read_png(p).astype(float); h, w = a.shape[:2]; al = a[..., 3:]/255
    f = lambda q: q.reshape(h//K, K, w//K, K, -1).mean((1, 3))
    A = f(al); C = srgb(f(lin(a[..., :3])*al)/np.maximum(A, 1e-4)); m = A[..., 0] > .5
    if sharp:   # wyostrzenie tylko z pikseli postaci
        s = np.zeros_like(C); n = np.zeros(m.shape+(1,))
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1): mm = np.roll(m, (dy, dx), (0, 1))[..., None]; s += np.roll(C, (dy, dx), (0, 1))*mm; n += mm
        C = C+sharp*(C-s/np.maximum(n, 1))
    g = C.mean(-1, keepdims=True); C = g+(C-g)*1.25      # nasycenie jak w paletach z 2000 r.
    return np.dstack([np.clip(C, 0, 255), m*255]).astype(np.uint8)
if 'widoki' in CZ and glob.glob(T+'/v_przod.png'): write_png(OUT+'/podglad_widoki.png', np.hstack([flat(T+'/v_%s.png' % n) for n in ('przod', '34przod', 'bok_lewy', '34tyl', 'tyl', 'bok_prawy')]))
if 'duzy' in CZ and glob.glob(T+'/w_a_01.png'): write_png(OUT+'/chod_podglad.png', np.vstack([np.hstack([flat(T+'/w_%s_%02d.png' % (n, f)) for f in (1, 5, 9, 13)]) for n in 'abc']))
if 'zblizenia' in CZ and glob.glob(T+'/z_gora.png'):
    z = [flat(T+'/z_%s.png' % n) for n in ('gora', 'barki', 'pas', 'nogi')]; write_png(OUT+'/zblizenia.png', np.vstack([np.hstack(z[:2]), np.hstack(z[2:])]))
if ('stanie' in CZ or 'chod' in CZ) and glob.glob(T+'/g_0_G_01.png'):
    B = read_gmz(P+'/r-m-sol.gmz'); pal = read_p16(P+'/r-m-sol.p16', {0: SIDE, 1: SKIN}); HD = read_gmz(P+'/m-1head.gmz'); hp = read_p16(P+'/m-1head.p16', {0: (96, 48, 48), 1: SKIN, 2: HAIR, 3: SKIN, 4: SKIN, 5: SKIN, 6: SKIN})
    piv = {}; [piv.update(json.load(open(f))) for f in glob.glob(T+'/pivot_*.json')]
    BG = (90, 100, 80); AX, AY = 32, 56; blank = lambda: np.full((72, 64, 3), BG, np.uint8); lum = []
    def orig(d, k, head=True):
        c = blank(); f = B[d*86+k]; pt = f[0]; paste(c, rgba(f, pal), AX+pt[0], AY+pt[1])
        if head: h = HD[head_frame(d, k)]; paste(c, rgba(h, hp), AX+pt[2]+h[0][0], AY+pt[3]+h[0][1])
        return c
    def off(d, n, head=True):
        c = blank(); s = down(T+'/g_%d_%s.png' % (d, n)); paste(c, s, 0, 0); q = piv['%d_%s' % (d, n)]
        if n == 'G_01': i, _ = decode(B[d*86]); lum.append((pal[i[i > 0]].mean().round(1), s[s[..., 3] > 0][:, :3].mean().round(1), (s[..., 3] > 0).any(1).nonzero()[0][[0, -1]]-AY, (B[d*86][0][1], B[d*86][0][1]+B[d*86][2]-1), q, B[d*86][0][2:5]))
        if head: h = HD[head_frame(d)]; paste(c, rgba(h, hp), AX+q[0]+h[0][0], AY+q[1]+h[0][1])
        return c
    if 'stanie' in CZ:
     R = [np.hstack([f(d) for d in range(6)]) for f in (lambda d: orig(d, 0), lambda d: off(d, 'G_01'), lambda d: orig(d, 0, False), lambda d: off(d, 'G_01', False))]
     for l in lum[:6]: print('jasnosc oryg/oficer', l[0], l[1], 'pion y', l[2], l[3], 'glowa', l[4], l[5])
     A = np.vstack(R); write_png(OUT+'/porownanie_skala_gry_x4.png', upscale(A, 4)); write_png(OUT+'/porownanie_skala_gry_1x.png', A[:144])
    if 'chod' in CZ: write_png(OUT+'/chod_skala_gry_x3.png', upscale(np.vstack([np.vstack([np.hstack([orig(d, 8+k) for k in range(0, 16, 2)]), np.hstack([off(d, 'C_%02d' % (k+1)) for k in range(0, 16, 2)])]) for d in (1, 3, 5)]), 3))
