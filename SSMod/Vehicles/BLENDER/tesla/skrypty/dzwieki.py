"""dzwieki.py: robi dzwieki Wiezy Tesli i silnika Tesli od zera (synteza, bez nagran) i zapisuje je w Sound/Effects moda.
Buildings/Select|Work/teslapower.wav - klikniecie wiezy; Buildings/Work/teslacharge1-3.wav - ladowanie (gra je Soviet_TeslaPower);
Vehicles/RU/{Med,MedTrack,Heavy,HeavyTrack}Solar.wav - silnik (petla): srednie i ciezkie podwozie, kola i gasienice"""
import os, wave, numpy as np
R = 22050; S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'Sound', 'Effects')
rng = np.random.default_rng(11)

def szum(n, lo, hi, nach=0.):
    # szum pasmowy z widma, wiec petla bez szwu; nach = spadek na oktawe
    f = np.fft.rfftfreq(n, 1/R); m = np.exp(-np.maximum(0, np.log2(np.maximum(f, 1)/hi))**2*6 - np.maximum(0, np.log2(lo/np.maximum(f, 1)))**2*6)
    m *= np.maximum(f/lo, 1.)**(-nach); a = np.fft.irfft(m*np.exp(2j*np.pi*rng.random(len(f))), n); return a/a.std()

def pol(f, T): return round(f*T)/T   # czestotliwosc z calkowita liczba okresow w petli

def wstaw(a, i, b):
    np.add.at(a, (int(i)+np.arange(len(b))) % len(a), b)   # zawija na poczatek petli

def zapis(p, a, rms, szczyt=.9):
    a = a/a.std()*rms; a = np.tanh(a/szczyt)*szczyt; p = os.path.join(S, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()

def luk(T, gest, sila=1.):
    # wyladowanie: trzaski w rytm 100 Hz (dwa na okres sieci), kazdy to krotki zanikajacy szum
    n = int(T*R); a = np.zeros(n+R//4); zr = szum(R, 900, 6500, .35); t = 0.
    ob = np.interp(np.arange(0, T, .03), np.arange(0, T+.13, .12), rng.uniform(.35, 1, len(np.arange(0, T+.13, .12))))
    while t < T:
        if rng.random() < gest:
            d = int(R*rng.uniform(.004, .009)); j = rng.integers(0, R-d); s = zr[j:j+d]*np.exp(-np.arange(d)/(d*.28))
            i = int(t*R); a[i:i+d] += s*rng.uniform(.4, 1.)*ob[min(int(t/.03), len(ob)-1)]
        t += .01*rng.uniform(.93, 1.07)
    for _ in range(int(T*5)):    # pojedyncze glosne strzaly
        d = int(R*rng.uniform(.012, .03)); j = rng.integers(0, R-d); i = rng.integers(0, n-d) if n > d else 0
        a[i:i+d] += zr[j:j+d]*np.exp(-np.arange(d)/(d*.16))*rng.uniform(1., 2.2)
    return a[:n]*sila

def buczenie(t, f=50.):
    return sum(np.sin(2*np.pi*f*k*t+k)*w for k, w in ((1, .5), (2, 1.), (3, .35), (4, .55), (6, .3), (8, .16), (12, .08)))

def klik():
    T = 2.4; t = np.arange(int(T*R))/R
    f = 45+75*(1-np.exp(-t*2.6)); fi = 2*np.pi*np.cumsum(f)/R             # cewka sie rozpedza
    b = sum(np.sin(fi*k)*w for k, w in ((1, .6), (2, 1.), (3, .4), (4, .45), (6, .2)))
    pisk = np.sin(2*np.pi*np.cumsum(500+1500*(1-np.exp(-t*2.2)))/R)*.16*np.clip(t*2, 0, 1)
    ob = np.clip(t/.08, 0, 1)*np.where(t < 1.35, .45+.55*t/1.35, np.exp(-(t-1.35)*3.4))
    a = (b*.5+pisk)*ob; w = luk(1.0, .95, 1.5); w *= np.exp(-np.arange(len(w))/R*3.); i = int(1.12*R); a[i:i+len(w)] += w
    h = int(.05*R); x = szum(h*8, 200, 3500, .5)[:h*6]*np.exp(-np.arange(h*6)/(h*1.1)); a[i:i+len(x)] += x*.9   # huk wyladowania
    a[-int(.15*R):] *= np.linspace(1, 0, int(.15*R)); return a

def ladowanie():
    T = 2.5; t = np.arange(int(T*R))/R; a = luk(T, .88)+buczenie(t)*.13; k = int(.42*R)
    a[:k] *= np.sin(np.linspace(0, np.pi/2, k)); a[-k:] *= np.cos(np.linspace(0, np.pi/2, k)); return a

def silnik(ciezki, gasienice):
    T = 3.; n = int(T*R); t = np.arange(n)/R; s = lambda f, w=1., m=0., fm=1.: w*(1+m*np.sin(2*np.pi*pol(fm, T)*t))*np.sin(2*np.pi*pol(f, T)*t+f)
    g = 205. if ciezki else 335.                          # wycie przekladni silnika elektrycznego
    a = s(g, .55, .15, 2)+s(g*2, .5, .2, 3)+s(g*3.02, .2, .3, 1.3)+s(g*4, .16, .3, 2.6)+s(g*6.5, .07, .4, 1.7)
    b = 50. if ciezki else 66.                            # buczenie cewki
    a += s(b, .22)+s(b*2, .5, .15, 4)+s(b*3, .3)+s(b*4, .28)
    if ciezki: a += s(36, .15, .3, 2)+szum(n, 70, 220)*.4
    if gasienice:
        a += szum(n, 90, 900, .6)*.38; ile = round((7.4 if ciezki else 10.4)*T)   # ogniwa gasienic
        for i in range(ile):
            d = int(.09*R); u = np.arange(d)/R; p = (i+rng.uniform(-.05, .05))*n/ile
            m = sum(np.sin(2*np.pi*q*u*rng.uniform(.97, 1.03)+q)*w*np.exp(-u*z) for q, w, z in (((210, 1.1, 48), (560, .7, 62), (1330, .4, 80)) if ciezki else ((320, .9, 60), (830, .65, 75), (1900, .4, 95))))
            wstaw(a, p, (m+szum(4096, 500, 4000)[:d]*np.exp(-u*130)*.55)*rng.uniform(1.6, 2.3)*(1.25 if i % 2 else .95))
    else:
        a += szum(n, 60 if ciezki else 110, 420 if ciezki else 750, .4)*(.95 if ciezki else .75)*(1+.25*np.sin(2*np.pi*pol(5 if ciezki else 7, T)*t))   # opony
    for _ in range(int(T*(4 if ciezki else 6))):          # drobne iskry Tesli
        d = int(R*rng.uniform(.004, .012)); wstaw(a, rng.integers(0, n), szum(2048, 1800, 7000)[:d]*np.exp(-np.arange(d)/(d*.25))*rng.uniform(.4, .9))
    return a

if __name__ == '__main__':
    k = klik(); zapis('Buildings/Select/teslapower.wav', k, .15); zapis('Buildings/Work/teslapower.wav', k, .15)
    for i in range(3): zapis('Buildings/Work/teslacharge%d.wav' % (i+1), ladowanie(), .13)
    for n, c, g in (('Med', 0, 0), ('MedTrack', 0, 1), ('Heavy', 1, 0), ('HeavyTrack', 1, 1)): zapis('Vehicles/RU/%sSolar.wav' % n, silnik(c, g), .14)
