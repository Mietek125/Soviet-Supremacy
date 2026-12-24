"""spakuj.py <katalog renderow> <katalog moda> [budynki]: pliki gry (duze i _small) dla budynkow z budynki.py: obraz, cien, paleta i podglad stawiania."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from gm_zapis import *; from budynki import B, ET; from ow_sprites import read_gmz, decode; from podglad_dymu import gms_czyt
RAMPA = os.path.dirname(os.path.abspath(__file__))+'/../../wiezyczka-arabska/skrypty/wzor/Buildings/Ar/b-a-bunker/b-a-bunker_0.p16'
WZ = os.path.dirname(os.path.abspath(__file__))+'/wzor'
def ze_stara(f, n, d, e, gdzie):      # klatki budowy ulepszenia: gotowy poprzedni poziom (sprite z gry) stoi w srodku budowy, o widocznosci decyduje wysokosc punktu
    id_ = B[n]['stara']; b = '%s/%s/Us/b-%s/b-%s_%d' % (WZ, gdzie, id_, id_, d); kl_ = B[n].get('stara_klatka', 2); fr = read_gmz(b+'.gmz')[kl_]; i, z = decode(fr); v = np.frombuffer(open(b+'.p16', 'rb').read(512), '<u2').astype(int); C = np.stack([(v >> 11)*8.226, ((v >> 5) & 63)*4.048, (v & 31)*8.226], 1)
    yy, xx = np.nonzero(i); q, w = i[yy, xx], z[yy, xx]; Y, X = yy+fr[0][1]+AY, xx+fr[0][0]+AX; s_ = 1. if gdzie == 'Buildings' else MALY; h = w/GLEB/(1. if s_ == 1 else GLEB_MALY); ok = w >= f['z'][Y, X]*f['m'][Y, X]
    if e == 'B2': r = np.hypot((X-AX)/s_, ((Y-AY)/s_+h*KZ)/KY); ok &= np.where(h < 33, r < 20, r < 31) & (w >= f['z'][Y, X]*f['m'][Y, X]+2)      # bez bocznych skrzyn, zostaje sama wieza
    Y, X, q, w = Y[ok], X[ok], q[ok], w[ok]; f['rgb'][Y, X] = C[q]; f['z'][Y, X] = w; f['m'][Y, X] = True; f['s'][Y, X] = q < 25; f['st'][Y, X] = np.minimum(q, 24)
    if e == 'B2': return f
    if n == 'wieza_syberyt': f['cien'][:] = False      # cien daje sam sprite starej wiezy; nowe slupki w scenie wisza w powietrzu
    x, y, m = gms_czyt(b+'.gms', kl_); yy, xx = np.nonzero(m); f['cien'][yy+y+AY, xx+x+AX] = True; return f
def jeden(a):
    R, MOD, n, sk, gdzie, m = a; id_ = 'b-'+B[n]['ident']; rampa = np.frombuffer(open(RAMPA, 'rb').read(), '<u2')[:25]; kl = {(d, e): klatka(R+'/'+n, 'p%02d' % d, e, sk) for d in range(6) for e in B[n]['et']}
    if 'stara' in B[n]: [ze_stara(kl[d, e], n, d, e, gdzie) for d in range(6) for e in B[n].get('stara_et', ('B1', 'B2'))]
    pp = paleta(list(kl.values()), rampa); K = '%s/%s/%s/%s/' % (MOD, gdzie, B[n]['nac'], id_)
    for d in range(6):
        f = [kl[d, e] for e in B[n]['et']]; b = K+'%s_%d' % (id_, d); plik(b+'.gmz', 'Z', [gmz(indeksy(q, pp), q['z']) for q in f], m); plik(b+'.gms', 'S', [gms(q['cien'] & ~q['m']) for q in f]); open(b+'.p16', 'wb').write(pp.tobytes())
    pl = [kl[d, 'M1'] for d in range(6)]; pv = paleta(pl, rampa); p = '%s/%s/place/%s' % (MOD, gdzie, id_); plik(p+'.gmx', 'X', [gmx(indeksy(q, pv)) for q in pl], m); open(p+'.p16', 'wb').write(pv.tobytes()); return n+' '+gdzie
if __name__ == '__main__':
    with Pool(6) as P:
        for x in P.imap_unordered(jeden, [(sys.argv[1], sys.argv[2], n, sk, g, m) for n in (sys.argv[3].split(",") if len(sys.argv) > 3 else B) for sk, g, m in ((DUZY, 'Buildings', False), (MALY, 'Buildings_small', True))]): print(x)
