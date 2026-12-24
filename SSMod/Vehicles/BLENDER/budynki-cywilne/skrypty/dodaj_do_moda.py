"""dodaj_do_moda.py <katalog moda> <paczka z spakuj_c.py> <dziury> <Data z paczek gry> "dom=NR blok=NR" [--zapisz]
Dopisuje budynki cywilne jako nowe wpisy do dowolnego moda (nie do SSMod). Jesli mod nie ma wlasnych plikow danych, startuje od plikow gry. Bez zmian w .exe; przed zapisem robi kopie .przed_cywilnymi.
Rodzaj (KIND) 5 = koszary: 6 osob w srodku, bez magazynu i bez pradu; mozna go zmienic w buildings.txt. Wzor klatek i obrysu: dom = sklad RU 65, blok = laboratorium RU 77."""
import sys, os, re, json, math, shutil, importlib.util
T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [T, T+'/../../budynki/skrypty']
sp = importlib.util.spec_from_file_location('wiez', T+'/../../wiezyczka-arabska/skrypty/dodaj_do_gry.py'); W = importlib.util.module_from_spec(sp); sp.loader.exec_module(W)
from gm_zapis import KY, KZ, GLEB, GLEB_MALY, MALY; from spakuj_c import ID
OPIS = dict(dom=(65, 5, 'civil house', 'Dom mieszkalny', 20), blok=(77, 5, 'civil block', 'Blok mieszkalny', 60), ratusz=(33, 35, 'city hall', 'Ratusz', 100)); KL = 65      # (wzor obrysu, KIND, nazwa, nazwa polska, CANS); KL = budynek o 7 klatkach, z ktorego sa fazy
EF = {'M2': [(0, 199, 0), (1, 153, 0)], 'M3': [(0, 138, -4), (1, 136, -4), (2, 131, -3), (0, 200, 4), (3, 199, 2)]}
def punkty(o, e, d, sk):
    r = []
    for i, (k, ef, dz) in enumerate(EF.get(e, ())): x, y, h, _ = o[e][k]; a = math.radians(60-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); r.append((round(X*sk), round(-(Y*KY+h*KZ)*sk)-dz, min(255, round(h*GLEB*(1 if sk == 1 else GLEB_MALY))+4), ef, 0, 0, 0, 100, 80, i*7, 0, 0, 0, 0))
    return r
def blok(c0, nr, nazwa, o, sk):
    b = W.blok(c0, KL); nl = b'\r\n' if b'\r\n' in b else b'\n'; w = []; typ = None; d = -1
    for l in re.sub(rb'^  BUILDING \d+ ".*?"', b'  BUILDING %d "%s"' % (nr, nazwa.encode()), b, count=1).split(nl):
        s = l.split()
        if s[:1] == [b'TYPE']: typ = (s[1]+s[2]).decode()
        if s[:1] == [b'DIR']: d = int(s[1])
        if s[:1] == [b'POINT']: continue
        if s[:1] == [b'END_POINTS']: w += [b'      POINT '+b' '.join(b'%d' % x for x in q)+b' NO NO' for q in punkty(o, typ, d, sk)]
        w.append(l)
    return nl.join(w)
def wpis(t, i): return re.search(rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % i, t, re.M).group()
def pole(s, k, v): s, n = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), s, count=1); assert n, k; return s
if __name__ == '__main__':
    M, PAK, DZ, D = [os.path.abspath(x) for x in sys.argv[1:5]]; NR = {k: int(v) for k, v in (x.split('=') for x in sys.argv[5].split())}; assert os.path.basename(M) != 'SSMod', 'nie do SSMod'
    cz = lambda k: open((M+'/Data/' if os.path.exists(M+'/Data/'+k) else D+'/')+k, 'rb').read(); txt = cz('GameInit/buildings.txt'); t0 = open(D+'/GameInit/buildings.txt', 'rb').read(); wyn = {}; nowe = b''
    for n, nr in NR.items():
        assert not re.search(rb'(?m)^[ \t]*BUILDING +%d *\r?$' % nr, txt), 'numer %d zajety' % nr; wz, kind, en, pl, cans = OPIS[n]; s = wpis(t0, wz); s = re.sub(rb'(?m)^[ \t]*UPGRADED_(TO|FROM)[^\n]*\n', b'', s)
        for k, v in (('BUILDING', str(nr)), ('NAME', '"E(%s)C(%s)"' % (en, en)), ('NATION', '3'), ('KIND', str(kind)), ('CANS', str(cans)), ('POWER', '0'), ('DEFENSE', '165'), ('HUMANS', '6'), ('IDENT', ID[n]), ('TECHNOLOGY', '0')): s = pole(s, k, v)
        nowe += s
    kon = re.search(rb'^[ \t]*END_OF_BUILDINGS', txt, re.M).start(); wyn['GameInit/buildings.txt'] = txt[:kon]+nowe+txt[kon:]
    for mala, sk in (('', 1.), ('small_', MALY)):
        a, c = 'GameInit/buildings_%sanim.bin' % mala, 'buildings_%sanim_cfg.txt' % mala; cfg = cz(c); c0 = open(D+'/'+c, 'rb').read(); h, r, k = W.bincyt(cz(a)); wz = dict(W.bincyt(open(D+'/'+a, 'rb').read())[1])[KL]; r = list(r)
        for n, nr in NR.items():
            nb = blok(c0, nr, OPIS[n][2], json.load(open('%s/%s.json' % (DZ, n))), sk); cfg = re.sub(rb'(?ms)^  BUILDING %d ".*?^  END_BUILDING\r?\n' % nr, b'', cfg); kon = re.search(rb'(?m)^ *END_(?:OF_)?BUILDINGS', cfg).start(); cfg = cfg[:kon]+nb+cfg[kon:]; r = [q for q in r if q[0] != nr]+[(nr, W.bin_z_cfg(nb, wz, nr))]      # gra ma puste rekordy animacji do 97, wolny numer w buildings.txt wystarcza
        b = h[:4]+len(r).to_bytes(2, 'little')+b''.join(x for _, x in r)+k; assert [i for i, _ in W.bincyt(b)[1]] == [i for i, _ in r]; wyn[a], wyn[c] = b, cfg
    print({k: len(v) for k, v in wyn.items()}); print(nowe.decode('latin1'))
    if '--zapisz' in sys.argv:
        for k, v in wyn.items():
            q = M+'/Data/'+k; os.makedirs(os.path.dirname(q), exist_ok=True)
            if os.path.exists(q): shutil.copy2(q, q+'.przed_cywilnymi')
            open(q, 'wb').write(v)
        for g in ('Buildings', 'Buildings_small'): [shutil.copytree('%s/%s/Ru/b-%s' % (PAK, g, ID[n]), '%s/%s/Ru/b-%s' % (M, g, ID[n]), dirs_exist_ok=True) for n in NR]; os.makedirs('%s/%s/place' % (M, g), exist_ok=True); [shutil.copy2('%s/%s/place/b-%s%s' % (PAK, g, ID[n], e), '%s/%s/place/' % (M, g)) for n in NR for e in ('.gmx', '.p16')]
        print('zapisane w', M)
