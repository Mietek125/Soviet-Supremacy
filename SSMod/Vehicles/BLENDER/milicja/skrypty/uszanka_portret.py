"""Uszanka jako czesc portretu (warstwa VLASY, zestawy male, female i ape): sukno w strefie 1 (kolor "hat"), futro w strefie 2 (nastepny kolor). Funkcje i zapis z kaszkiet_portret.py.
python -B uszanka_portret.py [zapisz]"""
import kaszkiet_portret as KP; from kaszkiet_portret import *
GLOWKA = krzywa([(-84, -8), (-85, -26), (-78, -40), (-58, -48), (-30, -51), (-4, -48), (16, -41), (25, -30), (27, -14), (0, -10), (-40, -8)], 14, True)
BOK = krzywa([(-39, -22), (-41, 0), (-43, 20), (-46, 40), (-52, 58), (-61, 70), (-70, 68), (-77, 54), (-85, 44), (-92, 36), (-94, 12), (-92, -12), (-86, -24), (-62, -27)], 12, True)
OTOK = krzywa([(-44, -24), (-24, -29), (0, -30), (20, -27), (33, -20), (37, -8), (33, 1), (16, 6), (-6, 8), (-26, 8), (-42, 7), (-47, -8)], 12, True)
DALSZY = krzywa([(8, -10), (30, -8), (35, 8), (34, 26), (29, 42), (22, 48), (14, 40), (8, 20)], 12, True)
def futro(V_, M, F, Q, kier, n, z, dl=9.):      # pasma wlosa: krotkie, zwezajace sie kreski ukladane z gory na dol, wychodza troche poza obrys
    m = wnetrze(Q); L = wypukle(m, 1.0); r = np.random.default_rng(z); V_[m] = (7+20*L**1.6)[m]; M |= m; F |= m; yy, xx = np.nonzero(m); k = r.choice(len(yy), n); k = k[np.argsort(-yy[k] if kier(0, 0)[1] < 0 else yy[k])]
    for i in k:
        x, y = xx[i]/S-OX, yy[i]/S-OY; a = np.array(kier(x, y), float)+r.normal(size=2)*.28; a /= np.hypot(*a); l = dl*r.uniform(.6, 1.2); w = (6+31*L[yy[i], xx[i]]**1.5)*r.choice([.55, .85, 1.05, 1.3], p=[.22, .28, .3, .2]); kr = r.normal()*.05
        for t in np.arange(0, l, .45):
            px, py = x+a[0]*t-a[1]*kr*t*t, y+a[1]*t+a[0]*kr*t*t; X_, Y_ = int((px+OX)*S), int((py+OY)*S)
            for g in ((0, 0), (1, 0)) if t < l*.5 else ((0, 0),):
                u, v = Y_+g[1], X_+g[0]
                if 0 <= u < H*S and 0 <= v < W*S: V_[u, v] = w*(.72+.5*t/l); M[u, v] = F[u, v] = True
def rysuj():
    V_ = np.zeros(X.shape); M = np.zeros(X.shape, bool); F = M.copy(); r = np.random.default_rng(3)
    m = wnetrze(GLOWKA); k = kreski(X+28, (Y+80)*1.2, 10, 5); v = 7+31*wypukle(m, 1.1)**1.8
    for P in ([(-30, -51), (-40, -42), (-46, -28), (-48, -10)], [(-30, -51), (-4, -45), (8, -34), (12, -14)]): d, _ = odl(krzywa(P)); v = v-3.5*np.exp(-(d/2.6)**2); v = np.where(d < .55, v*.6, v)      # szwy
    v += 2.0*k*(.5+v/40); db, _ = odl(BOK, True); do, _ = odl(OTOK, True); v *= np.clip(.42+.07*np.minimum(db, do), 0, 1); V_[m] = v[m]; M |= m
    futro(V_, M, F, BOK, lambda x, y: (-.25-.012*(x+68), 1.), 2600, 4); cs = wnetrze(BOK) & ~wnetrze(OTOK); d, _ = odl(OTOK, True); V_[cs] *= np.clip(.5+.09*d, 0, 1)[cs]      # cien otoku na nauszniku
    futro(V_, M, F, OTOK, lambda x, y: (.022*(x+4), -1.), 2300, 6, 8.); V_ += r.normal(size=X.shape)*.6; return V_, M, F
def maska(): return wnetrze(np.vstack([[(-91, 34), (-78, 48), (-70, 62), (-61, 64), (-54, 54), (-49, 38), (-46, 20), (-44, 5), (-26, 5.5), (-6, 5), (16, 3), (32, -2), (46, -8)], [(46, -58), (-98, -58), (-98, 20)]]))
CZ = [dict(naz='uszanka', sx='male', wl='baret2', dx=0, dy=0, druh=6), dict(naz='uszanka', sx='female', wl='vlasy10', dx=42, dy=-59, druh=7, okr=False), dict(naz='uszanka', sx='ape', wl='vlas3', dx=0, dy=-26, druh=4, okr=False)]
if __name__ == '__main__':
    v, m, f = rysuj(); vd, md, fd = np.zeros(X.shape), np.zeros(X.shape, bool), np.zeros(X.shape, bool); futro(vd, md, fd, DALSZY, lambda x, y: (.2, 1.), 700, 9); vd *= .62; zr = KP.zrob
    def zrob(d, v, m, mk):
        z = zr(d, v, m, mk, f)
        for nm, o, (a, b) in (('duzy', S, (vd, md)), ('gra', 1, pol(vd, md))):      # drugi nausznik widoczny za twarza: obrazek 1; vlasy10 mieszcza sie w szerokosci futra
            q = z[nm]; a = np.pad(np.where(b, 128+np.clip(np.rint(a), 2, 58), 0).astype(int), ((0, PY*o), (PX*o, PX*o))); x0, y0 = (d['dx']-OX-PX)*o, (d['dy']-OY)*o
            if 1 in q: i, (x, y) = q[1]; w = np.zeros(a.shape, int); w[y-y0:y-y0+i.shape[0], x-x0:x-x0+i.shape[1]] = i; a = np.where(a > 0, a, w)
            if d['sx'] == 'male': q.pop(2)
            q[1] = zapis(a, x0, y0); z[nm] = dict(sorted(q.items())); kat = HE+'/portret/%s-%s' % (d['sx'], nm)
        return z
    KP.zrob = zrob; KP.main(CZ, v, m, maska())
