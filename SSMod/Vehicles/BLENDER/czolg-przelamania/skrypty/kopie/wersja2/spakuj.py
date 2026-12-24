"""spakuj.py <katalog renderow> <katalog moda> [krok]: p-r-superheavy (+ .gms), wh-r-superheavy (216, jeden plik na obie strony), e-r-superheavy-comb|siber|tesla, c-r-superheavy-man|comp; duze i _small.
Punkty kadluba: glowa kierowcy, bron, dwie gasienice, liczone z polozen w modelu. Z krokiem > 1 brakujace klatki sa kopia najblizszej (tylko do podgladu)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import gm_zapis as G; from gm_zapis import *
SYM = 'r-superheavy'; TU = os.path.dirname(os.path.abspath(__file__)); BR = float(os.environ.get('ZB', 38.5)); SK = .9; PKT = (*((x*SK, y*SK, 9+(z-9)*SK) for x, y, z in ((36, -7, 24.5),)), (-22*SK, 0, BR), (-3*SK, 32*SK, 9), (-3*SK, -32*SK, 9)); GL = float(os.environ.get('JASN', 1))
POCH = (4.5, 9, 13.5, -4.5, -9, -13.5)
def punkty(i, sk):
    k, p = (60-10*i, 0) if i < 36 else (60-60*((i-36) % 6), POCH[(i-36)//6]); k, p = math.radians(k), math.radians(p); o = []
    for x, y, z in PKT:
        x, z = x*math.cos(p)+z*math.sin(p), -x*math.sin(p)+z*math.cos(p); x, y = x*math.cos(k)-y*math.sin(k), x*math.sin(k)+y*math.cos(k); o += [round(x*sk), round((-y*KY-z*KZ)*sk), round(z*GLEB*(1 if sk == 1 else GLEB_MALY))]
    return o+[0]*16
def klatka2(a):
    R, t, i = a; pam = {}; o = []
    def czyt(p):
        if t != 'pod': p = p.replace('_cien.', '_kolor.')
        if p not in pam:
            q = read_png(p)
            if p.endswith('_dane.png'): q = q.astype(np.float32); q[..., 0] = np.where(q[..., 3] > 128, np.clip(q[..., 0]-32, 0, 255), 0)
            if p.endswith('_kolor.png') and GL != 1: q = q.copy(); q[..., :3] = np.clip(q[..., :3]*GL, 0, 255)
            pam[p] = q
        return pam[p]
    for sk in (DUZY, MALY): G.read_png = lambda p: czyt(p.replace('_X.png', '.png')); o.append(klatka(R, '%s%03d' % (t, i), 'X', sk))
    return o
def main(R, MOD, krok=1):
    ZEST = (('pod', 'p-'+SYM, 72), ('gas', 'wh-'+SYM, 216), ('comb', 'e-%s-comb' % SYM, 72), ('siber', 'e-%s-siber' % SYM, 72), ('tesla', 'e-%s-tesla' % SYM, 72), ('man', 'c-%s-man' % SYM, 72), ('comp', 'c-%s-comp' % SYM, 72))
    kt = lambda t, i: i if krok == 1 else (i//krok*krok if i < 36 else (6*((i-36) % 6)//krok*krok))+0*72 if t != 'gas' or krok == 1 else (lambda j: j//krok*krok if j < 36 else 6*((j-36) % 6)//krok*krok)(i % 72)
    zad = sorted({(R, t, kt(t, i)) for t, _, N in ZEST for i in range(N)})
    with Pool(8) as P: W = dict(zip([z[1:] for z in zad], P.map(klatka2, zad, 4)))
    rampa = np.frombuffer(open(TU+'/../../tral/skrypty/wzor/Vehicles/n-doze-r-heavyt.p16', 'rb').read(), '<u2')[:25]
    for j, (q, m, sk) in enumerate((('', False, DUZY), ('_small', True, MALY))):
        B = '%s/Vehicles%s/' % (MOD, q)
        for t, n, N in ZEST:
            F = [W[t, kt(t, i)][j] for i in range(N)]; p = paleta(F[::max(1, N//72)], rampa); plik(B+n+'.gmz', 'Z', [gmz(indeksy(f, p), f['z'], punkty(i, sk) if t == 'pod' else [0]*28) for i, f in enumerate(F)], m); open(B+n+'.p16', 'wb').write(p.tobytes())
            if t == 'pod': plik(B+n+'.gms', 'S', [gms(f['cien']) for f in F])
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
