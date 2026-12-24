"""spakuj.py <katalog renderow> <katalog wyjsciowy> [krok]: pliki gry (.gmz, .p16, .gms; duze i _small) dla 5 podwozi, kol i 10 broni.
Z krokiem > 1 brakujace klatki sa kopia najblizszej (tylko do podgladu)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import gm_zapis as G; from gm_zapis import *; import katy; from opisy import *; from opisy_broni import *
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def obr(p, h, t): x, y, z = p; h, t = math.radians(h), math.radians(t); x, z = x*math.cos(t)+z*math.sin(t), -x*math.sin(t)+z*math.cos(t); return x*math.cos(h)-y*math.sin(h), x*math.sin(h)+y*math.cos(h), z
def liczby(x, y, z, sk): return [round(x*sk), round((-y*KY-z*KZ)*sk), round(z*GLEB*(1 if sk == 1 else GLEB_MALY))]
def pkt_pod(p, i, sk):      # glowa, bron, kola; razem 28 liczb jak w p-r-superheavy
    h, t = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); o = []
    for q in [GLOWA[p], PKT_BRON[p]]+[k[1:] for k in KOLA[p]]: o += liczby(*obr(q, h, t), sk)
    return o+[0]*(28-len(o))
def pkt_br(b, i, sk):
    h, s, a = katy.opis(i, RODZAJ[b]); n = katy.obrot(h, 0, a)@np.array((0, 0, 1)); k = katy.KY/(n[1]*-katy.KZ+n[2]*katy.KY); o = []
    for w in WYLOTY[b]: q = katy.obrot(h, s, a)@np.array(w); o += [round(q[0]*sk), round(-(q[1]*KY+q[2]*KZ)*sk), round((min(w[2], 18)+1.6)*k*GLEB*(1 if sk == 1 else GLEB_MALY))]
    return tuple(o+[0]*(max(12, len(o))-len(o)))
def jedna(a):      # jedna klatka w obu rozmiarach, kazdy PNG czytany raz
    R, n, bl, i, cien = a; pam = {}; o = []
    def czyt(p):
        c = p.split('@_')[1].split('_@')[0]; c = c if cien or c != 'cien' else 'kolor'
        if c not in pam:
            q = read_png('%s/%s_%s_%d_%03d.png' % (R, n, c, bl, i))
            if c == 'dane': q = q.astype(np.float32); q[..., 0] = np.where(q[..., 3] > 128, np.clip(q[..., 0]-32, 0, 255), 0)
            pam[c] = q
        return pam[c]
    G.read_png = czyt
    for sk in (DUZY, MALY): o.append(G.klatka('', '@', '@', sk))
    return o
def lista():      # nazwa pliku, nazwa renderu, [(blok, klatka)], punkty(i, sk) albo None, cien
    L = []
    for p in KOLA:
        S = SYMBOL[p]; L.append(('p-'+S, p+'_pod', [(0, i) for i in range(72)], ('pod', p), True))
        for t in SILNIKI[p]: L.append(('e-%s-%s' % (S, t), '%s_%s' % (p, t), [(0, i) for i in range(72)], None, False))
        for t in ('man', 'comp'): L.append(('c-%s-%s' % (S, t), '%s_%s' % (p, t), [(0, i) for i in range(72)], None, False))
        L.append(('c-%s-rem' % S, 'x-rem', [(0, i) for i in range(36)], None, False))
    for k in ('x-small', 'x-big', 'x-med', 'x-fan', 'x-prop', 'x-halftrack', 'x-heavytrack'): N = 36 if k in ('x-small', 'x-big', 'x-med') else 72; L.append(('wh-'+k, k, [(b, i) for b in range(3) for i in range(N)], 'kolo', False))
    L.append(('wh-x-morph', 'x-morph', [(b, i) for b in range(11) for i in range(72 if b < 5 else 36)], 'kolo', False))
    for b in RODZAJ: L.append((NAZWY[b], 'w_'+b, [(0, i) for i in range(katy.ILE[RODZAJ[b]])], ('br', b), False))
    return L
def zapisz(OUT, q, m, sk, x, F):      # jeden sprite w jednym rozmiarze
    plk, n, K, pt, c = x; rampa = np.frombuffer(open('wzor/Vehicles/p-u-mediumw.p16', 'rb').read(), '<u2')[:25]; pal = paleta(F[::max(1, len(F)//72)], rampa); B = '%s/Vehicles%s/%s' % (OUT, q, plk)
    pu = lambda e, i: (pkt_pod(pt[1], i, sk) if pt[0] == 'pod' else pkt_br(pt[1], i, sk)) if isinstance(pt, tuple) else (0, round(-7*sk), 6) if pt else (0, 0, 0)
    plik(B+'.gmz', 'Z', [gmz(indeksy(f, pal), f['z'], pu(e, i)) for e, (f, (b, i)) in enumerate(zip(F, K))], m); open(B+'.p16', 'wb').write(pal.tobytes())
    if c: plik(B+'.gms', 'S', [gms(f['cien']) for f in F])
def main(R, OUT, krok=1):
    bl = lambda i: i//krok*krok; L = lista(); zad = sorted({(R, n, b, bl(i), c) for _, n, K, _, c in L for b, i in K})
    with Pool(8) as P: W = dict(zip([z[1:4] for z in zad], P.map(jedna, zad, 4)))
    with Pool(6) as P: P.starmap(zapisz, [(OUT, q, m, sk, x, [W[x[1], b, bl(i)][j] for b, i in x[2]]) for j, (q, m, sk) in enumerate((('', False, DUZY), ('_small', True, MALY))) for x in L], 1)
    print(len(L), 'plikow gmz na rozmiar')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
