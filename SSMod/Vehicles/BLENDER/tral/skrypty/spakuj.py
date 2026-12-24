"""spakuj.py <katalog renderow> <katalog docelowy moda>: p-r-minesweep (+ .gms), wh-r-minesweepl i wh-r-minesweepr (po 216, gasienica z walcami), n-trawl-r-minesweep, duze i _small. Silnik i kabina to kopie z r-heavyt (te same punkty zaczepienia)."""
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import gm_zapis as G; from gm_zapis import *
from ow_sprites import read_gmz
SYM = 'r-minesweep'; GL = dict(pod=float(os.environ.get('JP', 1)), gasL=float(os.environ.get('JG', 1)), gasP=float(os.environ.get('JG', 1)), bron=float(os.environ.get('JB', 1)))
TU = os.path.dirname(os.path.abspath(__file__)); WZ = TU+'/wzor/Vehicles%s/'
def klatka2(a):
    R, t, i = a; pam = {}; o = []
    def czyt(p):
        if t != 'pod': p = p.replace('_cien.', '_kolor.')
        if p not in pam:
            q = read_png(p)
            if p.endswith('_dane.png'): q = q.astype(np.float32); q[..., 0] = np.where(q[..., 3] > 128, np.clip(q[..., 0]-32, 0, 255), 0)      # zdejmuje zapas 32 z wysokosci
            if p.endswith('_kolor.png') and GL[t] != 1: q = q.copy(); q[..., :3] = np.clip(q[..., :3]*GL[t], 0, 255)
            pam[p] = q
        return pam[p]
    for sk in (DUZY, MALY): G.read_png = lambda p: czyt(p.replace('_%s.png' % 'X', '.png')); o.append(klatka(R, '%s%03d' % (t, i), 'X', sk))
    return o
def main(R, MOD):
    zad = [(R, 'pod', i) for i in range(72)]+[(R, g, i) for g in ('gasL', 'gasP') for i in range(216)]+[(R, 'bron', i) for i in range(72)]
    with Pool(10) as P: W = dict(zip([z[1:] for z in zad], P.map(klatka2, zad, 4)))
    rampa = np.frombuffer(open(WZ % ''+'n-doze-r-heavyt.p16', 'rb').read(), '<u2')[:25]
    for j, (q, m) in enumerate((('', False), ('_small', True))):
        B = '%s/Vehicles%s/' % (MOD, q); w = WZ % q
        for t, n, wz, N in (('pod', 'p-'+SYM, 'p-r-heavyt', 72), ('gasL', 'wh-r-minesweepl', 'wh-r-heavtrack', 216), ('gasP', 'wh-r-minesweepr', 'wh-r-heavtrack', 216), ('bron', 'n-trawl-'+SYM, 'n-doze-r-heavyt', 72)):
            F = [W[t, i][j] for i in range(N)]; p = paleta(F, rampa); ref = read_gmz(w+wz+'.gmz')
            plik(B+n+'.gmz', 'Z', [gmz(indeksy(f, p), f['z'], ref[i][0][2:]) for i, f in enumerate(F)], m); open(B+n+'.p16', 'wb').write(p.tobytes())
            if t == 'pod': plik(B+n+'.gms', 'S', [gms(f['cien']) for f in F])
        for x in ('e-%s-comb', 'e-%s-siber', 'c-%s-man', 'c-%s-comp'):
            for r in ('.gmz', '.p16'): shutil.copyfile(w+x % 'r-heavyt'+r, B+x % SYM+r)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
