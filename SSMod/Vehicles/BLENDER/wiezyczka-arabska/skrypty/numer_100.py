"""Zdalna wiezyczka -> budynek 100, rosyjska kopalnia alaskitu 100 -> 101. Czyta aktualne pliki z dysku, robi kopie i zmienia tylko te rekordy. Uruchomic raz."""
import os, re, struct, shutil
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T)))); G = M+'/Data/GameInit/'; KOP = T+'/kopie'
TXT, BIN, CFG = G+'buildings.txt', G+'buildings_anim.bin', M+'/Data/buildings_anim_cfg.txt'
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
txt, b, cfg = (open(q, 'rb').read() for q in (TXT, BIN, CFG))
# buildings.txt
w1, w2 = b'BUILDING  99 \r\n      NAME "E(Ar. remote turret)', b'BUILDING  100 \r\n      NAME "E(Ru. Alaskite Mining Facility)'
assert txt.count(w1) == 1 == txt.count(w2) and not re.search(rb'BUILDING +101\b', txt)
txt2 = txt.replace(w2, w2.replace(b'100', b'101')).replace(w1, w1.replace(b' 99 ', b' 100 '))
# bin
h, r, k = bincyt(b); assert h+b''.join(x for _, x in r)+k == b; D = dict(r); assert len(D) == len(r); num = lambda x, i: struct.pack('<H', i)+x[2:]
assert D[101][4:6] == b'\xff\xff'; N = dict(D); N[100] = num(D[62], 100); N[101] = num(D[100], 101); b2 = h+b''.join(N[i] for i, _ in r)+k; bincyt(b2)
# cfg
blok = lambda i: re.search(rb'^  BUILDING %d ".*?^  END_BUILDING\r?\n' % i, cfg, re.S | re.M).group()
b62, b100, b101 = blok(62), blok(100), blok(101); assert b100+b101 in cfg and len(b101) < 60
cfg2 = cfg.replace(b100+b101, b62.replace(b'BUILDING 62 "Ar. bunker"', b'BUILDING 100 "Ar. remote turret"', 1)+b100.replace(b'BUILDING 100 ', b'BUILDING 101 ', 1))
os.makedirs(KOP)
for q in (TXT, BIN, CFG): shutil.copy2(q, KOP)
for q, a, n in ((TXT, txt, txt2), (BIN, b, b2), (CFG, cfg, cfg2)):
    assert open(q, 'rb').read() == a, 'plik zmienil sie w trakcie'; open(q, 'wb').write(n)
ro = [i for i in D if D[i] != N[i]]; print('rekordow', len(r), 'zmienione w bin', ro, 'Tesla 123 bez zmian', N[123] == D[123], 'fazy 100/101', [struct.unpack_from('<H', N[i], 4)[0]+1 for i in (100, 101)])
