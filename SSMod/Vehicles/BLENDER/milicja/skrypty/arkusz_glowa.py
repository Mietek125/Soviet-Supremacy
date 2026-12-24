"""python -B arkusz_glowa.py : rendery/milicja_gra_komplet_x4.png z plikow gry (nie zrzut ekranu): RU, AM, AR po dwie plci; RU w kaszkietach, reszta ze zwykla glowa z gry"""
from ow_sprites import *
SK, WL, CZ = (200, 150, 110), (90, 60, 30), (92, 96, 103); PE = '../../../../People/'
def wiersz(n):
    ka = n[0] == 'r'; pl = n[2]; N = 'do-gry/%s-mil' % n; B = read_gmz(N+'.gmz'); bp = read_p16(N+'.p16', {0: SIDE, 1: SK}); h_ = 'do-gry/glowa-kaszkiet-'+pl if ka else PE+('m-1head' if pl == 'm' else 'w-1head'); H = read_gmz(h_+'.gmz')
    hp = read_p16(h_+'.p16', {0: CZ if ka else (96, 48, 48), 1: SK, 2: CZ if ka else WL, 3: SK, 4: WL, 5: SK, 6: SK})
    def kl(d, i):
        c = np.full((66, 96, 3), (110, 112, 100), np.uint8); f = B[d*86+i]; p = f[0]; ib, db = decode(f); Z = np.zeros((66, 96), int)-99; y, x = np.nonzero(ib); Y, X = y+50+p[1], x+48+p[0]; c[Y, X] = bp[ib[y, x]]; Z[Y, X] = db[y, x]
        h = H[head_frame(d, i)]; ih, dh = decode(h); y, x = np.nonzero(ih); Y, X = y+50+p[3]+h[0][1], x+48+p[2]+h[0][0]; q = dh[y, x].astype(int)+p[4] >= Z[Y, X]; c[Y[q], X[q]] = hp[ih[y[q], x[q]]]; return c[:, 14:82] if i < 50 else c
    return np.hstack([kl(d, i) for d, i in [(d, 0) for d in range(6)]+[(2, 12), (4, 40), (3, 50), (2, 61)]])
write_png('rendery/milicja_gra_komplet_x4.png', upscale(np.vstack([wiersz(n) for n in ('r-m', 'r-f', 'u-m', 'u-f', 'a-m', 'a-f')]), 4))
