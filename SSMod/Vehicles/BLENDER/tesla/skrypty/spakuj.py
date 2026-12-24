"""spakuj.py <katalog renderow> <katalog docelowy>: z renderow robi pliki gry (duze i _small): wieza r-teslapower + obrys stawiania, silnik e-r-<podwozie>-{solar,tesla}.
Klatki wiezy: 0-2 etapy budowy, 3 gotowa, 4 uszkodzona, 5 prawie zniszczona. Silnik: 72 klatki, blekitny blask idzie w kolor strony.
Trzeci argument silnik = tylko pliki silnika."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import gm_zapis as G; from gm_zapis import *
NAZWA = 'r-teslapower'; ET = ('B1', 'B2', 'B3', 'M1', 'M2', 'M3'); TYPY = {'srednie': ('mw', 'mediumt'), 'ciezkie': ('heavyw', 'heavyt')}; png = G.read_png
def czyt(a):
    G.read_png = lambda p: png(p.replace('_cien_', '_kolor_') if a[1][0] == 's' else p)      # silnik nie ma cienia
    f = klatka(*a)
    if a[1][0] == 's':      # swiecace czesci (niebieskie w renderze) = indeksy strony 1-24, jasnosc zostaje
        c = f['rgb']; n = f['m'] & (c[..., 2]-c[..., 0] > 40); f['s'] = f['s'] | n; f['st'] = np.where(n, np.clip(np.rint(c.max(2)/255*23-(c.min(2) < 60)*3), 8, 23).astype(int)+1, f['st'])
    return f
def main(R, MOD, tylko=''):
    rampa = np.frombuffer(open(os.path.dirname(os.path.abspath(__file__))+'/wzor/b-r-siberiumpower_0.p16', 'rb').read(), '<u2')[:25]
    with Pool(8) as P:
        for sk, q, m in ((DUZY, '', False), (MALY, '_small', True)):
            zad = [(R, 'p%02d' % d, e, sk) for d in range(6) for e in ET if not tylko]+[(R, 's%02d' % i, t, sk) for t in TYPY for i in range(72)]; kl = dict(zip([z[1:3] for z in zad], P.map(czyt, zad, 4)))
            if not tylko:
                B = '%s/Buildings%s/' % (MOD, q); pp = paleta([kl['p%02d' % d, e] for d in range(6) for e in ET], rampa)
                for d in range(6):
                    f = [kl['p%02d' % d, e] for e in ET]; b = B+'Ru/b-%s/b-%s_%d' % (NAZWA, NAZWA, d); plik(b+'.gmz', 'Z', [gmz(indeksy(x, pp), x['z']) for x in f], m); plik(b+'.gms', 'S', [gms(x['cien'] & ~x['m']) for x in f]); open(b+'.p16', 'wb').write(pp.tobytes())
                pl = [kl['p%02d' % d, 'M1'] for d in range(6)]; plik(B+'place/b-%s.gmx' % NAZWA, 'X', [gmx(indeksy(x, pp)) for x in pl], m); open(B+'place/b-%s.p16' % NAZWA, 'wb').write(pp.tobytes())
            for t, pod in TYPY.items():
                f = [kl['s%02d' % i, t] for i in range(72)]; ps = paleta(f, rampa); g = [gmz(indeksy(x, ps), x['z'], (0,)*(28 if m else 3)) for x in f]
                for c in pod:
                    for n in ('solar', 'tesla'): b = '%s/Vehicles%s/e-r-%s-%s' % (MOD, q, c, n); plik(b+'.gmz', 'Z', g, m); open(b+'.p16', 'wb').write(ps.tobytes())
if __name__ == '__main__': main(*sys.argv[1:4])
