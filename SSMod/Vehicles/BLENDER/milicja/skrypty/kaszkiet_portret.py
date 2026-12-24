"""Kaszkiet jako czesc portretu (warstwa VLASY, zestawy male i female): rysowany jak berety z gry, w kolorze "hat" z palety XichtEd (strefa 1), wlosy na skroni z baret2 (strefa 0).
python -B kaszkiet_portret.py          podglad i pliki w portret/<plec>-duzy (320x400, XichtEd) i portret/<plec>-gra (160x200)
python -B kaszkiet_portret.py zapisz   takze do moda (male, female) i do XICHTED/data_big gry (vla + cmp); czesc jest ostatnia, wiec stare numery czesci sie nie zmieniaja
Wspolrzedne w pikselach gry wzgledem punktu VLASY; rysunek powstaje w 2x."""
import sys, os; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE+'/../../_inne/portret-oficera'); from xr import *
R = HE+'/../../../..'; BIG = R+'/../../XICHTED/data_big/male'; NAZ = 'kaszkiet'; OX, OY, W, H = 100, 60, 150, 190; S = 2      # plotno: x -100..50, y -60..130 (na dole miejsce na wlosy)
Y, X = np.mgrid[0:H*S, 0:W*S]; X = (X+.5)/S-OX; Y = (Y+.5)/S-OY
def krzywa(P, n=14, zam=False):      # gladka krzywa przez punkty (Catmull-Rom)
    P = [np.array(p, float) for p in P]; o = []; m = len(P)
    for i in range(m if zam else m-1):
        a, b, c, d = [P[(i+k) % m] if zam else P[min(max(i+k, 0), m-1)] for k in (-1, 0, 1, 2)]
        for t in np.arange(n)/n: o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o if zam else o+[P[-1]])
def wnetrze(Q):
    r = np.zeros(X.shape, bool)
    for (x0, y0), (x1, y1) in zip(Q, np.roll(Q, -1, 0)):
        if y0 != y1: r ^= ((y0 > Y) != (y1 > Y)) & (X < (x1-x0)*(Y-y0)/(y1-y0)+x0)
    return r
def odl(Q, zam=False):      # odleglosc od lamanej i polozenie 0..1 wzdluz niej
    D = np.full(X.shape, 1e9); T = np.zeros(X.shape); E = list(zip(Q, np.roll(Q, -1, 0))) if zam else list(zip(Q, Q[1:]))
    for i, (a, b) in enumerate(E):
        d = b-a; t = np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/max(d@d, 1e-9), 0, 1); q = np.hypot(X-a[0]-t*d[0], Y-a[1]-t*d[1]); m = q < D; D[m] = q[m]; T[m] = ((i+t)/len(E))[m]
    return D, T
def rozm(a, n):
    for _ in range(n): a = (a*2+np.roll(a, 1, 0)+np.roll(a, -1, 0)+np.roll(a, 1, 1)+np.roll(a, -1, 1))/6
    return a
def kreski(fx, fy, ile=11, z=5):      # kreska olowka: szum rozciagniety wzdluz kierunku materialu
    r = np.random.default_rng(z); n = r.normal(size=X.shape); s = n.copy(); l = np.hypot(fx, fy)+1e-9; ux, uy = fx/l, fy/l; yy, xx = np.mgrid[0:H*S, 0:W*S]
    for k in range(1, ile):
        for g in (1, -1): s += n[np.clip(np.rint(yy+g*k*uy), 0, H*S-1).astype(int), np.clip(np.rint(xx+g*k*ux), 0, W*S-1).astype(int)]
    return s/s.std()
def wypukle(m, moc):      # poduszka (rownanie Poissona w obrysie): swiatlo z gory z lewej, bez ostrych granic
    c = m[::2, ::2]; h = np.zeros(c.shape)
    for _ in range(4000): h = (np.roll(h, 1, 0)+np.roll(h, -1, 0)+np.roll(h, 1, 1)+np.roll(h, -1, 1)+1)/4*c
    h = np.sqrt(h); yy, xx = (Y+OY)/1-.5, (X+OX)/1-.5; y0, x0 = np.clip(np.floor(yy).astype(int), 0, h.shape[0]-2), np.clip(np.floor(xx).astype(int), 0, h.shape[1]-2); u, w = yy-y0, xx-x0
    h = (h[y0, x0]*(1-u)*(1-w)+h[y0+1, x0]*u*(1-w)+h[y0, x0+1]*(1-u)*w+h[y0+1, x0+1]*u*w)*moc; h = rozm(h, 14); gy, gx = np.gradient(h, 1/S); return np.clip((.34*gx+.58*gy+.74)/np.sqrt(gx*gx+gy*gy+1), 0, 1)
GORA = krzywa([(-84, 19), (-90, 6), (-88, -12), (-77, -28), (-58, -39), (-34, -45), (-10, -45), (11, -40), (25, -30), (31, -18), (29, -9), (21, -5), (3, -5), (-18, -3), (-38, 3), (-58, 12), (-73, 19)], 14, True)
OPAS = krzywa([(-80, 12), (-82, 22), (-73, 24), (-61, 20), (-50, 15.5), (-38, 9), (-28, 5), (-28, -4), (-55, 4)], 10, True)
DASZ = krzywa([(-39, 2.5), (-40, 6), (-34, 9), (-20, 11), (-3, 11.5), (14, 10), (27, 6.5), (35, 1), (35.5, -2.5), (30, -7), (15, -9), (-10, -8)], 14, True)
def rysuj():
    V_ = np.zeros(X.shape); M = np.zeros(X.shape, bool); r = np.random.default_rng(3); gz = (-20., -44.)
    m = wnetrze(OPAS); V_[m] = (13+4*np.clip((14-abs(X+45))/30, 0, 1)+1.7*kreski(np.ones(X.shape), -.45*np.ones(X.shape), 8, 2))[m]; M |= m; d, _ = odl(krzywa([(-81, 20.6), (-73, 22.4), (-61, 18.6), (-50, 14.1), (-38, 7.6), (-28, 3.6)])); V_[m & (d < .5)] *= .62
    m = wnetrze(DASZ); dg, _ = odl(DASZ, True); k = kreski(np.ones(X.shape), -.12*np.ones(X.shape)-.004*X, 13, 8)
    u = np.clip((Y+4)/14, 0, 1); v = 12+17*np.exp(-((X-2)/20)**2)*np.exp(-((u-.45)/.30)**2)+4*np.exp(-((X+20)/12)**2)*u+2.0*k; dl, tl = odl(krzywa([(-40, 6), (-34, 9), (-20, 11), (-3, 11.5), (14, 10), (27, 6.5), (35, 1)])); v = np.where(dl < 1.1, 25+1.5*k, v); v = np.where((dl > 1.1) & (dl < 1.9), v*.6, v); V_[m] = v[m]; M |= m
    m = wnetrze(GORA); fx, fy = X-gz[0], (Y-gz[1])*1.25+6; k = kreski(fx, fy, 12, 5); L = wypukle(m, 1.25); v = 6+33*L**2.0
    for (P, sz, moc) in (([(-20, -44), (-46, -34), (-66, -14), (-74, 8), (-73, 19)], 6, 1), ([(-20, -44), (-28, -32), (-36, -16), (-38, 3)], 7, 1.1), ([(-20, -44), (-6, -36), (4, -22), (6, -5)], 7, 1.1), ([(-20, -44), (4, -40), (20, -30), (30, -17)], 5, .8)):      # szwy klinow: ciemna linia, obok zalamanie swiatla
        Q = krzywa(P); d, t = odl(Q); i = np.minimum((t*(len(Q)-1)).astype(int), len(Q)-2); tx = Q[i+1, 0]-Q[i, 0]; ty = Q[i+1, 1]-Q[i, 1]; b = np.sign(tx*(Y-Q[i, 1])-ty*(X-Q[i, 0])); w = np.clip(t*3, 0, 1)*moc
        v += w*(-6.5*np.exp(-(d/sz*1.6)**2)*(b > 0)+4.0*np.exp(-((d-2.6)/2.2)**2)*(b < 0)); v = np.where(d < .55, v*(1-.45*np.minimum(w, 1)), v)
    for P, sz, moc in (([(26, -10), (14, -15), (-4, -17)], 2.6, 8), ([(22, -7), (6, -10.5), (-14, -9)], 2.0, -8), ([(-24, -3), (-32, -10), (-46, -13)], 2.6, 6), ([(-40, 2), (-52, -1), (-64, -1)], 2.2, -7), ([(-60, 11), (-70, 6), (-78, -3)], 2.4, 5)):      # miekkie faldy przy szyciu
        d, t = odl(krzywa(P)); v += moc*np.exp(-(d/sz)**2)*np.sin(np.pi*np.clip(t*.8+.2, 0, 1))
    d, _ = odl(GORA, True); v += 2.3*k*(.5+v/40); v = np.where((d < 2.2) & (Y > -12), v*(.45+.25*d), v); v = np.where((d < .9), v*.7, v); V_[m] = v[m]; M |= m
    dd = np.hypot((X-gz[0])/4.6, (Y-gz[1]-.3)/2.1); g = dd < 1; V_[g] = (16+14*np.clip(.6-(X-gz[0])/7-(Y-gz[1])/3, 0, 1))[g]; V_[(dd >= 1) & (dd < 1.35) & (Y > gz[1])] *= .55; M |= g      # guzik
    cs = wnetrze(DASZ) & ~wnetrze(GORA); d, _ = odl(GORA, True); V_[cs] *= np.clip(.42+.16*d, 0, 1)[cs]; cs = wnetrze(OPAS) & ~wnetrze(GORA); V_[cs] *= np.clip(.5+.16*d, 0, 1)[cs]      # cien czapki na daszku i otoku
    V_ += r.normal(size=X.shape)*.8; return V_, M
def zapis(a, x0, y0): yy, xx = np.nonzero(a); s = slice(yy.min(), yy.max()+1), slice(xx.min(), xx.max()+1); return a[s].astype('u1'), (int(xx.min()+x0), int(yy.min()+y0))
def pol(v, m):      # zestaw gry: polowa rozmiaru
    f = lambda q: q.reshape(H, S, W, S).swapaxes(1, 2).reshape(H, W, S*S); n = f(m).sum(2); return f(v*m).sum(2)/np.maximum(n, 1), n >= 2
CZ = [dict(naz='kaszkiet', sx='male', wl='baret2', dx=0, dy=0, druh=5)]+[dict(naz=n, sx='female', wl=w, dx=42, dy=-59, druh=9) for n, w in (('kaszkiet', 'vlasy7'), ('kaszkiet_kr', 'vlasy16'), ('kaszkiet_dl', 'vlasy6'))]; PX, PY = 24, 30      # dx, dy: glowa kobieca lezy inaczej wzgledem punktu VLASY; druh = numer glowy na mapie (w-9head to nowa glowa z kaszkietem, wspolna dla trzech fryzur); wl = fryzura z gry pod czapka; PX, PY = zapas plotna po bokach i na dole na dlugie wlosy; nazwy plikow najwyzej 15 znakow, jak najdluzsze w grze
def wklej(im, ref, o, d):      # obrazek czesci na plotno czapki
    P = np.zeros(((H+PY)*o, (W+2*PX)*o), int); y, x = np.nonzero(im); Y_, X_ = y+ref[1]+(OY-d['dy'])*o, x+ref[0]+(OX+PX-d['dx'])*o; q = (Y_ >= 0) & (Y_ < (H+PY)*o) & (X_ >= 0) & (X_ < (W+2*PX)*o); assert (q | (Y_ < 0)).all(), 'wlosy poza plotnem'; P[Y_[q], X_[q]] = im[y[q], x[q]]; return P      # to, co nad plotnem, i tak zakrywa czapka
def maska(): return wnetrze(np.vstack([krzywa([(-96, 26), (-73, 21), (-61, 17), (-50, 12.5), (-38, 6), (-28, 5), (-10, 8), (14, 7), (26, 4), (46, 0)]), [(46, -56), (-96, -56)]]))      # maska: nad dolna krawedzia czapki nie widac glowy
def zrob(d, v, m, mk, st=None):      # st: maska miejsc w strefie 2 (np. futro), reszta czapki w strefie 1
    sx, NAZ = d['sx'], d['naz']
    v2, m2 = pol(v, m); _, k2 = pol(v, mk); st = np.zeros(m.shape, bool) if st is None else st; s2 = pol(st*1., m)[0] >= .5; kol = lambda v, m, s: np.where(m, 64+64*s+np.clip(np.rint(v), 2, 58), 0).astype(int); z = {}
    for nm, zest, (a, b), o in (('duzy', BIG[:-4]+sx, (kol(v, m, st), mk*10), S), ('gra', R+'/'+sx, (kol(v2, m2, s2), k2*10), 1)):
        a, b = (np.pad(q, ((0, PY*o), (PX*o, PX*o))) for q in (a, b)); P = Pak(zest); w = P.t['VLASY']['comp'][d['wl']]; q = {}; nad = b > 0; kon = a > 0
        if sx == 'male': q[2] = (P.img('VLASY', d['wl'], 2).copy(), w['ref'][2])
        else:
            L = {n: wklej(P.img('VLASY', d['wl'], n), w['ref'][n], o, d) for n in w['pic']}; L = {n: l*0 for n, l in L.items()} if d.get('bez') else L; cie = a > 0
            for k in range(1, 4*o): cie[k:] |= (a > 0)[:-k]
            f = np.where(cie & ~kon, .62, 1.); L = {n: np.where(nad & ~kon | (n < 4) & nad, 0, l) for n, l in L.items()}; L = {n: np.where(l > 0, (l & 192)+np.maximum((l & 63)*f, 1).astype(int), 0) for n, l in L.items()}      # wlosy tylko pod czapka, tuz pod nia w cieniu
            if d.get('okr', NAZ != 'kaszkiet'):      # zaokraglony brzeg wlosow z tylu glowy, tuz pod czapka
                yy, xx = np.mgrid[0:b.shape[0], 0:b.shape[1]]; yy = (yy+.5)/o-OY; xx = (xx+.5)/o-OX-PX; gr = np.where(yy < 43, -75-15*np.sqrt(np.clip((yy-17)/26, 0, 1)), -90-(yy-43)*.8); L = {n: np.where((xx < gr) & ~kon, 0, l) for n, l in L.items()}
            b = np.where((b > 0) | (L.get(4, a*0) > 0), 10, 0); a = np.where(kon, a, L[3]); q.update({n: zapis(L[n], (d['dx']-OX-PX)*o, (d['dy']-OY)*o) for n in (1, 2) if n in L and L[n].any()})
        q[3] = zapis(a, (d['dx']-OX-PX)*o, (d['dy']-OY)*o); q[4] = zapis(b, (d['dx']-OX-PX)*o, (d['dy']-OY)*o); z[nm] = q; os.makedirs(HE+'/portret/%s-%s' % (sx, nm), exist_ok=True)
        for n, (i, _) in q.items(): open(f'{HE}/portret/{sx}-{nm}/{NAZ}_s0{n}', 'wb').write(struct.pack('<BHH', 8, i.shape[1], i.shape[0])+i.tobytes())
        open(f'{HE}/portret/{sx}-{nm}/cmp_{NAZ}.txt', 'w', newline='').write(wpis(NAZ, q, d['druh']))
    return z
def wpis(NAZ, q, druh): return ''.join(l+'\r\n' for l in ['    COMP '+NAZ, '      SOURCE SSMod', '      CETNOST 0', '      DRUH %d' % druh, '      SIG BM']+['      PICFILE %d %s_s0%d' % (n, NAZ, n) for n in q]+['      REF %d   %d %d' % (n, *q[n][1]) for n in q]+['    END_OF_COMP'])
def instaluj(kat, NAZ, q, druh):      # dopisuje albo podmienia tylko czesc "kaszkiet" na koncu typu VLASY
    p = kat+'/cmp'; t = open(p, encoding='latin-1', newline='').read(); i = t.index('  TYP VOUSY'); j = t.rindex('  END_OF_TYP', 0, i); s = re.search(r'    COMP %s\r\n.*?END_OF_COMP\r\n' % NAZ, t, flags=re.S); a, b = s.span() if s else (j, j); open(p, 'w', encoding='latin-1', newline='').write(t[:a]+wpis(NAZ, q, druh)+t[b:])      # istniejaca czesc zostaje na swoim miejscu
    for n, (i, _) in q.items(): open(f'{kat}/vla/{NAZ}_s0{n}', 'wb').write(struct.pack('<BHH', 8, i.shape[1], i.shape[0])+i.tobytes())
def dodaj(P, NAZ, q): P.t['VLASY']['comp'][NAZ] = dict(pic={n: '' for n in q}, ref={n: q[n][1] for n in q}, body=[], orez=set()); old = P.img; P.img = lambda l, k, n: (q[n][0] if n in q else None) if (l, k) == ('VLASY', NAZ) else old(l, k, n); return P
def main(CZ, v, m, mk):
    for d in CZ:
        sx, NAZ = d['sx'], d['naz']; z = zrob(d, v, m, mk); KA = (R+'/'+sx, 'gra'), (BIG[:-4]+sx, 'duzy')
        if 'zapisz' in sys.argv:
            for kat, nm in KA: instaluj(kat, NAZ, z[nm], d['druh']); P = Pak(kat); assert all((P.img('VLASY', NAZ, n) == z[nm][n][0]).all() for n in z[nm]); print(sx, NAZ, nm, 'zapisane, odczyt zgodny')
            P = Pak(R+'/'+sx)
        else: P = dodaj(Pak(R+'/'+sx), NAZ, z['gra'])
        G = [q for q in gallery(R+'/Gallery/ru.xgl') if q['pak'] == sx] or [dict(q, BRYLE=dict(q['BRYLE'], c='zadne')) for g in ('sandnature', 'us', 'YakotichMod') for q in gallery(R+'/Gallery/%s.xgl' % g) if q['pak'] == sx][-3:]; K = [0x3D3630, 0x5A5A5A, 0x5E2F2F, 0x2B4A55, 0x385451, 0x2F2F5E, 0x5A5A5A, 0x281718]
        def kol(q, c): b = list(q['VLASY']['b']); b[1] = (c, 85); return dict(q['VLASY'], c=NAZ, b=b, pos=(0, 0), roz=(0, 0))
        C = [k for k in P.t['OBLICEJE']['comp'] if not k.endswith('c')]; al = [render(P, dict(q, OBLICEJE=dict(q['OBLICEJE'], c=c), VLASY=kol(q, K[i % 8]))) for i, c in enumerate(C) for q in [G[i % len(G)]]]
        png(HE+'/rendery/%s_portret_%s.png' % (NAZ, sx), sheet(al, 6, 2)); print(sx, NAZ, len(C), {k: {n: (i.shape, r) for n, (i, r) in v_.items()} for k, v_ in z.items()})
if __name__ == '__main__':
    main(CZ, *rysuj(), maska())
