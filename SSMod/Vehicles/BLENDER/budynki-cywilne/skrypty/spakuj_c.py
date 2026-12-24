"""spakuj_c.py <katalog renderow> <katalog wynikowy> [budynki]: pliki gry (duze i _small) budynkow cywilnych: b-<ident> w Buildings/Ru i Buildings_small/Ru oraz podglad stawiania w place."""
import sys, os; os.environ["OPENBLAS_NUM_THREADS"] = "1"; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(T, '..', '..', 'budynki', 'skrypty'))
from multiprocessing import Pool
import gm_zapis; gm_zapis.SW, gm_zapis.SH, gm_zapis.AX, gm_zapis.AY = 280, 240, 110, 160; from gm_zapis import *
RAMPA = os.path.join(T, '..', '..', 'wiezyczka-arabska', 'skrypty', 'wzor', 'Buildings', 'Ar', 'b-a-bunker', 'b-a-bunker_0.p16')
ID = dict(dom='r-civilhouse', blok='r-civilblock', ratusz='r-cityhall'); ET = ('B1', 'B2', 'M1', 'M1W', 'M2', 'M2W', 'M3')
def jeden(a):
    R, OUT, n, sk, gdzie, m = a; id_ = 'b-'+ID[n]; ramp_ = np.frombuffer(open(RAMPA, 'rb').read(), '<u2')[:25]; kl = {(d, e): klatka(R+'/'+n, 'p%02d' % d, e, sk) for d in range(6) for e in ET}; pp = paleta(list(kl.values()), ramp_); K = '%s/%s/Ru/%s/' % (OUT, gdzie, id_)
    for d in range(6): f = [kl[d, e] for e in ET]; b = K+'%s_%d' % (id_, d); plik(b+'.gmz', 'Z', [gmz(indeksy(q, pp), q['z']) for q in f], m); plik(b+'.gms', 'S', [gms(q['cien'] & ~q['m']) for q in f]); open(b+'.p16', 'wb').write(pp.tobytes())
    pl = [kl[d, 'M1'] for d in range(6)]; pv = paleta(pl, ramp_); p = '%s/%s/place/%s' % (OUT, gdzie, id_); plik(p+'.gmx', 'X', [gmx(indeksy(q, pv)) for q in pl], m); open(p+'.p16', 'wb').write(pv.tobytes()); return n+' '+gdzie
if __name__ == '__main__':
    with Pool(4) as P_:
        for x in P_.imap_unordered(jeden, [(sys.argv[1], sys.argv[2], n, sk, g, m) for n in sys.argv[3].split() for sk, g, m in ((DUZY, 'Buildings', False), (MALY, 'Buildings_small', True))]): print(x, flush=True)
