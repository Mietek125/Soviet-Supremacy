"""wgraj_etapy.py <katalog z spakuj.py> <budynki po przecinku> [--zapisz]: podmienia w grze obrazki budynkow (.gmz, .gms, .p16), gdy zmienily sie tylko klatki budowy.
Sprawdza, ze liczba klatek jest ta sama, a gotowe i uszkodzone klatki maja ten sam obrys, glebie i prawie te sama barwe. Nie rusza animacji, nazw ani podgladu stawiania."""
import sys, os, shutil, time; from budynki import B; from ow_sprites import *
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T.replace('\\', '/')))))+'/'
if __name__ == '__main__':
    P = sys.argv[1]; kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_etapy/'; zle = 0
    for n in sys.argv[2].split(','):
        et = B[n]['et']; w = []
        for g in ('Buildings', 'Buildings_small'):
            k = '%s/%s/b-%s/' % (g, B[n]['nac'], B[n]['ident'])
            for d in range(6):
                q = k+'b-%s_%d' % (B[n]['ident'], d); a, b = read_gmz(M+q+'.gmz'), read_gmz(P+'/'+q+'.gmz'); assert len(a) == len(b) == len(et), (n, len(a), len(b)); pa, pb = read_p16(M+q+'.p16', {0: (30, 60, 220)}), read_p16(P+'/'+q+'.p16', {0: (30, 60, 220)})
                for i, e in enumerate(et):
                    if e[0] == 'B': continue
                    (ia, za), (ib, zb) = decode(a[i]), decode(b[i])
                    if a[i][0] != b[i][0] or ia.shape != ib.shape: w.append((e, d, 'inny kadr', a[i][0], b[i][0])); continue
                    m = ia > 0; r = np.abs(rgba(a[i], pa)[m][:, :3].astype(int)-rgba(b[i], pb)[m][:, :3].astype(int)).mean()
                    if (m != (ib > 0)).any() or (za[m] != zb[m]).any() or r > 4: w.append((e, d, 'inne piksele', int((m != (ib > 0)).sum()), int((za != zb).sum()), round(float(r), 1)))
        print(n, 'gotowe klatki bez zmian' if not w else w[:4]); zle += len(w)
    if '--zapisz' in sys.argv:
        assert not zle, 'gotowe klatki roznia sie od gry, nic nie zapisuje'
        for n in sys.argv[2].split(','):
            for g in ('Buildings', 'Buildings_small'):
                k = '%s/%s/b-%s' % (g, B[n]['nac'], B[n]['ident']); shutil.copytree(M+k, kop+k); shutil.copytree(P+'/'+k, M+k, dirs_exist_ok=True)
        print('zapisane, kopia', kop)
