"""podmien_wyglad.py <katalog renderow> <katalog z spakuj.py> <budynek z budynki.py> [--zapisz]: podmienia obrazki i animacje (dym, ogien) JEDNEGO budynku juz obecnego w grze. Nie rusza buildings.txt ani nazw."""
import sys; from dodaj_do_gry import *
R, PAK, n = sys.argv[1:4]; B[n] = B_[n]; nr = B[n]['nr']; b, cfg = open(BIN, 'rb').read(), open(CFG, 'rb').read(); h, r, k = W.bincyt(b); D = dict(r); w = B[n].get('wzor', WZOR)
nb = blok_cfg(R, n, cfg); st = W.blok(cfg, nr); assert cfg.count(st) == 1; c2 = cfg.replace(st, nb); N = dict(D); N[nr] = W.bin_z_cfg(nb, D[w], nr); b2 = h+b''.join(N[i] for i, _ in r)+k
E2 = dict(W.bincyt(b2)[1]); print('zmienione rekordy bin:', [i for i in D if D[i] != E2[i]], '| zmienione bloki cfg:', [i for i in D if W.blok(cfg, i) != W.blok(c2, i)])
print(b'\n'.join(l for l in nb.split(b'\r\n') if b'IFW' in l or b'TYPE M' in l).decode())
if '--zapisz' in sys.argv:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S'); os.makedirs(kop); [shutil.copy2(q, kop) for q in (BIN, CFG)]
    for g in ('Buildings', 'Buildings_small'): shutil.copytree('%s/%s/%s/b-%s' % (PAK, g, B[n]['nac'], B[n]['ident']), '%s/%s/%s/b-%s' % (W.M, g, B[n]['nac'], B[n]['ident']), dirs_exist_ok=True); [shutil.copy2('%s/%s/place/b-%s.%s' % (PAK, g, B[n]['ident'], x), '%s/%s/place/' % (W.M, g)) for x in ('gmx', 'p16')]
    assert open(BIN, 'rb').read() == b and open(CFG, 'rb').read() == cfg; open(BIN, 'wb').write(b2); open(CFG, 'wb').write(c2); print('zapisane, kopia w', kop)
