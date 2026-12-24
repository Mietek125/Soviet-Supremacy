"""Czapka z daszkiem jako czesc portretu (warstwa VLASY, zestawy male, female i ape), w kolorze "hat" z palety XichtEd. Funkcje i zapis z kaszkiet_portret.py.
python -B czapka_portret.py [zapisz]"""
from kaszkiet_portret import *
# polowka jak na zdjeciu Mietka: plaski wierzch, prosta scianka, pas nad daszkiem, daszek opuszczony lukiem
BRZEG = [(-83, -31), (-72, -27.5), (-50, -27), (-24, -29.5), (2, -33), (20, -37), (29.5, -41)]      # blizszy brzeg plaskiego wierzchu
DOLK = [(31, -5), (14, -6), (-4, -5), (-22, -1.5), (-40, 5), (-56, 11), (-68, 14.5), (-77, 14.5)]      # dol scianki
WIERZCH = krzywa(BRZEG+[(20, -46), (0, -49.5), (-28, -49), (-56, -44.5), (-75, -38)], 14, True)
SCIANA = np.vstack([krzywa(BRZEG), krzywa([(29.5, -41), (32, -22), (31, -5)]), krzywa(DOLK), krzywa([(-77, 14.5), (-84, 2), (-86, -14), (-83, -31)])])
DOL = [(-41, 3), (-42, 11), (-37, 17), (-25, 18.5), (-8, 16.5), (10, 14.5), (28, 13), (41, 12.5), (49.5, 12)]      # wolny brzeg daszka
DASZ = krzywa(DOL+[(54.5, 7.5), (52, 1), (42, -5), (28, -8), (0, -8), (-22, -5)], 14, True)
def rysuj():
    V_ = np.zeros(X.shape); M = np.zeros(X.shape, bool); r = np.random.default_rng(3); J = np.ones(X.shape); tk = .8*kreski(J, .12*J, 6, 5)+.8*kreski(.05*J, J, 6, 6)      # splot ripstop
    m = wnetrze(DASZ); Qd = krzywa(DOL); yb = np.interp(X, Qd[:, 0], Qd[:, 1]); u = np.clip((yb-Y)/19, 0, 1)      # u: 0 przy wolnym brzegu, 1 przy czapce
    luk = np.exp(-((X-4)/27)**2); v = 13+20*luk*np.exp(-((u-.42)/.40)**2)+3*(1-u)+.9*tk
    for g in (5.0, 8.0, 11.0):      # trzy przeszycia, przerywana nic
        d, s = odl(Qd+[0, -g]); v = np.where(d < .5, v*.80, v); v = np.where((d > .5) & (d < 1.1), v*1.07, v)
    d, _ = odl(Qd); v = np.where(d < 1.1, 16+12*luk, v); v = np.where((d > 1.1) & (d < 1.8), v*.62, v); V_[m] = v[m]; M |= m
    m = wnetrze(SCIANA); v = 11+17*np.exp(-((X+30)/36)**2)+7*np.exp(-((X-20)/9)**2)-3*np.clip((Y+10)/25, 0, 1)+tk
    for P, sz, moc in (([(-6, -31), (-14, -22), (-26, -14)], 3, 7), ([(-2, -26), (-10, -17), (-20, -12)], 2.4, -7), ([(-52, -26), (-48, -17), (-40, -10)], 3.2, -7), ([(-58, -25), (-55, -16), (-48, -8)], 2.8, 6), ([(-78, -26), (-74, -16), (-76, -4)], 3, 5), ([(24, -34), (18, -26), (10, -20)], 2.4, 5), ([(27, -28), (21, -21), (12, -16)], 2.2, -5), ([(-38, -27), (-30, -22), (-20, -20)], 2.4, 5)):      # miekkie faldy materialu
        d, t = odl(krzywa(P)); v += moc*np.exp(-(d/sz)**2)*np.sin(np.pi*np.clip(t*.8+.15, 0, 1))
    PS = krzywa([(x+(1 if x > 20 else 0), y-13-(x > 20)) for x, y in DOLK]+[(-85, 0)]); d, s = odl(PS); v = np.where(d < .6, v*.42, v); PK = PS[np.argsort(PS[:, 0])]; g = Y > np.interp(X, PK[:, 0], PK[:, 1]); v = np.where((d > .6) & (d < 1.9) & g, v+5, v); v = np.where((d > .6) & (d < 2.2) & ~g, v*.82, v)      # pas nad daszkiem
    for P in ([(3, -33), (5.5, -26), (7, -19)], [(-66, -27), (-68, -14), (-69, 1)]):      # pionowe szwy
        d, _ = odl(krzywa(P)); d2, _ = odl(krzywa(P)-[2, 0]); v = np.where(d < .55, v*.45, v); v = np.where(d2 < .6, v+4, v)
    d, s = odl(krzywa(BRZEG)); v = np.where(d < .7, v*.4, v); v = np.where((d > .7) & (d < 1.6), v+6, v); d2, s = odl(krzywa(BRZEG)+[0, 3]); v = np.where((d2 < .45) & (np.mod(s*44, 1) < .65), v*.7, v)      # szew wierzchu
    for x, y in ((-77, -9), (-60, -12)): q = np.hypot((X-x)*1.1, Y-y); v = np.where(q < 2.6, 33-9*np.clip((q-1.2)/1.4, 0, 1), v); v = np.where(q < 1.3, 3, v); v = np.where((q > 2.6) & (q < 3.3), v*.6, v)      # oczka
    d, _ = odl(SCIANA, True); v = np.where((d < 2.2) & ((X < -70) | (X > 26)), v*(.5+.23*d), v); d, _ = odl(krzywa(DOLK)); v = np.where(d < .9, v*.6, v); V_[m] = v[m]; M |= m
    m = wnetrze(WIERZCH); v = 27-7*np.clip((X+20)/50, 0, 1)-8*np.clip((-40-Y)/9, 0, 1)+tk; d, _ = odl(krzywa([(-60, -36), (-30, -40), (0, -39)])); v += 3*np.exp(-(d/3)**2); d, _ = odl(WIERZCH, True); v = np.where(d < 1.0, v*.62, v); V_[m] = v[m]; M |= m
    cs = wnetrze(DASZ) & ~wnetrze(SCIANA); d, _ = odl(krzywa(DOLK)); V_[cs] *= np.clip(.42+.13*d, 0, 1)[cs]; V_ += r.normal(size=X.shape)*.6; return V_, M
def maska(): return wnetrze(np.vstack([krzywa([(-96, 20), (-78, 11.5), (-68, 12), (-56, 8.5), (-46, 5.5), (-39, 5), (-34, 13), (-24, 13.5), (-8, 11), (10, 8.5), (28, 6), (58, 4)]), [(58, -58), (-96, -58)]]))
CZ = [dict(naz='czapka', sx='male', wl='baret2', dx=0, dy=0, druh=5)]+[dict(naz=n, sx='female', wl=w, dx=42, dy=-59, druh=9, okr=n != 'czapka') for n, w in (('czapka', 'vlasy7'), ('czapka_kr', 'vlasy16'), ('czapka_dl', 'vlasy6'))]+[dict(naz='czapka', sx='ape', wl='vlas3', dx=0, dy=-26, druh=7, okr=False)]
SKX, SKY, CX, CY, DX, DY = .89, .88, -28, 14, 0, 3.5      # zmniejszenie calej czapki wzgledem dolu glowy i przesuniecie (DY w dol)
if __name__ == '__main__':
    import kaszkiet_portret as kp; X = kp.X = (X-CX-DX)/SKX+CX; Y = kp.Y = (Y-CY-DY)/SKY+CY; O_ = rysuj(), maska(); main(CZ, *O_[0], O_[1])
