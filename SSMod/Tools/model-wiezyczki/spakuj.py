"""spakuj.py <katalog renderow> <katalog moda>: z renderow robi pliki gry wiezyczki (duze i _small): podstawa, glowica 1-3, cienie, podglad stawiania.
Klatki podstawy: 0-2 etapy budowy, 3 gotowa, 4 uszkodzona, 5 prawie zniszczona. Glowica: _1 gotowa, _2 uszkodzona, _3 prawie zniszczona, po 36 katow."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from gm_zapis import *
NAZWA = 'a-remoteturret'; ET = ('B1', 'B2', 'B3', 'M1', 'M2', 'M3')
def czyt(a): return klatka(*a)
def pivot(i, st, sk):      # mocowanie broni: lokalnie (-1,0), wysokosc 36 (stan 3 nizej); silnik rysuje bron dokladnie w tym punkcie, bez zadnego przesuniecia
    t = np.radians(60-10*i); z = 36 if st < 3 else 21; x, y = -np.cos(t), -np.sin(t); return tuple(int(round(v)) for v in (x*sk, -(y*KY+z*KZ)*sk, z*GLEB*(1 if sk == 1 else GLEB_MALY)))
def main(R, MOD):
    with Pool(8) as P:
        for sk, gdzie, m in ((DUZY, 'Buildings', False), (MALY, 'Buildings_small', True)):
            zad = [(R, 'p%02d' % d, e, sk) for d in range(6) for e in ET]+[(R, 'g%02d' % i, e, sk) for e in ET[3:] for i in range(36)]; kl = dict(zip([z[1:3] for z in zad], P.map(czyt, zad, 4)))
            rampa = np.frombuffer(open(os.path.dirname(os.path.abspath(__file__))+'/wzor/Buildings/Ar/b-a-bunker/b-a-bunker_0.p16', 'rb').read(), '<u2')[:25]
            pp = paleta([kl['p%02d' % d, e] for d in range(6) for e in ET], rampa); K = '%s/%s/Ar/b-%s/' % (MOD, gdzie, NAZWA)
            for d in range(6):
                f = [kl['p%02d' % d, e] for e in ET]; b = K+'b-%s_%d' % (NAZWA, d); plik(b+'.gmz', 'Z', [gmz(indeksy(q, pp), q['z']) for q in f], m); plik(b+'.gms', 'S', [gms(q['cien'] & ~q['m']) for q in f]); open(b+'.p16', 'wb').write(pp.tobytes())
            for s, e in enumerate(ET[3:], 1):
                f = [kl['g%02d' % i, e] for i in range(36)]; pg = paleta(f, rampa); g = [gmz(indeksy(q, pg), q['z'], pivot(i, s, sk)+(0, 0, 0)) for i, q in enumerate(f)]; c = [gms(q['cien'] & ~q['m']) for q in f]
                for d in range(6): b = K+'a-%s_%d_%d' % (NAZWA, s, d); plik(b+'.gmz', 'Z', g, m); plik(b+'.gms', 'S', c); open(b+'.p16', 'wb').write(pg.tobytes())
            pl = []
            for d in range(6):         # podglad stawiania: podstawa + glowica w kierunku budynku
                a, b = kl['p%02d' % d, 'M1'], kl['g%02d' % ((12+6*d) % 36), 'M1']; w = b['m'] & (~a['m'] | (b['z']+2 >= a['z'])); pl.append(dict(rgb=np.where(w[..., None], b['rgb'], a['rgb']), m=a['m'] | b['m'], s=np.where(w, b['s'], a['s']), st=np.where(w, b['st'], a['st'])))
            pv = paleta(pl, rampa); plik('%s/%s/place/b-%s.gmx' % (MOD, gdzie, NAZWA), 'X', [gmx(indeksy(q, pv)) for q in pl], m); open('%s/%s/place/b-%s.p16' % (MOD, gdzie, NAZWA), 'wb').write(pv.tobytes())
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
