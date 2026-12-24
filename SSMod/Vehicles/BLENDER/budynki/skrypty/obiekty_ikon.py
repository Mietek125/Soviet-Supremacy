"""obiekty_ikon.py: same znaki ikon (bialy ksztalt, przezroczyste tlo) dla Mietka do recznego wstawienia na przyciski. Nie zmienia arkuszy gry.
Wynik: ikony_obiekty_2/<nazwa>_{28,41,820}.png; podglad: rendery/obiekty2_podglad.png. Znaki z gry i z SoS sa wyciete z arkuszy USA (stan 1), 820 = powiekszenie bez wygladzania."""
import os, sys
T0 = os.path.dirname(os.path.abspath(__file__)); TE = T0+'/../../tesla/skrypty'; sys.path.insert(0, TE)
from ikony import *
M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T0)))); SOS = os.path.dirname(M)+'/SoS'; OUT = T0+'/ikony_obiekty_2'; os.makedirs(OUT, exist_ok=True); os.makedirs(T0+'/rendery', exist_ok=True)
def wielo(X, Y, p):      # wielokat (parzystosc przeciec)
    z = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(p, p[1:]+p[:1]):
        if b != e: z ^= ((Y > b) != (Y > e)) & (X < (c-a)*(Y-b)/(e-b)+a)
    return z
def wiezyczka(X, Y, dx=0.):      # waska wieza z lewej, miejsce na piorun po prawej
    X = X-dx; z = elip(X, Y, 12.5, 9.5, 8, 3.6) & ~elip(X, Y, 12.5, 8.9, 3.6, 1.1)
    for k in range(5): z |= pros(X, Y, 9.9-k*.3, 14.4+k*3.1, 15.1+k*.3, 16.4+k*3.1)
    return z | lam(X, Y, [(8.6, 14), (5.4, 30)], .85) | lam(X, Y, [(16.4, 14), (19.6, 30)], .85) | pros(X, Y, 3.6, 30.2, 21.4, 32.6) | pros(X, Y, 2.4, 33.6, 22.6, 35.8)
PIOR = [(33.5, 5), (24.5, 19.5), (29.6, 19.5), (24, 36.5), (38, 16), (32.2, 16), (38.5, 5)]
def platek(X, Y):
    z = elip(X, Y, 20.5, 20.5, 2.6, 2.6)
    for i in range(6):
        t = np.radians(90+60*i); u, v = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)]); c = np.array([20.5, 20.5]); z |= odc(X, Y, c, c+16*u, 1.15)
        for r, d in ((6.5, 3.6), (10.6, 4.4)):
            for s in (-1, 1): z |= odc(X, Y, c+r*u, c+(r+d*.75)*u+s*d*v, .95)
    return z
def fiolka(X, Y):
    Y = (Y-20.5)/1.28+23.6; X = (X-20.5)/1.28+20.5; t = lambda x0, x1, yd, yg: (Y < yd) & (Y > yg) & (np.abs(X-20.5) < (x1-x0)/2*(Y-yg)/(yd-yg))
    z = pros(X, Y, 16.4, 12.4, 24.6, 14.2) | t(8.6, 32.4, 35, 10) & (Y > 20) | pros(X, Y, 17.6, 14, 23.4, 22); z &= ~(pros(X, Y, 19.2, 14.4, 21.8, 21) | t(12, 29, 33, 11.5) & (Y > 20.6) & (Y < 25.5))
    for x, y, r in ((17.4, 30.5, 1.5), (22.6, 28.4, 1.2), (24, 32, 1)): z &= ~elip(X, Y, x, y, r, r)
    return z
def test(X, Y):
    p = lambda *q: pros(X, Y, *q); w = 3
    z = p(4, 5, 15, 5+w) | p(8, 5, 11, 19) | p(18, 5, 21, 19) | p(18, 5, 28, 5+w) | p(18, 10.5, 26.5, 13.5) | p(18, 16, 28, 19) | p(31, 10.5, 37, 13.5)
    z |= p(9, 22, 19, 25) | p(9, 22, 12, 30.5) | p(9, 27.5, 19, 30.5) | p(16, 27.5, 19, 36) | p(9, 33, 19, 36)
    return z | p(22, 22, 32, 25) | p(25.5, 22, 28.5, 36)
R = {'wiezyczka_tesli': wiezyczka, 'wiezyczka_tesli_z_piorunem': lambda X, Y: wiezyczka(X, Y) | wielo(X, Y, PIOR), 'silnik_tesli': silnik, 'platek_sniegu': platek, 'fiolka': fiolka, 'TE-ST': test}
bialy = lambda m: np.dstack([np.full((*m.shape, 3), 255.), m.clip(0, 1)*255]).round().astype(np.uint8)
def duzy(f): g = (np.arange(1640)+.5)/40; X, Y = np.meshgrid(g, g); return f(X, Y).reshape(820, 2, 820, 2).mean((1, 3))
G = {k: {28: maska(f, 28), 41: maska(f, 41), 820: duzy(f)} for k, f in R.items()}
def z_arkusza(kat, maly, i):
    a, s = read_png(kat+'/buttons.png'), read_png(kat+'/'+maly); q = [a[i % 85*41:i % 85*41+41, i//85*205+41:i//85*205+82].astype(float), s[i*28:i*28+28, :28].astype(float)]; r = []
    for x in q: L = x[..., :3]@np.array([.3, .59, .11])*x[..., 3]/255; r.append((L/np.percentile(L[L > 20], 90)).clip(0, 1))
    return {41: r[0], 28: r[1], 820: r[0].repeat(20, 0).repeat(20, 1)}
A, B = M+'/Interface/SGUI/Amer', SOS+'/Interface/SGUI/Amer'
G['dlugie_rakiety'] = z_arkusza(A, 'Buttons_Small.png', 123)
for k, i in (('zebatki_automatyka', 179), ('konstrukcja_nosna', 180), ('dzialo_dlugolufowe', 182)): G[k] = z_arkusza(B, 'Buttons Small.png', i)
pod = []
for k, w in G.items():
    for n, m in w.items(): assert m.max() > .5, (k, n); write_png('%s/%s_%d.png' % (OUT, k, n), bialy(m))
    d = w[820][::4, ::4]; mm = np.zeros((60, 205)); mm[10:51, 40:81] = w[41]; mm[16:44, 120:148] = w[28]; pod.append(np.vstack([d, mm]))
while len(pod) % 5: pod.append(np.zeros_like(pod[0]))
q = np.vstack([np.hstack(pod[i:i+5]) for i in range(0, len(pod), 5)])[..., None]; write_png(T0+'/rendery/obiekty2_podglad.png', np.dstack([(q*np.array([255.]*3)+(1-q)*60), np.full(q.shape[:2], 255.)]).astype(np.uint8)); print(list(G))
