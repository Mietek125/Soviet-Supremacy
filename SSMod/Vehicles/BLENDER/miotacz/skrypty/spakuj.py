"""spakuj.py: z renderow robi Vehicles/w-a-sibflame.gmz + .p16 i wersje Vehicles_small (216 klatek, uklad w katy.py)"""
import gm_zapis as gz, podglad as pg, os, katy
from gm_zapis import *
MALY, GLEB_MALY = .66, .82; N = 216; NAZWA = 'w-a-sibflame'; MOD = os.path.abspath('../../../..'); WYL = np.array(eval(open('rendery/warstwy/wylot.txt').read()))
def pkt(i, sk):
    h, s, p = katy.opis(i); a = katy.PRZECHYL[p]; q = katy.obrot(h, s, a)@WYL; n = katy.obrot(h, 0, a)@np.array((0, 0, 1)); k = katy.KY/(n[1]*-katy.KZ+n[2]*katy.KY)
    return tuple(int(round(v)) for v in (q[0]*sk, -(q[1]*KY+q[2]*KZ)*sk, (WYL[2]+1.6)*k*GLEB*(1 if sk == 1 else GLEB_MALY)))+(0,)*9
def klatki(i):      # jedna klatka w obu rozmiarach, kazdy PNG czytany raz
    pam = {}; o = []; rp = read_png
    for sk in (DUZY, MALY):
        def czyt(p):
            if p not in pam: pam[p] = rp(p)
            return gz._zmniejsz(pam[p], sk)
        pg.read_png = czyt; f = pg.klatka(i); f['z'] = np.clip(np.rint(f['z']*(1 if sk == 1 else GLEB_MALY)), 0, 255).astype(np.uint8); o.append(f)
    return o
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(8) as q: W = q.map(klatki, range(N), 4)
    rampa = np.frombuffer(open('wzor/Vehicles/w-a-flame.p16', 'rb').read(), '<u2')[:25]
    for j, (sk, kat, m) in enumerate(((DUZY, 'Vehicles', False), (MALY, 'Vehicles_small', True))):
        F = [w[j] for w in W]; p = paleta(F, rampa); b = '%s/%s/%s' % (MOD, kat, NAZWA); plik(b+'.gmz', 'Z', [gmz(indeksy(f, p), f['z'], pkt(i, sk)) for i, f in enumerate(F)], m); open(b+'.p16', 'wb').write(p.tobytes()); print(b, os.path.getsize(b+'.gmz'), pkt(0, sk)[:3], pkt(40, sk)[:3])
