"""dodaj_do_moda.py <katalog moda> <katalog Data z paczek gry> <gra> <dziury> [--zapisz]: osobny mod testowy z budynkami obcych w miejscu amerykanskich.
Czyta pliki z paczek gry (wyciagnij_owp.py), wpisy USA dostaja obrazki b-o-*, brakujace rodzaje dostaja nowe numery 97-103. Bez zmian w .exe i bez dotykania SSMod.
<dziury>: katalog z plikami json z etapy_e.py (zmienna DZIURY), z nich sa punkty dymu i ognia."""
import sys, os, re, json, math, shutil, importlib.util
T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [T, T+'/../../budynki/skrypty']
sp = importlib.util.spec_from_file_location('wiez', T+'/../../wiezyczka-arabska/skrypty/dodaj_do_gry.py'); W = importlib.util.module_from_spec(sp); sp.loader.exec_module(W)
from gm_zapis import KY, KZ, GLEB, DUZY, MALY; SK = MALY/DUZY
wz = importlib.util.spec_from_file_location('spak', T+'/spakuj_e.py'); SP = importlib.util.module_from_spec(wz); wz.loader.exec_module(SP); ID = SP.ID
DUZE = 'baza magazyn warsztat fabryka zbrojownia koszary lab_podstawowe lab_broni lab_syberytowe lab_biologiczne lab_opto lab_chemiczne lab_komputerowe fort'.split()
# nazwa modelu: numery w buildings.txt; krotka = nowy wpis (numer, wzor w grze, rodzaj, nazwa)
NR = dict(baza=[1], magazyn=[2], zbrojownia=[3], koszary=[4], warsztat=[5], fabryka=[6], rozb_gasienice=[7], rozb_dziala=[8], rozb_rakiety=[9], rozb_radar=[11], rozb_syberyt=[12], most_podstawowy=[17], most_ulepszony=[18, 19], lab_podstawowe=[20], lab_broni=[21], lab_syberytowe=[22], lab_komputerowe=[23], lab_opto=[24],
          el_ropna=[25], el_sloneczna=[26], el_syberytowa=[27], szyb_naftowy=[28], kopalnia_syberytu=[29], umocnienie=[30], bunkier=[31], wiezyczka_auto=[32], fort=[33],
          rozb_radio=[(97, 11, 22, 'radio ext.')], rozb_szyjaca=[(98, 43, 23, 'stitching ext.')], rozb_poduszkowce=[(99, 7, 45, 'hovercraft ext.')], wiezyczka_zdalna=[(100, 31, 46, 'remote turret')], lab_biologiczne=[(101, 54, 13, 'biological lab')], lab_chemiczne=[(102, 24, 53, 'chemical lab')])
EF = {'M2': [(0, 199, 0), (1, 153, 0)], 'M3': [(0, 138, -4), (1, 136, -4), (2, 131, -3), (0, 200, 4), (3, 199, 2)]}
def etapy(n): return 7 if n in DUZE else 5 if n.startswith(('rozb', 'most')) else 6
def punkty(o, e, d, sk):
    r = []
    for i, (k, ef, dz) in enumerate(EF.get(e, ())):
        x, y, h, R = o[e][k]; a = math.radians(60-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); r.append((round(X*sk), round(-(Y*KY+h*KZ)*sk)-dz, round(h*GLEB)+4, ef, 0, 0, 0, 100, 80, i*7, 0, 0, 0, 0))
    return r
def blok(cfg, wzor, nr, nazwa, o, sk):
    w = []; typ = None; d = -1
    for l in re.sub(rb'^  BUILDING \d+ ".*?" \d', b'  BUILDING %d "%s" 1' % (nr, nazwa.encode()), W.blok(cfg, wzor), count=1).split(b'\r\n'):
        s = l.split()
        if s[:1] == [b'TYPE']: typ = (s[1]+s[2]).decode()
        if s[:1] == [b'DIR']: d = int(s[1])
        if s[:1] == [b'POINT']: continue
        if s[:1] == [b'END_POINTS']: w += [b'      POINT '+b' '.join(b'%d' % x for x in q)+b' NO NO' for q in punkty(o, typ, d, sk)]
        w.append(l)
    return b'\r\n'.join(w)
def wpis(txt, i): return re.search(rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % i, txt, re.M).group()
def pole(s, k, v): s, n = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), s, count=1); assert n, k; return s
if __name__ == '__main__':
    M, D, GRA, DZ = sys.argv[1:5]; assert 'SSMod' not in os.path.abspath(M).split(os.sep)[-1]; txt = open(D+'/GameInit/buildings.txt', 'rb').read(); wyn = {}; nowe = b''
    for n, l in NR.items():
        for q in l:
            if isinstance(q, int): s = wpis(txt, q); t = pole(s, 'IDENT', 'o-'+ID[n]); txt = txt.replace(s, t)
            else:
                nr, wz_, kind, nazwa = q; s = wpis(txt, wz_)
                for k, v in (('BUILDING', str(nr)), ('NAME', '"E(Am. %s)C(Am. %s)"' % (nazwa, nazwa)), ('NATION', '1'), ('KIND', str(kind)), ('IDENT', 'o-'+ID[n]), ('TECHNOLOGY', '0')):
                    if k == 'TECHNOLOGY' and b'TECHNOLOGY' not in s: continue
                    s = pole(s, k, v)
                nowe += s
    kon = re.search(rb'^[ \t]*END_OF_BUILDINGS', txt, re.M).start(); wyn['GameInit/buildings.txt'] = txt[:kon]+nowe+txt[kon:]
    for mala, sk in (('', 1.), ('small_', SK)):
        p = [x for x in (D+'/GameInit/buildings_%sanim.bin' % mala,)][0]; cfg = c0 = open(D+'/buildings_%sanim_cfg.txt' % mala, 'rb').read(); h, r, k = W.bincyt(open(p, 'rb').read()); B0 = dict(r); N = dict(r); r_ = [i for i, _ in r]
        for nr in sorted(q[0] for l in NR.values() for q in l if not isinstance(q, int)):      # wersja _small w paczce konczy sie na 96: dopisuje brakujace rekordy
            if nr not in N: kon = re.search(rb'(?m)^ *END_(?:OF_)?BUILDINGS', cfg).start(); cfg = cfg[:kon]+re.sub(rb'^  BUILDING \d+ ".*?"', b'  BUILDING %d ""' % nr, W.blok(c0, 7), count=1)+cfg[kon:]; N[nr] = b''; r_.append(nr)
        h = h[:4]+len(r_).to_bytes(2, 'little')
        for n, l in NR.items():
            o = json.load(open('%s/%s.json' % (DZ, n))); wzor = {7: 6, 5: 7, 6: 32 if n in ('wiezyczka_auto',) else 31 if n in ('bunkier', 'wiezyczka_zdalna') else 25}[etapy(n)]
            for q in l:
                nr = q if isinstance(q, int) else q[0]; st = W.blok(cfg, nr); naz = re.search(rb'"(.*?)"', st).group(1).decode('latin1') if isinstance(q, int) else 'Am. '+q[3]; nb = blok(c0, wzor, nr, naz, o, sk); cfg = cfg.replace(st, nb); assert nr in N, nr; N[nr] = W.bin_z_cfg(nb, B0[wzor], nr)
        b = h+b''.join(N[i] for i in r_)+k; W.bincyt(b); wyn['GameInit/buildings_%sanim.bin' % mala] = b; wyn['buildings_%sanim_cfg.txt' % mala] = cfg
    print({k: len(v) for k, v in wyn.items()})
    if '--zapisz' in sys.argv:
        for k, v in wyn.items(): q = M+'/Data/'+k; os.makedirs(os.path.dirname(q), exist_ok=True); open(q, 'wb').write(v)
        for g in ('Buildings', 'Buildings_small'):
            shutil.copytree('%s/%s/Obcy' % (GRA, g), '%s/%s/Us' % (M, g), dirs_exist_ok=True); shutil.copytree('%s/%s/place' % (GRA, g), '%s/%s/place' % (M, g), dirs_exist_ok=True)
        print('zapisane w', M)
