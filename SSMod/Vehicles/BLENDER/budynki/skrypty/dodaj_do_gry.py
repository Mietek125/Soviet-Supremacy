"""dodaj_do_gry.py <katalog renderow> <katalog z spakuj.py> [--zapisz]: dopisuje budynki z budynki.py jako nowe wpisy (buildings.txt, buildings_anim.bin, buildings_anim_cfg.txt, BuildNames.wri) i kopiuje obrazki. PO NIM zawsze uruchom funkcje_budynkow.py --zapisz (koszty, ulepszenie 27->102, rozbudowa 104).
Czyta aktualne pliki z dysku i zmienia tylko wlasne numery. Mozna uruchamiac wielokrotnie. Bez --zapisz tylko sprawdza. Dym i ogien wg ../../wiezyczka-arabska/skrypty/DYM-I-OGIEN.md."""
import sys, os, re, math, time, shutil, struct, importlib.util
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T); from gm_zapis import klatka, KY, KZ, GLEB, AX, AY, np; from budynki import B as B_; B = {k: q for k, q in B_.items() if not q.get('osobno')}
sp = importlib.util.spec_from_file_location('wiez', T+'/../../wiezyczka-arabska/skrypty/dodaj_do_gry.py'); W = importlib.util.module_from_spec(sp); sp.loader.exec_module(W)
G, TXT, BIN, CFG, WZOR = W.G, W.TXT, W.BIN, W.CFG, 27; WRI = [G+'BuildNames.wri', G+'#POL/BuildNames.wri']      # wzor = elektrownia syberytowa USA (3 etapy budowy, 3 stany)
EF = {'M2': [(0, 199, 0), (1, 153, 0)], 'M3': [(0, 138, -4), (1, 136, -4), (2, 131, -3), (0, 200, 4), (3, 199, 2)]}      # (ktora dziura, numer efektu, przesuniecie w pionie)
def punkty(R, n, faza, d, _c={}):
    et = B[n]['et']
    if not 0 <= faza < len(et): return []
    e0 = et[faza]; e = e0.rstrip('W')
    if e not in EF and e0[-1] != 'W' and not (e == 'M1' and 'dym' in B[n]): return []
    if (R, n, e, d) not in _c: _c[R, n, e, d] = klatka(R+'/'+n, 'p%02d' % d, e)
    f = _c[R, n, e, d]; z, m = f['z'].astype(int), f['m']; o = []
    for i, (k, ef, dz) in enumerate(EF.get(e, ())):
        x, y, h, r = B[n][e][k]; h = min(h, B[n]['skos'][0]+B[n]['skos'][1]*x+B[n]['skos'][2]*y-2) if e == 'M3' else h; a = math.radians(B[n]['ob']-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); sx, sy = round(X), round(-(Y*KY+h*KZ)); px, py = AX+sx, AY+sy
        okno = lambda x0, x1, y0, y1: (z*m)[max(py+y0, 0):max(py+y1, 0), max(px+x0, 0):px+x1]
        przod = np.median(okno(-3, 4, -3, 4)) <= (h+r*.6)*GLEB                       # czy dziury nie zaslania blizsza czesc budynku
        o.append((sx, sy-dz, (int(okno(-16, 17, -50, 8).max())+2) if przod else round(h*GLEB), ef, 0, 0, 0, 100, 80, i*7, 0, 0, 0, 0))
    if e in ('M1', 'M2'):                                                               # dymek z rakiet podczas pracy, wzor: budynek 9 (efekt 144, przesuniecie 10, IFW)
        for i, (x, y, h, ef) in enumerate(B[n].get('dym', ())):
            a = math.radians(B[n]['ob']-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); o.append((round(X), round(-(Y*KY+h*KZ)), round(h*GLEB)+2, ef, 0, 0, 0, 100, 100, 10+i*8, 0, 0, 0, 0, 'NO IFW'))
    if e0[-1] == 'W':                                                                  # para z komina podczas pracy (warunek IFW jak w laboratoriach z gry)
        for i, (x, y, h, ef) in enumerate(B[n]['praca2' if e == 'M2' else 'praca']):
            a = math.radians(B[n]['ob']-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); o.append((round(X), round(-(Y*KY+h*KZ)), round(h*GLEB)+2, ef, 0, 0, 0, 100, 100, i*20, 0, 0, 0, 0, 'NO IFW'))
    return o
def obrys(R, n): return sorted({(int(a), int(b)) for w, a, b in (l.split() for l in open(R+'/'+n+'/ksztalt.txt')) if float(w) >= (.5 if B[n]['flek'] == 1 else .4)} | {(-1, -1), (0, -1), (-1, 0), (0, 0), (1, 0), (0, 1), (1, 1)})      # co najmniej siedem heksow jak male budynki z gry
def ksztalt(txt, nr): return re.search(rb'(?ms)^[ \t]*BUILDING +%d *\r?\n.*?^[ \t]*(SHAPE [^\r\n]*)' % nr, txt).group(1).decode().strip()
# Drugi poziom budynku z gry (klucz 'ulepsza'): ten sam KIND i obrys co poziom pierwszy. Gra szuka celu ulepszenia po rodzaju i zawsze trafia w pierwszy wpis, ale liczbe mniejsza od -1 bierze wprost jako numer budynku, stad UPGRADED_TO -105.
def poziom1(txt):
    for q in B.values():
        if 'ulepsza' not in q: continue
        wz = rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d).*\n)*?(?=[ \t]*IDENT )' % q['ulepsza']; s = re.search(wz, txt, re.M).group(); assert re.search(rb'KIND +%d\s' % q['kind'], s); assert b'UPGRADED_TO' not in s or b'UPGRADED_TO -%d' % q['nr'] in s
        if b'UPGRADED_TO' not in s: txt = txt.replace(s, s+b'      UPGRADED_TO -%d\r\n' % q['nr'])
    return txt
def wpis(R, n, txt):
    b = B[n]
    if 'wzor' in b:      # modul laboratorium: kopia wpisu z gry z innym numerem, nazwa, rodzajem i obrazkiem
        s = re.search(rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d).*\n)*?[ \t]*IDENT +\S+\r?\n' % b['wzor'], txt, re.M).group()
        for k_, v_ in (('BUILDING', '%d ' % b['nr']), ('NAME', '"E(%s)C(%s)"' % (b['en'], b['en'])), ('KIND', str(b['kind'])), ('IDENT', b['ident'])):
            s, ile = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k_.encode(), lambda m: m.group(1)+v_.encode(), s); assert ile == 1, k_
        return s
    if 'ulepsza' in b: return ('    BUILDING  %d \n      NAME "E(%s)C(%s)"\n      NATION 1\n      KIND %d\n      OIL 0\n      SIBERIUM 0\n      CANS 30\n      TIME 100\n      POWER %d\n      ATTACK 0\n      DEFENSE 60\n      HUMANS 0\n      OBSTACLE 1\n      %s\n      FLEK_TYPE %d\n      ENTRANCES 0\n      UPGRADED_FROM %d\n      IDENT %s\n' % (b['nr'], b['en'], b['en'], b['kind'], b['moc'], ksztalt(txt, b['ulepsza']), b['flek'], b['kind'], b['ident'])).replace('\n', '\r\n').encode()
    s = obrys(R, n); s.sort(key=lambda q: (q[1], q[0])); assert (0, 0) in s; return ('    BUILDING  %d \n      NAME "E(%s)C(%s)"\n      NATION 1\n      KIND %d\n      OIL 0\n      SIBERIUM 0\n      CANS 30\n      TIME 100\n      POWER 0\n      ATTACK 0\n      DEFENSE 60\n      HUMANS 0\n      OBSTACLE %d\n      SHAPE %d   %s\n      FLEK_TYPE %d\n      ENTRANCES 0\n      IDENT %s\n' % (b['nr'], b['en'], b['en'], b['kind'], 1, len(s), '  '.join('%d %d' % q for q in s), b['flek'], b['ident'])).replace('\n', '\r\n').encode()
def blok_cfg(R, n, cfg):
    w = []; faza = d = -1
    for l in re.sub(rb'^  BUILDING \d+ ".*?"', b'  BUILDING %d "%s"' % (B[n]['nr'], B[n]['en'].encode()), W.blok(cfg, B[n].get('wzor', WZOR)), count=1).split(b'\r\n'):
        s = l.split()
        if s[:1] == [b'PHASE']: faza = int(s[1])
        if s[:1] == [b'DIR']: d = int(s[1])
        if s[:1] == [b'POINT']: continue
        if s[:1] == [b'END_POINTS']: w += [b'      POINT '+b' '.join(b'%d' % x for x in q[:14])+(b' '+q[14].encode() if len(q) > 14 else b' NO NO') for q in punkty(R, n, faza, d)]
        w.append(l)
    return b'\r\n'.join(w)
if __name__ == '__main__':
    R, PAK = sys.argv[1:3]; ZAP = '--zapisz' in sys.argv; txt, b, cfg = (open(q, 'rb').read() for q in (TXT, BIN, CFG)); wr = [open(q, 'rb').read() for q in WRI]; h, r, k = W.bincyt(b); D = dict(r); N = dict(D); assert W.bin_z_cfg(W.blok(cfg, WZOR), D[WZOR], WZOR) == D[WZOR]
    MOJE = {q['nr']: q for q in B.values()}; RODZ = {q['kind'] for q in B.values() if 'ulepsza' not in q}; t2 = txt
    for i, q in MOJE.items(): t2 = re.sub(rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*?[ \t]*IDENT +%s\r?\n' % (i, q['ident'].encode()), b'', t2, flags=re.M)      # poprzednia wersja wlasnych wpisow
    zaj = {int(x) for x in re.findall(rb'^[ \t]*BUILDING +(\d+)', t2, re.M)}; assert not zaj & set(MOJE), ('numery zajete', zaj & set(MOJE)); assert not {int(x) for x in re.findall(rb'^[ \t]*KIND +(\d+)', t2, re.M)} & RODZ, 'rodzaj zajety'
    kon = re.search(rb'^[ \t]*END_OF_BUILDINGS', t2, re.M).start(); t2 = poziom1(t2[:kon]+b''.join(wpis(R, n, txt) for n in B)+t2[kon:]); c2 = cfg
    for n, q in B.items():
        st = W.blok(c2, q['nr']); assert b'""' in st.split(b'\n')[0] or q['en'].encode() in st.split(b'\n')[0], st[:60]; nb = blok_cfg(R, n, cfg); c2 = c2.replace(st, nb); N[q['nr']] = W.bin_z_cfg(nb, D[q.get('wzor', WZOR)], q['nr'])
    b2 = h+b''.join(N[i] for i, _ in r)+k; W.bincyt(b2); w2 = []
    for x, jez in zip(wr, ('en', 'pl')):
        s = x.decode('utf-16'); s = '\r\n'.join(l for l in s.rstrip().split('\r\n') if not re.match(r'(%s)\s' % '|'.join(map(str, RODZ)), l) and l not in ('51 "rocket tower"', '51 "Wieża rakietowa"')); s += ''.join('\r\n%d "%s"' % (q['kind'], q[jez][4:] if jez == 'en' else q[jez]) for q in {q['kind']: q for q in B.values() if 'ulepsza' not in q}.values())+'\r\n'; w2.append(b'\xff\xfe'+s.encode('utf-16-le'))
    bl = lambda t: {m.group(1): m.group() for m in re.finditer(rb'^[ \t]*BUILDING +(\d+).*?(?=^[ \t]*BUILDING +\d|^[ \t]*END_OF_BUILDINGS)', t, re.S | re.M)}; A, Z = bl(txt), bl(t2); print('zmienione istniejace wpisy buildings.txt:', [i for i in A if A[i] != Z.get(i) and int(i) not in MOJE], '| nowe:', [int(i) for i in Z if i not in A]); print('zmienione rekordy bin:', [i for i in D if D[i] != N[i]])
    print('zmienione bloki cfg:', [i for i in D if W.blok(cfg, i) != W.blok(c2, i)]); print(b''.join(wpis(R, n, txt) for n in B).decode().replace('\r', '') if not ZAP else '')
    if ZAP:
        for n in B: print(n, [[p[:4] for p in punkty(R, n, f, 0)] for f in range(len(B[n]['et']))])
        kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S'); os.makedirs(kop+'/POL')
        for q in (TXT, BIN, CFG, WRI[0]): shutil.copy2(q, kop)
        shutil.copy2(WRI[1], kop+'/POL')
        for g in ('Buildings', 'Buildings_small'): shutil.copytree(PAK+'/'+g, W.M+'/'+g, dirs_exist_ok=True)
        for q, a, n in zip([TXT, BIN, CFG]+WRI, [txt, b, cfg]+wr, [t2, b2, c2]+w2): assert open(q, 'rb').read() == a, 'plik zmienil sie w trakcie'; open(q, 'wb').write(n)
        print('zapisane, kopia w', kop)
