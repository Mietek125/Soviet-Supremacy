"""Stroje na portretach (warstwa SATY) dla klas piechoty: gogle bazukarza, maska gazowa, zamkniety helm. Klasa bierze czesc przez CLOTHES w people.txt.
python -B portret_klas.py : pliki w portret/<zestaw>-gra (160x200) i portret/<zestaw>-duzy (XichtEd, 320x400), wpisy cmp_*.txt i podglad rendery/portret_klas_*.png. Rysunek we wspolrzednych portretu 160x200, w 2x."""
import sys, os; HP = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HP+'/../../milicja/skrypty'); ARG = sys.argv[1:]; import kaszkiet_portret as kp; from kaszkiet_portret import *
W, H, S = 210, 240, 2; ZX, ZY = 25, 10; kp.W, kp.H, kp.OX, kp.OY = W, H, ZX, ZY;      # plotno z zapasem, bo portrety sa poprzesuwane
Y, X = np.mgrid[0:H*S, 0:W*S]; X = (X+.5)/S-ZX; Y = (Y+.5)/S-ZY; kp.X, kp.Y = X, Y; J = np.ones(X.shape)
class Obraz:
    def __init__(s): s.v = np.zeros(X.shape); s.m = np.zeros(X.shape, bool); s.st = np.zeros(X.shape, int)
    def daj(s, m, v, st=0): s.v[m] = np.broadcast_to(v, X.shape)[m]; s.m |= m; s.st[m] = st
    def linia(s, P, g, k=.4, sw=0.):      # ciemna linia, obok niej jasna krawedz
        d, _ = odl(krzywa(P)); m = s.m & (d < g); s.v[m] *= k
        if sw: d, _ = odl(krzywa(P)+[.9*g+.7, .9*g+.7]); m = s.m & (d < g*.8); s.v[m] += sw
    def cien(s, m, g, k=.45):      # cien rzucany wokol czesci na to, co juz narysowane
        a = rozm(np.roll(np.roll(m, int(g*S*.6), 0), int(g*S*.3), 1)*1., int(g*g*3)+1); s.v = np.where(s.m & ~m, s.v*(1-(1-k)*np.clip(a*1.3, 0, 1)), s.v)
def el(cx, cy, rx, ry, kat=0): c, q = np.cos(np.radians(kat)), np.sin(np.radians(kat)); x, y = X-cx, Y-cy; return np.hypot((x*c+y*q)/rx, (-x*q+y*c)/ry)
def soczewka(o, cx, cy, rx, ry, kat=0, st=0):      # metalowa oprawa i ciemne szklo z ukosnym blaskiem
    e = el(cx, cy, rx, ry, kat); m = e < 1; o.cien(m, 2.5); li = np.clip(.5-(X-cx)/rx*.35-(Y-cy)/ry*.6, 0, 1); o.daj(m, 12+34*li**1.4); o.daj(e < .88, 9+20*(1-li)); g = e < .76; u = (X-cx)/rx+(Y-cy)/ry*.55
    v = 5+7*np.clip((Y-cy)/ry+.4, 0, 1)+26*np.exp(-((u+.38)/.13)**2)+16*np.exp(-((u+.06)/.06)**2); o.daj(g, v); o.v[(e > .74) & (e < .80)] = 3; o.v[(e > .985) & (e < 1.04) & o.m] *= .5
def pasek(o, P, g, st=0):
    d, _ = odl(krzywa(P)); m = d < g; o.cien(m, 2); o.daj(m, 15+8*(1-(d/g)**2)+1.5*kreski(J, .3*J, 6, 4), st); o.v[m & (d > g-.7)] *= .55
def maska_gazowa():
    o = Obraz(); r = np.random.default_rng(3)
    for P in ([(62, 78), (52, 71), (43, 64), (36, 57)], [(56, 104), (51, 103), (47, 102), (42, 101)], [(64, 134), (57, 131), (51, 126), (47, 119)]): pasek(o, P, 2.6)
    for x, y in ((59, 78), (55, 104), (62, 133)): o.daj(el(x, y, 4.2, 3.6) < 1, 24+8*(1-el(x, y, 4.2, 3.6)))
    m = wnetrze(krzywa([(62, 73), (78, 69), (98, 69), (115, 71), (124, 77), (128, 88), (126, 101), (127, 113), (128, 126), (124, 141), (115, 153), (102, 159), (86, 155), (72, 145), (62, 131), (56, 113), (55, 95), (57, 82)], 14, True))
    L = wypukle(m, 1.1); o.cien(m, 3); v = 6+25*L**1.7+1.1*kreski(J, .8*J, 5, 6); o.daj(m, v); d, _ = odl(krzywa([(62, 73), (78, 69), (98, 69), (115, 71), (124, 77), (128, 88), (126, 101), (127, 113), (128, 126), (124, 141), (115, 153), (102, 159), (86, 155), (72, 145), (62, 131), (56, 113), (55, 95), (57, 82)], 14, True), True)
    o.v = np.where(m & (d > 2.4) & (d < 3.2), o.v*.55, o.v); o.v = np.where(m & (d < 2.4), o.v+4, o.v); o.v = np.where(m & (d < .7), o.v*.5, o.v)      # obrzeze gumy
    for P, sz, moc in (([(99, 78), (100, 92), (104, 104)], 3, 11), ([(70, 112), (80, 116), (90, 124)], 3, -6), ([(68, 118), (78, 124), (86, 133)], 2.6, 6), ([(104, 103), (112, 108), (121, 109)], 3, 7), ([(74, 140), (84, 146), (96, 150)], 3, 6), ([(66, 106), (76, 110), (92, 109)], 2.4, 6)):
        d, t = odl(krzywa(P)); o.v = np.where(m, o.v+moc*np.exp(-(d/sz)**2)*np.sin(np.pi*np.clip(t*.8+.1, 0, 1)), o.v)
    soczewka(o, 80, 92, 15.5, 14.5); soczewka(o, 115, 91, 10.5, 14, 4)
    # filtr: walec wychodzacy w przod i w dol, z gwintem i dziurkowanym czolem
    ax, ay, bx, by = 104, 130, 117, 142; cz = np.zeros(X.shape, bool)
    for i in range(27):
        t = i/26; e = el(ax+(bx-ax)*t, ay+(by-ay)*t, 15+1.2*(t > .35), 14.5+1.2*(t > .35), 0); m_ = e < 1; cz |= m_
        if i == 0: o.cien(e < 1.1, 4, .35)
        li = np.clip(.55-(X-(ax+(bx-ax)*t))/18*.55-(Y-(ay+(by-ay)*t))/18*.45, 0, 1); o.daj(m_, (7+27*li**1.5)*(.6 if i in (3, 6, 9, 12, 20) else 1))
    e = el(bx, by, 16.2, 15.7); m_ = e < 1; li = np.clip(.62-(X-bx)/40-(Y-by)/34, 0, 1); o.daj(m_, 11+22*li); o.v[(e > .93) & m_] += 8; o.v[(e > .80) & (e < .86)] *= .5; o.v[(e > .97) & (e < 1.03) & o.m] *= .55
    for a in range(-3, 4):
        for b in range(-3, 4):
            x, y = bx+a*3.6+(b % 2)*1.8, by+b*3.3
            if el(x, y, .1, .1).min() >= 0 and np.hypot((x-bx)/16.2, (y-by)/15.7) < .68: q = np.hypot(X-x, Y-y) < 1.05; o.v[q] = 3; q = (np.hypot(X-x-.4, Y-y-.4) < 1.3) & ~(np.hypot(X-x, Y-y) < 1.05); o.v[q] += 5
    o.v += r.normal(size=X.shape)*.8; return o
def helm():
    o = Obraz(); r = np.random.default_rng(5)
    os = wnetrze(krzywa([(30, 82), (13, 96), (8, 124), (6, 150), (14, 176), (76, 184), (138, 176), (148, 150), (147, 122), (145, 94), (143, 72), (128, 56)], 12, True)); o.daj(os, 5+16*wypukle(os, 1.)**1.6+1.0*kreski(.15*J, J, 9, 11))      # oslona karku: chowa dluzsze wlosy
    kol = wnetrze(np.vstack([krzywa([(-22, 186), (-4, 172), (12, 158), (34, 151), (60, 152), (84, 158), (108, 159), (130, 153), (150, 158), (164, 168), (182, 184)]), [(182, 232), (-22, 232)]])); L = wypukle(kol, 1.); o.cien(kol, 3); o.daj(kol, 7+26*L**1.6+1.2*kreski(J, .1*J, 9, 7)); o.linia([(-4, 180), (14, 168), (36, 161), (62, 162), (86, 168), (110, 169), (132, 163), (152, 168), (164, 176)], .8, .45, 5)
    OB = krzywa([(20, 96), (15, 74), (15, 46), (27, 24), (50, 13), (80, 11), (106, 17), (125, 30), (134, 50), (136, 72), (134, 92), (135, 112), (131, 134), (121, 152), (106, 164), (86, 166), (66, 160), (48, 152), (34, 143), (25, 122)], 14, True); m = wnetrze(OB); L = wypukle(m, 1.35); o.cien(m, 5, .35); k = kreski(J, .7*J, 7, 9); o.daj(m, 5+36*L**1.9+1.2*k)
    d, _ = odl(OB, True); o.v = np.where(m & (d < 1), o.v*.55, o.v)
    # wizjer
    WZ = krzywa([(58, 78), (76, 74), (100, 73), (122, 75), (137, 80), (137, 98), (124, 101), (102, 103), (78, 104), (60, 101), (55, 90)], 10, True); RM = krzywa([(53, 74), (74, 69), (100, 68), (124, 70), (139, 75), (139, 103), (125, 106), (102, 108), (77, 109), (56, 106), (49, 90)], 10, True)
    mr = wnetrze(RM); o.cien(mr, 3, .4); li = np.clip((112-Y)/46, 0, 1); o.daj(mr, 9+20*li); d, _ = odl(RM, True); o.v = np.where(mr & (d < 1.1), o.v+9, o.v); mw = wnetrze(WZ); u = X+(Y-88)*.55; o.daj(mw, 4+7*np.clip((Y-80)/24, 0, 1)+32*np.exp(-((u-72)/4.5)**2)+18*np.exp(-((u-82)/2)**2)+13*np.exp(-((u-121)/3.5)**2)); d, _ = odl(WZ, True); o.v = np.where(mw & (d < .9), 2, o.v)
    # szwy skorupy i grzebien
    for P in ([(88, 14), (100, 30), (106, 48), (107, 67)], [(20, 98), (34, 100), (50, 98)], [(52, 108), (54, 126), (64, 144), (74, 161)], [(28, 60), (52, 52), (80, 50), (106, 50), (134, 56)]): o.linia(P, .75, .4, 6)
    # oslona ust z kratka i sluchawka
    US = krzywa([(78, 118), (100, 114), (126, 115), (131, 126), (126, 146), (112, 158), (92, 158), (78, 146), (73, 130)], 12, True); mu = wnetrze(US); o.cien(mu, 3); Lu = wypukle(mu, 1.1); o.daj(mu, 6+30*Lu**1.6); d, _ = odl(US, True); o.v = np.where(mu & (d < .8), o.v*.5, o.v)
    for i in range(5): d, _ = odl(krzywa([(88+1.5*i, 125+5.6*i), (104, 123+5.6*i), (121-1.5*i, 123.5+5.6*i)])); o.v = np.where(d < 1.1, 3, o.v); o.v = np.where((d > 1.1) & (d < 1.9) & mu, o.v+4, o.v)
    e = el(38, 96, 13, 17); me = e < 1; o.cien(me, 3); li = np.clip(.55-(X-38)/30-(Y-96)/36, 0, 1); o.daj(me, 8+28*li**1.3); o.v[(e > .72) & (e < .80)] *= .45; o.daj(e < .42, 10+22*(1-li), 0); o.v[(e > .42) & (e < .48)] *= .5
    for x, y in ((58, 113), (62, 134), (48, 60), (70, 44), (118, 42)): q = np.hypot(X-x, Y-y); o.v[q < 1.5] = 30; o.v[(q > 1.5) & (q < 2.3)] *= .55
    o.v += r.normal(size=X.shape)*.8; return o
# klasa: znacznik CLOTHES = nazwa czesci malymi literami; (ubranie mezczyzny, kobiety), przyciemnienie, dodatek
KL = {'Xlsn': (('USmech1', 'USmech'), 'czern', 'gogle'), 'Ulsn': (('USmech1', 'USmech'), None, 'gogle'), 'Xogn': (('Rusol', 'Rusol'), 'czern', 'maska'), 'Uogn': (('USmech1', 'USmech'), None, 'maska'), 'Rogn': (('Rusol', 'Rusol'), None, 'maska'), 'Xrak': (('Rusol', 'Rusol'), 'czern', 'helm')}
PRZES = {'male': (0, 0), 'female': (-2, -1)}
def kotwica(P, p):
    A = {'POZADI': (0, 0)}
    for l in LAY:
        if l not in A or l not in p or p[l]['c'] not in P.t[l]['comp']: continue
        A[l] = (A[l][0]+p[l]['pos'][0], A[l][1]+p[l]['pos'][1])
        for t, b in zip(P.t[l]['body'], P.t[l]['comp'][p[l]['c']]['body']): A[t] = (A[l][0]+b[0], A[l][1]+b[1])
    return A['SATY']
VL = {'Xlsn': (0, 100, 0), 'Ulsn': (100, 0, 100), 'Xogn': (0, 100, 0), 'Uogn': (100, 0, 0), 'Rogn': (0, 0, 100), 'Xrak': (100, 100, 100)}      # nacja: AM, AR, RU
def wpis_s(n, q): return ''.join(l+'\r\n' for l in ['    COMP '+n, '      SOURCE SSMod', '      CETNOST 100']+['      PICFILE %d %s_s0%d' % (i, n, i) for i in q]+['      REF %d   %d %d' % (i, *q[i][1]) for i in q]+['      VL %d %d' % (i+1, x) for i, x in enumerate(VL[n])]+['    END_OF_COMP'])
if __name__ == '__main__':
    DOD = {'maska': maska_gazowa(), 'helm': helm()}
    for si, sx in enumerate(('male', 'female')):
        bz = [q for q in gallery(R+'/Gallery/ru.xgl') if q['pak'] == sx][0]; bz = dict(bz, BRYLE=dict(bz['BRYLE'], c='zadne')); obr = []
        for nm, zest, o in (('gra', R+'/'+sx, 1), ('duzy', BIG[:-4]+sx, 2)):
            P = Pak(zest); T = P.t['SATY']['comp']; kat = f'{HP}/portret/{sx}-{nm}'; os.makedirs(kat, exist_ok=True); kot = kotwica(Pak(R+'/'+sx), bz); wp = ''
            for n, (ub, ciem, dod) in KL.items():
                c = ub[si]; q = {}
                for i in T[c]['pic']:
                    a = P.img('SATY', c, i).astype(int)
                    if ciem: a = np.where(a > 0, np.maximum(np.rint((a & 63)*.42), 1), 0).astype(int)
                    q[i] = (a.astype('u1'), T[c]['ref'][i])
                if dod == 'gogle':
                    a = P.img('SATY', 'Rubaz', 3).copy(); a[(a < 64) & (np.arange(a.shape[0])[:, None] > 34*o)] = 0; q[3] = (a, T['Rubaz']['ref'][3])      # bez lufy bazooki, ktora u kobiet jest na tym samym obrazku
                else:
                    D = DOD[dod]; v, m, st = D.v, D.m, D.st
                    if o == 1: st = pol(st*1., m)[0] > .5; v, m = pol(v, m)
                    k = np.where(m, 64*st+np.clip(np.rint(v), 2, 58), 0).astype(int); q[3] = zapis(k, (PRZES[sx][0]-kot[0]-ZX)*o, (PRZES[sx][1]-kot[1]-ZY)*o)
                for i, (a, _) in q.items(): open(f'{kat}/{n}_s0{i}', 'wb').write(struct.pack('<BHH', 8, a.shape[1], a.shape[0])+a.tobytes())
                wp += wpis_s(n, q)
                if o == 1:
                    T[n] = dict(pic={i: '' for i in q}, ref={i: q[i][1] for i in q}, body=[], orez=set()); old = P.img; P.img = (lambda old, n, q: lambda l, k, i: (q[i][0] if i in q else None) if (l, k) == ('SATY', n) else old(l, k, i))(old, n, q)
            open(kat+'/cmp_saty.txt', 'w', newline='').write(wp)
            if o == 1:
                us = [dict(q, BRYLE=dict(q['BRYLE'], c='zadne')) for g in ('ru', 'us') for q in gallery(R+'/Gallery/%s.xgl' % g) if q['pak'] == sx and 'SATY' in q]; us = [bz]+[u for u in us if u is not bz][1:]; C = [us[0], us[len(us)//2], us[-1]]
                obr = [render(P, dict(g, SATY=dict(g['SATY'], c=n))) for g in C for n in KL]
        png(HP+'/rendery/portret_klas_%s.png' % sx, sheet(obr, 6, 2))
