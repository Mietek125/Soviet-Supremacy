"""wiazka.py: wiazka ladujaca z Wiezy Tesli, po jednym pliku na strone (Efects/tesla/beam0-9.gma), kolor z sides.txt
klatki 1-120 (gra liczy od 1): odcinek wyladowania, 5 dlugosci (DL) x 24 kierunki co 7.5 st. (dy w dol ekranu)
klatki 121-126: rozblysk na wiezy, 127-132: iskry na pojezdzie.  Numery uzywa TESLABEAM w lua/particles/main.lua"""
import os, re, struct, math, numpy as np
DL = (10, 15, 20, 26, 32)

KOL = [np.array([95, 150, 255])]   # kolor poswiaty, ustawia go zapis plikow

def pole(r, odl, mocr, moch, szh):
    # odl: funkcja (x, y) -> odleglosc od iskry; bialy rdzen + poswiata w kolorze strony; 4x4 probki na piksel
    n = 2 * r + 1; o = (np.arange(4) + .5) / 4 - .5
    x = (np.arange(n) - r)[:, None] + o
    X, Y = np.meshgrid(x.ravel(), x.ravel()); d = odl(X, Y)
    rdz = np.clip(mocr - d, 0, 1); hal = moch * np.exp(-(d / szh) ** 2)
    A = rdz + (1 - rdz) * hal; sr = lambda v: v.reshape(n, 4, n, 4).mean((1, 3))
    a = sr(A); t = sr(rdz) / np.maximum(a, 1e-6)
    kol = KOL[0] * (1 - t[..., None]) + (KOL[0] * .12 + 255 * .88) * t[..., None]
    return a, kol

def odc(ax, ay, bx, by):
    def f(X, Y):
        vx, vy = bx - ax, by - ay; q = np.clip(((X-ax)*vx + (Y-ay)*vy) / max(vx*vx + vy*vy, 1e-6), 0, 1)
        return np.hypot(X - ax - q*vx, Y - ay - q*vy)
    return f

def klatka(a, kol):
    k = np.rint(a * 8).astype(int); ys, xs = np.nonzero(k); r = a.shape[0] // 2
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    # gra dodaje kolor do tla * (8 - krycie) / 8, wiec kolor musi byc juz pomnozony przez krycie (inaczej kanaly sie przepelniaja)
    c = kol.clip(0, 255).astype(int); c = ((c[..., 0] >> 3) * k // 8) << 11 | ((c[..., 1] >> 2) * k // 8) << 5 | (c[..., 2] >> 3) * k // 8
    b = bytearray(); pusto = 0
    for kk, cc in zip(k[y0:y1, x0:x1].ravel(), c[y0:y1, x0:x1].ravel()):
        if kk and pusto:
            while pusto: b.append(min(pusto, 127)); pusto -= min(pusto, 127)
        if kk: b += bytes((128 | int(kk),)) + struct.pack('<H', int(cc))
        else: pusto += 1
    while pusto: b.append(min(pusto, 127)); pusto -= min(pusto, 127)
    return struct.pack('<HhhHHI', 4, x0 - r, y0 - r, x1 - x0, y1 - y0, len(b)) + bytes(b)

def klatki():
    rng = np.random.default_rng(7); K = []
    for L in DL:
        for d in range(24):
            w = math.radians(d * 7.5); x, y = math.cos(w) * L / 2, math.sin(w) * L / 2
            K.append(klatka(*pole(int(L / 2) + 8, odc(-x, -y, x, y), 1.25, .55, 3.0)))
    for zas, ile, szh in ((9, 5, 5.5), (12, 7, 4.5)):
        for _ in range(6):
            f = [lambda X, Y: np.hypot(X, Y) - .8]
            for i in range(ile):
                w = (i + rng.random()) * 2 * math.pi / ile; r = zas * rng.uniform(.5, 1); mx, my = (rng.uniform(-2, 2, 2) + (math.cos(w) * r / 2, math.sin(w) * r / 2))
                f += [odc(0, 0, mx, my), odc(mx, my, math.cos(w) * r, math.sin(w) * r)]
            K.append(klatka(*pole(20, lambda X, Y: np.min([g(X, Y) for g in f], 0), .95, .5, szh * .6)))
    return K

if __name__ == '__main__':
    M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
    for s, k in re.findall(r'SIDE\s+(\d+).*?\bCOLOR\s+([0-9a-fA-F]{6})', open(M + '/Data/GameInit/sides.txt', encoding='latin1').read(), re.S):
        c = np.array([int(k[4:], 16), int(k[2:4], 16), int(k[:2], 16)], float)   # w pliku BGR
        c -= c.min() * .45; KOL[0] = c / c.max() * 255                            # zywszy i jasny odcien
        K = klatki(); open(M + '/Efects/tesla/beam%s.gma' % s, 'wb').write(b'\xffGMA\0\0A' + struct.pack('<H', len(K)) + b''.join(K)); print(s, KOL[0].astype(int), len(K), 'klatek')
