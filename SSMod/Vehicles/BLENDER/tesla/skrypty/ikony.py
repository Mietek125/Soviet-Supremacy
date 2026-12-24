"""ikony.py [--zapisz]: ikony wiezy (213) i silnika Tesli (214) w arkuszach Interface/SGUI/<nacja>/buttons.png (41x41, 5 stanow) i Buttons_Small.png (28x28).
Tlo guzika = mediana innych ikon tej nacji, kolory znaku z ikony 64. Zmienia tylko te dwa pola; podglad: ikony_podglad.png"""
import sys, os, shutil, time; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))
from ow_sprites import *
NR = (213, 214); Q = 8
def plansza(n): g = (np.arange(n*Q)+.5)/Q*41/n; return np.meshgrid(g, g)
def odc(X, Y, a, b, r): a, b = np.array(a, float), np.array(b, float); d = b-a; t = (((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d)).clip(0, 1); return np.hypot(X-a[0]-t*d[0], Y-a[1]-t*d[1]) < r
def elip(X, Y, cx, cy, a, b): return ((X-cx)/a)**2+((Y-cy)/b)**2 < 1
def lam(X, Y, p, r): return np.any([odc(X, Y, p[i], p[i+1], r) for i in range(len(p)-1)], 0)
def pros(X, Y, x0, y0, x1, y1): return (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
def wieza(X, Y):
    z = elip(X, Y, 20.5, 10, 8.6, 3.5) & ~elip(X, Y, 20.5, 9.4, 4, 1.1)
    for k in range(5): z |= pros(X, Y, 17.2-k*.35, 14.6+k*3, 23.8+k*.35, 16.6+k*3)
    z |= lam(X, Y, [(16.4, 14), (11.4, 30)], .75) | lam(X, Y, [(24.6, 14), (29.6, 30)], .75) | pros(X, Y, 10, 30, 31, 32.6) | pros(X, Y, 8, 33.6, 33, 35.4)
    return z | lam(X, Y, [(10.6, 11.4), (7.6, 15), (10, 16), (6.4, 21)], .8) | lam(X, Y, [(30.4, 11.4), (33.4, 15), (31, 16), (34.6, 21)], .8)
def silnik(X, Y):
    z = pros(X, Y, 7.5, 17, 33.5, 33) & ~pros(X, Y, 10, 19.5, 31, 30.5); z |= pros(X, Y, 11, 13, 30, 15.6) | pros(X, Y, 18.4, 9.4, 22.6, 13) | elip(X, Y, 20.5, 7.8, 5.6, 2.2)
    for c in (14.2, 26.8):
        for k in range(4): z |= pros(X, Y, c-2.4, 21+k*2.4, c+2.4, 22.6+k*2.4)
    return z | lam(X, Y, [(17.4, 22), (20, 25.6), (21, 23.4), (23.6, 28)], .85)
def maska(f, n): return f(*plansza(n)).reshape(n, Q, n, Q).mean((1, 3))
def nakladka(tlo, m, ciemny, jasny):      # znak z wypuklym brzegiem i ukosnym przejsciem kolorow
    n = len(m); y, x = np.mgrid[:n, :n]; t = ((x+y)/(2*n)).clip(0, 1)*1.5-.25; k = ciemny+(jasny-ciemny)*t.clip(0, 1)[..., None]; p = np.pad(m, 1); rel = (p[1:-1, 1:-1]-p[:-2, :-2])-(p[1:-1, 1:-1]-p[2:, 2:]); k = k*(1+.3*rel[..., None])
    r = tlo.astype(float).copy(); cn = np.pad(m, ((1, 0), (1, 0)))[:-1, :-1]*(1-m)*.3; r[..., :3] *= (1-cn)[..., None]; r[..., :3] = r[..., :3]*(1-m[..., None])+k*m[..., None]; return r
def tlo_guzika(c, k, nac):      # znak jest ciemniejszy od jasnego guzika i jasniejszy od ciemnego, wiec tlo to jasny albo ciemny kraniec ikon
    if nac == 'Amer': return np.zeros(c.shape[1:])
    L = c[..., :3]@np.array([.3, .59, .11]); o = np.argsort(L, 0); n = len(c); u = slice(n*70//100, n*92//100) if k in (1, 2, 4) else slice(n*8//100, n*30//100); r = np.take_along_axis(c, o[u][..., None], 0).mean(0); r[..., 3] = np.median(c[..., 3], 0); return r
if __name__ == '__main__':
    ZAP = '--zapisz' in sys.argv; pod = []; kop = T+'/kopie/ikony_'+time.strftime('%Y%m%d_%H%M%S')
    for nac in ('Rus', 'Amer', 'Arab'):
        p, ps = ('%s/Interface/SGUI/%s/%s' % (M, nac, q) for q in ('buttons.png', 'Buttons_Small.png')); a, s = read_png(p).copy(), read_png(ps).copy(); cell = lambda i, k: (slice(i % 85*41, i % 85*41+41), slice(i//85*205+k*41, i//85*205+k*41+41))
        for i in NR: assert '--nadpisz' in sys.argv or (a[cell(i, 0)][..., 3].max() == 0 and (s[i*28:i*28+28, :, 3] > 0).sum() < 12), 'pole %d zajete (%s); --nadpisz' % (i, nac)
        wz = [i for i in range(170) if (a[cell(i, 1)][..., 3].mean() > 180) == (a[cell(64, 1)][..., 3].mean() > 180) and i not in (2, 3, 4, 5)]
        for k in range(5):
            tlo = tlo_guzika(np.array([a[cell(i, k)] for i in wz], float), k, nac); q = a[cell(64, k)].astype(float); L = np.abs(q[..., :3]*q[..., 3:]/255-tlo[..., :3]*tlo[..., 3:]/255).sum(-1); sr = L[10:31, 10:31] > (150 if nac != 'Amer' else 60); px = q[10:31, 10:31][sr][:, :3]; px = px[np.argsort(px@np.array([.3, .59, .11]))]; n = len(px); ciemny, jasny = px[n//20:n//5].mean(0), px[n*7//10:n*19//20].mean(0)
            if k == 3: ciemny, jasny = zap3
            if k == 0: zap3 = (ciemny, jasny); tlo0 = tlo
            if k == 3: tlo = tlo0
            for i, f in zip(NR, (wieza, silnik)):
                r = nakladka(tlo, maska(f, 41), ciemny, jasny)
                if k == 3: v = a[cell(64, 3)].astype(float); g = (v[..., 1] > v[..., 0]+30) & (v[..., 1] > v[..., 2]+20); r[g] = v[g]
                al = tlo[..., 3]/255; m = maska(f, 41); pusto = al < .1; r[pusto, :3] = nakladka(np.zeros((41, 41, 4)), np.ones((41, 41)), ciemny, jasny)[pusto, :3]; r[..., 3] = np.maximum(al, m)*255
                if nac == 'Amer' and k in (2, 4): po = np.pad(m, 3); po = np.mean([po[3+i:44+i, 3+j:44+j] for i in range(-3, 4) for j in range(-3, 4)], 0); po = (po*3).clip(0, 1); r[..., :3] = r[..., :3]*m[..., None]+np.array([16., 66, 48])*(1-m[..., None]); r[..., 3] = np.maximum(m, po*.85)*255
                r[..., 3][g if k == 3 else np.zeros((41, 41), bool)] = 255; a[cell(i, k)] = r.clip(0, 255).round().astype(np.uint8)
        w = np.concatenate([s[i*28:i*28+28] for i in range(20, 170)]); w = w[w[..., 3] > 200][:, :3].astype(float); w = w[np.argsort(w.sum(1))]; n = len(w)
        for i, f in zip(NR, (wieza, silnik)):
            m = maska(f, 28); t = nakladka(np.zeros((28, 28, 4)), np.ones((28, 28)), w[n//5:n*2//5].mean(0), w[n*3//5:n*4//5].mean(0)); obr = np.pad(m, 1); obr = np.max([obr[1+i:29+i, 1+j:29+j] for i in (-1, 0, 1) for j in (-1, 0, 1)], 0) if nac != 'Amer' else m; t[..., :3] = t[..., :3]*m[..., None]+w[n//25:n//10].mean(0)*(1-m[..., None]); t[..., 3] = obr*255; s[i*28:i*28+28] = t.clip(0, 255).round().astype(np.uint8)
        bg = lambda q: (q[..., :3]*(q[..., 3:]/255.)+np.array([90, 90, 90])*(1-q[..., 3:]/255.)).astype(np.uint8)
        pod.append(np.vstack([np.hstack([bg(np.hstack([a[cell(i, k)] for k in range(5)])), np.pad(bg(s[i*28:i*28+28]), ((6, 7), (6, 7), (0, 0)))]) for i in (*NR, 64)]))
        if ZAP:
            os.makedirs(kop+'/'+nac); [shutil.copy2(z, kop+'/'+nac) for z in (p, ps)]; write_png(p, a); write_png(ps, s); assert (read_png(p) == a).all() and (read_png(ps) == s).all()
    write_png(T+'/rendery/ikony_podglad.png', upscale(np.vstack(pod), 4)); print('zapisane' if ZAP else 'proba')
