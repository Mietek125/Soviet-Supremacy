"""dodaj_do_gry.py <katalog z spakuj.py> [--zapisz]: kopiuje obrazki do moda, budynek 100 dostaje IDENT a-remoteturret i wlasne punkty dymu/ognia (cfg dla buded + bin dla gry).
Czyta aktualne pliki z dysku, zmienia tylko budynek 100, robi kopie do kopie/<data>. Mozna uruchamiac wielokrotnie. Bez --zapisz tylko sprawdza."""
import os, re, sys, struct, shutil, math, time
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T)))); G = M+'/Data/GameInit/'; TXT, BIN, CFG = G+'buildings.txt', G+'buildings_anim.bin', M+'/Data/buildings_anim_cfg.txt'
NR, WZOR, NAZWA = 100, 62, 'a-remoteturret'; KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5
# (promien, kat, wysokosc) w ukladzie modelu dla kierunku 0, numer efektu = pozycja w buildings_efects.txt liczona od 0
EFEKTY = {4: [((33, 135, 6), 199), ((31, 300, 6), 153)],                                                          # uszkodzona: dwa dymy
          5: [((31, 109, 3), 138), ((31, 218, 3), 136), ((13, 350, 13), 131), ((31, 349, 3), 200), ((17, 165, 9), 199)]}   # prawie zniszczona: trzy ognie i dwa dymy
def punkty(faza, d):
    r = []
    for i, ((pr, kat, z), ef) in enumerate(EFEKTY.get(faza, ())):
        a = math.radians(kat-60*d); x, y = pr*math.cos(a), pr*math.sin(a); sy = -(y*KY+z*KZ); przod = y < 2
        r.append((round(x), round(sy), 22 if przod else round(z*.5585)+4, ef, 0, 0, 0, 100, 80, i*7, 0, 0, 0, 0))      # 80 = szybkosc, i*7 = przesuniecie w czasie
    return r
def bincyt(d):      # -> naglowek, [(id, bajty rekordu)], koniec
    p = 6; n = struct.unpack_from('<H', d, 4)[0]; r = []; u = lambda q: struct.unpack_from('<H', d, q)[0]
    for _ in range(n):
        s = p; i, ob, ost = struct.unpack_from('<3H', d, p); p += 6
        for f in range(0 if ost == 0xffff else ost+1):
            assert u(p) == f and d[p+2:p+3] in b'BM' and u(p+10) == 1234, (i, f, p); pkt = d[p+12]; p += 13
            if pkt:
                for _ in range(6): k = u(p); p += 2+30*k
            assert u(p) == 4321, (i, f, p); p += 2
        assert u(p) == 7777, (i, p); p += 2; r.append((i, d[s:p]))
    assert d[p:] == b'\x57\x04', d[p:p+9]; return d[:6], r, d[p:]
def blok(cfg, i): return re.search(rb'^  BUILDING %d ".*?^  END_BUILDING\r?\n' % i, cfg, re.S | re.M).group()
def bin_z_cfg(b, wz, nr):      # rekord bin z bloku cfg; naglowki faz (litery flag) z rekordu wzorcowego wz
    fazy = re.split(rb'^    PHASE \d+\r?\n', b, flags=re.M)[1:]; o = bytearray(struct.pack('<H', nr)+wz[2:6]); p = 6
    for f in fazy:
        pkt = wz[p+12]; naglowek = wz[p:p+12]; p += 13
        if pkt:
            for _ in range(6): p += 2+30*struct.unpack_from('<H', wz, p)[0]
        p += 2; dirs = [re.findall(rb'^ *POINT (.*?)\r?$', x, re.M) for x in re.split(rb'^ *DIR \d\r?\n', f, flags=re.M)[1:]]; assert len(dirs) == 6; ma = any(dirs); o += naglowek+bytes([ma])
        if ma:
            for l in dirs:
                o += struct.pack('<H', len(l))
                for q in l: v = q.split(); n = [int(x) for x in v[:14]]; o += struct.pack('<5h2B2Bi6h', *n[:7], v[14] != b'NO', v[15] != b'NO', *n[7:14])
        o += b'\xe1\x10'
    return bytes(o+b'\x61\x1e')
if __name__ == '__main__':
    PAK = sys.argv[1]; ZAP = '--zapisz' in sys.argv; txt, b, cfg = (open(q, 'rb').read() for q in (TXT, BIN, CFG)); h, r, k = bincyt(b); D = dict(r); assert h+b''.join(x for _, x in r)+k == b
    assert bin_z_cfg(blok(cfg, WZOR), D[WZOR], WZOR) == D[WZOR], 'przeliczanie cfg na bin nie zgadza sie na oryginalnym bunkrze'
    m = re.search(rb'^[ \t]*BUILDING +%d *\r?\n.*?^[ \t]*IDENT +(\S+)' % NR, txt, re.S | re.M); assert m and b'Ar. remote turret' in m.group() and m.group().count(b'BUILDING') == 1, 'nie ten budynek'; txt2 = txt[:m.start(1)]+NAZWA.encode()+txt[m.end(1):]
    nl = b'\r\n' if b'\r\n' in blok(cfg, WZOR) else b'\n'; faza = d = -1; w = []
    for l in blok(cfg, WZOR).replace(b'BUILDING %d "Ar. bunker"' % WZOR, b'BUILDING %d "Ar. remote turret"' % NR, 1).split(nl):
        s = l.split()
        if s[:1] == [b'PHASE']: faza = int(s[1])
        if s[:1] == [b'DIR']: d = int(s[1])
        if s[:1] == [b'POINT'] and faza in EFEKTY and int(s[4]) >= 0: continue
        if s[:1] == [b'END_POINTS']: w += [b'      POINT '+b' '.join(b'%d' % x for x in q)+b' NO NO' for q in punkty(faza, d)]
        w.append(l)
    nb = nl.join(w); st = blok(cfg, NR); assert b'"Ar. remote turret"' in st; cfg2 = cfg.replace(st, nb); N = dict(D); N[NR] = bin_z_cfg(nb, D[WZOR], NR); b2 = h+b''.join(N[i] for i, _ in r)+k; bincyt(b2)
    print('zmienione rekordy bin:', [i for i in D if D[i] != N[i]], '| rekordow', len(r), '| IDENT', m.group(1), '->', NAZWA); print(nb.decode()[-1500:] if not ZAP else '')
    if ZAP:
        kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S'); os.makedirs(kop)
        for q in (TXT, BIN, CFG): shutil.copy2(q, kop)
        for g in ('Buildings', 'Buildings_small'): shutil.copytree(PAK+'/'+g, M+'/'+g, dirs_exist_ok=True)
        for q, a, n in ((TXT, txt, txt2), (BIN, b, b2), (CFG, cfg, cfg2)): assert open(q, 'rb').read() == a, 'plik zmienil sie w trakcie'; open(q, 'wb').write(n)
        print('zapisane, kopia w', kop)
