"""rozbudowa_ru.py <katalog renderow> <katalog z spakuj.py> [--zapisz]: rosyjska rozbudowa zaawansowana, budynek 109, KIND 44 (ten sam rodzaj co amerykanska 97, wiec PRODUCED_IN / PRODUCED_IN_EX 44 dziala dla obu nacji).
Zmienia tylko wlasne wpisy: buildings.txt i buildings_anim (109), przycisk FE_AdvancedRu na stronie rozbudow rosyjskiej fabryki (CommButtons.dat), chowanie go w misjach kampanii (commpanel.lua). Mozna powtarzac.
Koszty jak w 97. Przycisk wymaga technologii 34 (Zaawansowana metalurgia), tak jak badanie Dewastatora. Po nim uruchom obrazki_budynkow.py (obrazek 3FE_Advanced)."""
import sys, dodaj_do_gry as D_; from dodaj_do_gry import *; D_.B = B_; N_ = 'zaaw_ru'; q = B_[N_]; NR = q['nr']
R, PAK = sys.argv[1:3]; st = {p: open(p, 'rb').read() for p in (TXT, BIN, CFG)}; txt, b, cfg = st.values(); nowe = {}
# buildings.txt: kopia wpisu 97
bl = lambda nr: re.search(rb'(?m)^[ \t]*BUILDING +%d[ \t]*\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % nr, txt); s = bl(97).group()
for k, v in (('BUILDING', '%d ' % NR), ('NAME', '"E(%s)C(%s)"' % (q['en'], q['en'])), ('NATION', '3'), ('ICON', '3FE_Advanced'), ('IDENT', q['ident'])):
    s, i = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), s); assert i == 1, k
assert s.count(b'KIND 44') == 2 and b'ISEXTENSION' in s; s = s.rstrip()+b'\r\n'; m = bl(NR); assert not m or q['ident'].encode() in m.group(), 'numer zajety'
kon = re.search(rb'(?m)^[ \t]*END_OF_BUILDINGS', txt).start(); nowe[TXT] = txt.replace(m.group(), s) if m else txt[:kon]+s+txt[kon:]
# animacje: fazy jak w rozbudowie komputerowej (76), dym i ogien uszkodzen, w czasie pracy migaja swiatelka na obreczy, cewkach i glowicy
SW = [(16*math.cos(w), 16*math.sin(w), 41, i*4) for i, w in enumerate(math.radians(x) for x in (0, 90, 180, 270))]+[(0, s_*40, 38, 6+s_*3) for s_ in (-1, 1)]+[(-55, 0, 22, 12)]
pkt = D_.punkty
def punkty2(R, n, faza, d):
    o = pkt(R, n, faza, d); e = q['et'][faza] if 0 <= faza < len(q['et']) else ''
    if e in ('M1', 'M2'):
        for x, y, h, op in SW: a = math.radians(q['ob']-60*d); X, Y = x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a); o.append((round(X), round(-(Y*KY+h*KZ)), round(h*GLEB)+3, 16, 1, 0, 0, 100, 60, op, 10, 0, 0, 0, 'NO IFW'))
    return o
D_.punkty = punkty2; h, r, k = W.bincyt(b); D = dict(r); assert W.bin_z_cfg(W.blok(cfg, 76), D[76], 76) == D[76], 'cfg i bin 76 sie roznia'
stary = W.blok(cfg, NR); assert b'""' in stary.split(b'\n')[0] or q['en'].encode() in stary.split(b'\n')[0]; assert cfg.count(stary) == 1; nb = blok_cfg(R, N_, cfg); nowe[CFG] = cfg.replace(stary, nb); rek = W.bin_z_cfg(nb, D[76], NR)
nowe[BIN] = h+b''.join(rek if i == NR else x for i, x in r)+k; assert [i for i, x in W.bincyt(nowe[BIN])[1] if x != D[i]] in ([NR], [])
# przycisk: ikona i opis jak FE_Advanced (278), wymagana technologia 34 (tekst 232)
CB = W.M+'/Interface/CommButtons.dat'; st[CB] = open(CB, 'rb').read(); d = bytearray(st[CB]); s_, n = struct.unpack_from('<2I', d); bo = 8+199*s_; naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]]); NAZ = b'FE_AdvancedRu'; i = next((i for i in range(n) if naz(i) == NAZ), n)
if i == n:
    e = bo+117*n; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*n; d[e:e] = bytes([len(NAZ)])+NAZ.ljust(50, b'\0')+struct.pack('<4HBH', 126, 34, 0, 0, 0, 239)+b'\x03'+(b'%d' % NR).ljust(50, b'\0')+struct.pack('<2H', 6890, 232); d.extend(b'\0\0'); n += 1; struct.pack_into('<I', d, 4, n)
o, = [8+199*j+55+2*(18*3+14) for j in range(s_) if struct.unpack_from('<H', d, 8+199*j)[0] == 65]; w = struct.unpack_from('<H', d, o)[0]; assert w in (0, i+1), w; struct.pack_into('<H', d, o, i+1); nowe[CB] = bytes(d); print('przycisk nr', i)
# panel: w misjach kampanii (Soviet_HideNewContent) przycisku nie ma
LU = W.M+'/lua/CommPanel/commpanel.lua'; st[LU] = open(LU, 'rb').read(); x = st[LU].decode('utf-8'); nl = '\r\n' if '\r\n' in x else '\n'
if 'BUTTON_FE_ADVANCEDRU' not in x:
    for a, z in (('BUTTON_LABCHEMICAL = 323;\n', 'BUTTON_LABCHEMICAL = 323;\nBUTTON_FE_ADVANCEDRU = %d; -- rosyjska rozbudowa zaawansowana (budynek %d), w kampanii schowana\n' % (i, NR)), ('                    elseif isChemicalLabButton(STATE, BUT.ID) then\n', '                    elseif isChemicalLabButton(STATE, BUT.ID) or ((BUT.ID == BUTTON_FE_ADVANCEDRU) and isNewContentHidden()) then\n')):
        a, z = a.replace('\n', nl), z.replace('\n', nl); assert x.count(a) == 1, a; x = x.replace(a, z)
nowe[LU] = x.encode('utf-8')
for p in nowe: print(os.path.basename(p), 'zmiana' if nowe[p] != st[p] else 'bez zmian')
print(s.decode()); print([[len(punkty2(R, N_, f, d)) for d in range(6)] for f in range(5)])
if '--zapisz' in sys.argv:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_rozbudowa_ru'; os.makedirs(kop); [shutil.copy2(p, kop) for p in st]
    for g in ('Buildings', 'Buildings_small'): shutil.copytree(PAK+'/'+g, W.M+'/'+g, dirs_exist_ok=True)
    for p in nowe: assert open(p, 'rb').read() == st[p], 'plik zmienil sie w trakcie'; open(p, 'wb').write(nowe[p])
    print('zapisane, kopia w', kop)
