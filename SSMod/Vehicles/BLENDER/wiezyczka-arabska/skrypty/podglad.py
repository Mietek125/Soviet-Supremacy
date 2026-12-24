"""python podglad.py <katalog renderow> <wynik>: sklada podstawe, glowice i oryginalne bronie jak w grze, obok oryginalny bunkier arabski, i mierzy kontrast"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sklad import *
SW, SH, AX, AY, K = 192, 208, 96, 164, 4; LUM = np.array([.3, .59, .11]); KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5; Z_BRONI = 36
blk = lambda q: q.reshape(SH, K, SW, K, -1).swapaxes(1, 2).reshape(SH, SW, K*K, -1).astype(np.float32)
def klatka(kat, n, kol=(190, 30, 30), ostrz=.6):
    c = blk(read_png('%s/%s_kolor.png' % (kat, n))); g = blk(read_png('%s/%s_dane.png' % (kat, n))); al = c[..., 3:]/255; m = al.mean(2)[..., 0] > .42; rgb = (c[..., :3]*al).sum(2)/np.maximum(al.sum(2), 1e-6)
    p = np.pad(rgb*m[..., None], ((1, 1), (1, 1), (0, 0))); w = np.pad(m*1., 1); roz = lambda q: sum(q[1+i:q.shape[0]-1+i, 1+j:q.shape[1]-1+j] for i in (-1, 0, 1) for j in (-1, 0, 1)); sr = roz(p)/np.maximum(roz(w), 1)[..., None]
    rgb = np.clip(rgb+ostrz*(rgb-sr), 0, 255); s = m & ((g[..., 1] > 128).mean(2) >= .45); L = rgb@LUM; k = np.clip(np.rint(6+L*.19), 0, 23).astype(int); rgb = np.where(s[..., None], ramp(kol)[k], rgb); z = np.where(g[..., 3] > 128, g[..., 0], 0).max(2).astype(float)
    return np.dstack([rgb, m*255.]).astype(np.uint8), m, s, z
def zloz(kat, d, i, bron=None, kol=(190, 30, 30)):      # warstwy z zaslanianiem wg wysokosci piksela
    A, B = klatka(kat, 'p%02d' % d, kol), klatka(kat, 'g%02d' % i, kol); y = (np.arange(SH)-AY)[:, None]
    bl = lambda z: z*KY+(y+z*KZ)/KY*KZ         # im wieksze, tym blizej kamery
    wez = B[1] & (~A[1] | (bl(B[3]) >= bl(A[3])-.5)); o = A[0].copy(); o[wez] = B[0][wez]; L = [((-AX, -AY), o, 0, 0)]
    if bron: w = read_gmz(P('Vehicles/'+bron+'.gmz'))[i]; t = np.radians(60-10*i); px, py = -np.cos(t), -np.sin(t); L.append((w[0], rgba(w, read_p16(P('Vehicles/'+bron+'.p16'), {0: kol})), int(round(px)), int(round(-py*KY-Z_BRONI*KZ))))
    return L
if __name__ == '__main__':
    kat, wy = sys.argv[1:3]; A = 'Buildings/Ar/b-a-bunker/'; it = []
    for b in (None, 'w-a-gun', 'w-a-rocket'):
        it += [comp(A+'b-a-bunker_0', A+'a-a-bunker_1_0', b and 'Vehicles/'+b, h) for h in (6, 14, 18)]+[zloz(kat, 0, h, b) for h in (6, 14, 18)]
    sheet(it, 6, 100, 100, wy+'_porownanie.png', 4)
    if os.path.exists(kat+'/p05_dane.png'):
        sheet([zloz(kat, d, (6*d+14) % 36, b, k) for b, k in ((None, (190, 30, 30)), ('w-a-gun', (30, 60, 220)), ('w-a-gg', (220, 180, 20))) for d in range(6)], 6, 100, 100, wy+'_kierunki.png', 4)
        it = [comp(A+'b-a-bunker_0', A+'a-a-bunker_1_0', None, 14)]+[[fr(P('Buildings/Ar/%s/%s_0' % (q, q)), 3)+(0,)] for q in ('b-a-breastworks', 'b-a-solarpower')]; it[1:] = [[(l[0][0], l[0][1], 0, 0)] for l in it[1:]]; sheet([zloz(kat, 0, 14), zloz(kat, 0, 14, 'w-a-gun')]+it, 5, 100, 110, wy+'_w_skali.png', 1)
    for n in ('p00', 'g06', 'g14', 'g18'): a, m, s, z = klatka(kat, n); b = a.copy(); b[s] = 0; stats(n, b); print('   kolor strony %.1f%%' % (100*s.sum()/m.sum()))
    if os.path.exists(kat+'/duzy_przod.png'):
        r = []
        for q in ('przod', 'bok', 'tyl'): d = read_png(kat+'/duzy_%s.png' % q).astype(float); al = d[..., 3:]/255; r.append(d[..., :3]*al+np.array([92, 96, 88])*(1-al))
        write_png(wy+'_model.png', np.hstack(r))
