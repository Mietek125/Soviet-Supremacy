"""spakuj_e.py <katalog renderow> <katalog wynikowy> [budynki]: pliki gry (duze i _small) budynkow obcych: obraz, cien, paleta, podglad stawiania i glowice.
Nazwy b-o-<ident> w Buildings/Obcy; przy wgrywaniu katalog przechodzi do Us, Ar albo Ru, zaleznie od nacji wpisu w buildings.txt. Zaczepienie jak w grze, rendery maja AY = 140."""
import sys, os; os.environ["OPENBLAS_NUM_THREADS"] = "1"; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'budynki', 'skrypty'))
from multiprocessing import Pool
import gm_zapis; gm_zapis.AY = 140; from gm_zapis import *
RAMPA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wiezyczka-arabska', 'skrypty', 'wzor', 'Buildings', 'Ar', 'b-a-bunker', 'b-a-bunker_0.p16')
ID = dict(baza='depot', magazyn='warehouse', warsztat='workshop', fabryka='factory', zbrojownia='armoury', koszary='barracks', lab_podstawowe='basiclab', lab_broni='weaponlab', lab_syberytowe='siberiumlab', lab_biologiczne='biologicallab', lab_opto='optolab', lab_chemiczne='chemicallab', lab_komputerowe='computerlab', fort='fort',
          rozb_gasienice='trackext', rozb_dziala='gunext', rozb_rakiety='rocketext', rozb_radio='radioext', rozb_radar='radarext', rozb_syberyt='siberiumext', rozb_szyjaca='stitchext', rozb_poduszkowce='hoverext', el_ropna='oilpower', el_sloneczna='solarpower', el_syberytowa='siberiumpower', szyb_naftowy='oilmine', kopalnia_syberytu='siberiummine',
          umocnienie='breastworks', bunkier='bunker', wiezyczka_auto='automaticturret', wiezyczka_zdalna='remoteturret', most_podstawowy='bridgebasic', most_ulepszony='bridgeupg')
GLOW = dict(bunkier=(-6, 44, -30, 53.4), wiezyczka_auto=(1, 30, 0, 0), wiezyczka_zdalna=(1, 34, 0, 0))      # (x, z) mocowania broni i (x, z) wylotu lufy glowicy z budynki_e.py
KOL = ('B1', 'B2', 'B3', 'M1', 'M1W', 'M2', 'M2W', 'M3')
def punkt(i, x, z, sk): t = np.radians(60-10*i); X, Y = x*np.cos(t), x*np.sin(t); return tuple(int(round(float(v))) for v in (X*sk, -(Y*KY+z*KZ)*sk, z*GLEB*(1 if sk == 1 else GLEB_MALY)))
def jeden(a):
    R, OUT, n, sk, gdzie, m = a; id_ = 'o-'+ID[n]; et = [e for e in KOL if os.path.exists('%s/%s/p00_dane_%s.png' % (R, n, e))]; ramp_ = np.frombuffer(open(RAMPA, 'rb').read(), '<u2')[:25]; kl = {(d, e): klatka(R+'/'+n, 'p%02d' % d, e, sk) for d in range(6) for e in et}
    pp = paleta(list(kl.values()), ramp_); K = '%s/%s/Obcy/b-%s/' % (OUT, gdzie, id_)
    for d in range(6):
        f = [kl[d, e] for e in et]; b = K+'b-%s_%d' % (id_, d); plik(b+'.gmz', 'Z', [gmz(indeksy(q, pp), q['z']) for q in f], m); plik(b+'.gms', 'S', [gms(q['cien'] & ~q['m']) for q in f]); open(b+'.p16', 'wb').write(pp.tobytes())
    pl = [kl[d, 'M1'] for d in range(6)]
    if n in GLOW:
        for s, e in enumerate(('M1', 'M2', 'M3'), 1):
            f = [klatka('%s/%s/g%d' % (R, n, i % 6), 'p%02d' % (i//6), e, sk) for i in range(36)]; pg = paleta(f, ramp_); px, pz, wx, wz = GLOW[n]; g = [gmz(indeksy(q, pg), q['z'], punkt(i, px, pz, sk)+(punkt(i, wx, wz, sk) if n == 'bunkier' and s < 3 else (0, 0, 0))) for i, q in enumerate(f)]; c = [gms(q['cien'] & ~q['m']) for q in f]
            for d in range(6): b = K+'a-%s_%d_%d' % (id_, s, d); plik(b+'.gmz', 'Z', g, m); plik(b+'.gms', 'S', c); open(b+'.p16', 'wb').write(pg.tobytes())
            if s == 1:
                for d in range(6): a, b = pl[d], f[6*d]; w = b['m'] & (~a['m'] | (b['z']+2 >= a['z'])); pl[d] = dict(rgb=np.where(w[..., None], b['rgb'], a['rgb']), m=a['m'] | b['m'], s=np.where(w, b['s'], a['s']), st=np.where(w, b['st'], a['st']))
    pv = paleta(pl, ramp_); p = '%s/%s/place/b-%s' % (OUT, gdzie, id_); plik(p+'.gmx', 'X', [gmx(indeksy(q, pv)) for q in pl], m); open(p+'.p16', 'wb').write(pv.tobytes()); return '%s %s klatek %d' % (id_, gdzie, len(et))
if __name__ == '__main__':
    with Pool(8) as P_:
        for x in P_.imap_unordered(jeden, [(sys.argv[1], sys.argv[2], n, sk, g, m) for n in (sys.argv[3].split() if len(sys.argv) > 3 else ID) for sk, g, m in ((DUZY, 'Buildings', False), (MALY, 'Buildings_small', True))]): print(x, flush=True)
