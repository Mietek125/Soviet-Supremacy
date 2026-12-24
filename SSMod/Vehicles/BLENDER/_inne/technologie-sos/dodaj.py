"""dodaj.py [--zapisz]: technologie z SoS 1.6.32 w SSMod. 160 Automatyka (USA), 161 Wzmocniona konstrukcja nosna, 162 Dziala dlugolufowe (Arabowie).
Ikony 230-232 = ikony 179, 180, 182 z arkuszy SoS. Do tego wymagania stawiacza min (bron 81: rozbudowa pojemnikow 23 + radiowa 22).
162 (decyzja Mietka) maja USA i Rosjanie: zastepuje technologie Artylerii (80) i Dewastatora (106), ktore sa wylaczone (NATIONS 0 0 0), i daje bronie 100 i 95. Arabskie ciezkie dzialo (85) jest po Dziale (39).
Ikony zapisuje tylko z --ikony.
Zmienia pliki punktowo, mozna powtarzac. Kopie: kopie/<czas>. Uruchamiac Pythonem z Blendera (numpy)."""
import os, re, struct, sys, time
sys.dont_write_bytecode = True
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))+'/'; S = os.path.dirname(os.path.dirname(M))+'/SoS/'
sys.path.insert(0, M+'Vehicles/BLENDER/tesla/skrypty'); from ow_sprites import read_png, write_png
ST = {}; NOWE = {}; GI = 'Data/GameInit/'
def czyt(p):
    if p not in ST: ST[p] = open(M+p, 'rb').read()
    return NOWE.get(p, ST[p])
def raz(p, jest, na, enc='latin1', znak=None):      # zamiana dokladnie jednego miejsca; znak = tekst, po ktorym widac, ze juz zrobione
    x = czyt(p); jest, na = (q.replace('\n', '\r\n').encode(enc) for q in (jest, na))
    if (znak.encode(enc) if znak else na) in x: return
    assert x.count(jest) == 1, (p, jest, x.count(jest)); NOWE[p] = x.replace(jest, na)
# technologie
tech = ''.join('      TECHNOLOGY  %d \n      NAME "%s"\n      NATIONS %s\n      REQUIRES 1 %d\n      LAB  %d \n      TIME %d\n      HINT %d\n\n' % w for w in (
    (160, 'Automation', '1 0 0', 27, 12, 250, 6958), (161, 'Reinforced support structure', '0 1 0', 87, 10, 150, 6959), (162, 'Long-barreled cannons', '1 0 1', 34, 10, 200, 6960)))
raz(GI+'technologies.txt', '  END_OF_TECHNOLOGIES', tech+'  END_OF_TECHNOLOGIES', znak='TECHNOLOGY  160 ')
raz(GI+'techgroups.txt', '\tTECH 98\n\tGROUP 5', '\tTECH 98\n\tTECH 162\n\tGROUP 5')
TECHY = GI+'technologies.txt'
def blok(p, slowo, nr, f):
    x = czyt(p); m = re.search((r'^[ \t]*%s +%d *\r?\n(?:(?![ \t]*(?:%s +\d|END_OF_(?:CHASSIS|WEAPONS|BUILDINGS))).*\n)*' % (slowo, nr, slowo)).encode(), x, re.M); assert m, nr
    b = f(m.group()); NOWE[p] = x[:m.start()]+b+x[m.end():]
def jeden(b, w, na, jest): r, n = re.subn(w, na, b); assert n == 1 or jest in b, (w, n); return r
blok(GI+'vehicles.txt', 'CHASSIS_TYPE', 32, lambda b: jeden(b, rb'(?m)^([ \t]*TECHNOLOGY +)87\b', rb'\g<1>161', b'TECHNOLOGY 161'))
blok(GI+'vehicles.txt', 'WEAPON_TYPE', 81, lambda b: b if b'PRODUCED_IN_EX' in b else jeden(b, rb'(?m)^([ \t]*)PRODUCED_IN 23([ \t]*\r?\n)', rb'\1PRODUCED_IN 23\2\1PRODUCED_IN_EX 22\2', b'\0'))
blok(GI+'buildings.txt', 'BUILDING', 97, lambda b: b if b'TECHNOLOGY' in b else jeden(b, rb'(?m)^([ \t]*)IDENT u-solarext[ \t]*\r?\n', rb'\1IDENT u-solarext\r\n\1TECHNOLOGY 160\r\n', b'\0'))
blok(GI+'vehicles.txt', 'WEAPON_TYPE', 85, lambda b: b if b'TECHNOLOGY' in b else jeden(b, rb'(?m)^([ \t]*)BASE_WEAPON 6[ \t]*\r?\n', rb'\1BASE_WEAPON 6\r\n\1PRODUCED_IN 17\r\n\1TECHNOLOGY 39\r\n', b'\0'))
for q, stara, nowa in ((85, 162, 39), (95, 106, 162), (100, 80, 162)): blok(GI+'vehicles.txt', 'WEAPON_TYPE', q, lambda b: jeden(b, rb'(?m)^([ \t]*TECHNOLOGY +)%d\b' % stara, rb'\g<1>%d' % nowa, b'TECHNOLOGY %d' % nowa))
def tb(nr, w, na, jest):
    x = czyt(TECHY); m = re.search(rb'(?m)^[ \t]*TECHNOLOGY +%d *\r?\n(?:(?![ \t]*(?:TECHNOLOGY +\d|END_OF_)).*\n)*' % nr, x); assert m, nr; NOWE[TECHY] = x[:m.start()]+jeden(m.group(), w, na, jest)+x[m.end():]
tb(162, rb'NATIONS 1 1 1', b'NATIONS 1 0 1', b'NATIONS 1 0 1'); tb(162, rb'REQUIRES 1 39\b', b'REQUIRES 1 34', b'REQUIRES 1 34')
for q, nac in ((80, b'1 0 0'), (106, b'0 0 1')): tb(q, rb'NATIONS '+nac, b'NATIONS 0 0 0', b'NATIONS 0 0 0'); tb(q, rb'REQUIRES 2 34 162', b'REQUIRES 1 34', b'REQUIRES 1 34')
# nazwy i teksty (UTF-16)
def wri(p, f): x = czyt(p); assert x[:2] == b'\xff\xfe'; NOWE[p] = b'\xff\xfe'+f(x[2:].decode('utf-16-le')).encode('utf-16-le')
def nazwy(s, l):
    for i, q in enumerate(l):
        if not re.search(r'(?m)^%d "' % (160+i), s): s = s.rstrip('\r\n')+'\r\n%d "%s"' % (160+i, q)
    return s
wri(GI+'TechNames.wri', lambda s: nazwy(s, ['Automation', 'Reinforced support structure', 'Long-barreled cannons']))
wri(GI+'#POL/TechNames.wri', lambda s: nazwy(s, ['Automatyka', 'Wzmocniona konstrukcja nośna', 'Działa długolufowe']))
def teksty(s, nowe, dop):
    for i, q in enumerate(nowe):
        if '\n%d=' % (6955+i) not in s: x = re.search(r'\n%d=[^\n]*\n' % (6954+i), s); assert x; s = s[:x.end()]+'%d=%s\r\n' % (6955+i, q)+s[x.end():]
    for nr, jest, na in dop:
        x = re.findall(r'(?m)^%d=[^\r\n]*' % nr, s); assert len(x) == 1, nr
        if jest is None: s = s.replace(x[0], '%d=%s' % (nr, na)); continue
        if na in x[0] and (not jest or jest in na or jest not in x[0]): continue
        assert not jest or jest in x[0], (nr, x); s = s.replace(x[0], x[0].replace(jest, na) if jest else x[0].rstrip()+na)
    return s
PL = 'Umożliwia budowę artylerii (USA) lub działa "Dewastator" (Rosjanie). Produkcja wymaga rozbudowy dział i zaawansowanych technologii.'
EN = 'Allows to build artillery (USA) or the "Devastator" gun (Russians). Production requires the gun and advanced technology extensions.'
wri('Texts/LangPOL.wri', lambda s: teksty(s, ['Zbadaj Automatykę.~Umożliwia rozbudowę fabryki dla zaawansowanych technologii.', 'Zbadaj Wzmocnioną konstrukcję nośną.~Umożliwia budowę ciężkiego poduszkowca. Produkcja wymaga rozbudowy gąsienicowej, pojemników i dla poduszkowców oraz silnika syberytowego.', 'Zbadaj Działa długolufowe.~'+PL, 'Wymaga znajomości Automatyki.', 'Wymaga znajomości Wzmocnionej konstrukcji nośnej.', 'Wymaga znajomości Dział długolufowych.'],
    [(6914, ', a ciężkiego poduszkowca dodatkowo rozbudowy dla poduszkowców i silnika syberytowego.', '.'), (6945, '', ' Produkcja wymaga rozbudowy pojemników i radiowej.'), (6957, None, 'Zbadaj Działa długolufowe.~'+PL), (6903, None, 'Wymaga znajomości Zaawansowanej metalurgii'), (6948, None, 'Wymaga znajomości Zaawansowanej metalurgii.')]))
wri('Texts/LangEng.wri', lambda s: teksty(s, ['Research Automation.~Allows to build the advanced technology factory extension.', 'Research Reinforced support structure.~Allows to build heavy hovercraft. Production requires the track, stitching and hovercraft extensions and a siberite engine.', 'Research Long-barreled cannons.~'+EN, 'Requires Automation.', 'Requires Reinforced support structure.', 'Requires Long-barreled cannons.'],
    [(6914, ', the heavy hovercraft also requires the hovercraft extension and a siberite engine.', '.'), (6945, '', ' Production requires the stitching and radio extensions.'), (6957, None, 'Research Long-barreled cannons.~'+EN), (6903, None, 'Requires Advanced metallurgy.'), (6948, None, 'Requires Advanced metalurgy.')]))
# przyciski
p = 'Interface/CommButtons.dat'; d = bytearray(czyt(p)); s, n = struct.unpack_from('<2I', d); bo = 8+199*s
naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]])
def przycisk(nazwa, ik, wym, tech, lang, langw):
    global n
    i = next((i for i in range(n) if naz(i) == nazwa), n)
    if i == n:
        e = bo+117*n; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*n; a = b'%d' % tech
        d[e:e] = bytes([len(nazwa)])+nazwa.ljust(50, b'\0')+struct.pack('<4HBH', ik, wym, tech, 0, 0, 242)+bytes([len(a)])+a.ljust(50, b'\0')+struct.pack('<2H', lang, langw); d.extend(b'\0\0'); n += 1; struct.pack_into('<I', d, 4, n)
    return i
def wpisz(rid, nacja, pole, nr, stare=()):     # nr -1 = puste pole
    i, = [i for i in range(s) if struct.unpack_from('<H', d, 8+199*i)[0] == rid]; o = 8+199*i+55+2*(18*nacja+pole); w = struct.unpack_from('<H', d, o)[0]; assert w in (0, nr+1, *(q+1 for q in stare)), (rid, pole, w); struct.pack_into('<H', d, o, nr+1)
wpisz(61, 1, 6, przycisk(b'LR_Automation', 230, 27, 160, 6955, 140)); wpisz(59, 2, 8, przycisk(b'LR_RSS', 231, 87, 161, 6956, 6915)); lb = przycisk(b'LR_LongBarrelGun', 232, 34, 162, 6957, 6903); o = bo+117*lb; struct.pack_into('<H', d, o+53, 34); struct.pack_into('<2H', d, o+113, 6957, 6903)
art, dew = (next(i for i in range(n) if naz(i) == q) for q in (b'LR_Artillery', b'LR_Devastator'))
wpisz(148, 0, 4, lb, [dew]); wpisz(148, 0, 12, -1, [art]); wpisz(148, 1, 6, lb, [art]); wpisz(148, 1, 8, -1, [lb]); wpisz(148, 2, 4, -1, [lb]); wpisz(148, 3, 4, lb, [dew]); wpisz(148, 3, 6, -1, [lb])
for i in range(s): assert not {art+1, dew+1} & set(struct.unpack_from('<72H', d, 8+199*i+55)), ('stary przycisk zostal', i)
i, = [i for i in range(n) if naz(i) == b'FE_Advanced']; o = bo+117*i; assert struct.unpack_from('<H', d, o+53)[0] in (36, 160); struct.pack_into('<H', d, o+53, 160); struct.pack_into('<2H', d, o+113, 6890, 6958)
NOWE[p] = bytes(d)
# Lua i SAIL
L = 'lua/soviet_tech.lua'
raz(L, 'IT_LR_TeslaEng = 108;\n', 'IT_LR_TeslaEng = 108;\nIT_LR_Automation = 160;\nIT_LR_RSS = 161;\nIT_LR_LongGun = 162;\n')
raz(L, '        TECH = IT_LR_TeslaEng,\n        BUTTON = 214\n    }', '        TECH = IT_LR_TeslaEng,\n        BUTTON = 214\n    },'+','.join('\n    {\n        TECH = %s,\n        BUTTON = %d\n    }' % q for q in (('IT_LR_Automation', 230), ('IT_LR_RSS', 231), ('IT_LR_LongGun', 232))), znak='TECH = IT_LR_LongGun')
x = czyt('lua/CommPanel/commpanel.lua'); x, ile = re.subn(rb'(?m)^    \[271\] = .*?-- LabGunTech', b'    [271] = { [1] = {34,39,98,162},         [2] = {34,39,41,88},           [3] = {34,39,162} },              -- LabGunTech', x); assert ile == 1; NOWE['lua/CommPanel/commpanel.lua'] = x
G = 'Libraries/Soviet_GlobalVars.src'
raz(G, 'tech_TeslaPower, tech_TeslaEngine;', 'tech_TeslaPower, tech_TeslaEngine,\ntech_Automation, tech_ReinforcedStructure, tech_LongBarreledGuns;', znak='tech_LongBarreledGuns;')
raz(G, 'tech_Miner                    := 102;\n', 'tech_Miner                    := 102;\ntech_ReinforcedStructure      := 161;\ntech_LongBarreledGuns         := 162;\n')
raz(G, 'tech_PowerOptimizer           := 103;\n', 'tech_PowerOptimizer           := 103;\ntech_Automation               := 160;\n')
F = 'Libraries/Soviet_Functions.src'
raz(F, '    for i := 107 to 154 do\n        SetTech(i, side, state_disabled);\n', '    for i := 107 to 154 do\n        SetTech(i, side, state_disabled);\n\n    for i := 160 to 162 do\n        SetTech(i, side, state_disabled);\n')
raz(F, '154 drugi poziom dobudowki rakietowej.\n', '154 drugi poziom dobudowki rakietowej,\n// 160 automatyka, 161 wzmocniona konstrukcja nosna, 162 dziala dlugolufowe.\n')
# ikony
IK = {}
for nac in ('Amer', 'Arab', 'Rus') if '--ikony' in sys.argv else ():
    a, b = (read_png(q+'Interface/SGUI/%s/buttons.png' % nac).copy() for q in (S, M)); c, e = read_png(S+'Interface/SGUI/%s/Buttons Small.png' % nac), read_png(M+'Interface/SGUI/%s/Buttons_Small.png' % nac).copy()
    pole = lambda i: (slice(i % 85*41, i % 85*41+41), slice(i//85*205, i//85*205+205))
    for z, na in ((179, 230), (180, 231), (182, 232)):
        assert b[pole(na)][..., 3].max() == 0 or (b[pole(na)] == a[pole(z)]).all(), ('pole zajete', nac, na)
        assert e[na*28:na*28+28, :, 3].max() == 0 or (e[na*28:na*28+28] == c[z*28:z*28+28]).all(), ('male pole zajete', nac, na)
        b[pole(na)] = a[pole(z)]; e[na*28:na*28+28] = c[z*28:z*28+28]
    for q, o in (('buttons.png', b), ('Buttons_Small.png', e)): r = 'Interface/SGUI/%s/%s' % (nac, q); ST[r] = open(M+r, 'rb').read(); IK[r] = o
zm = [q for q in NOWE if NOWE[q] != ST[q]]; print('zmiany:', *zm, sep='\n  ')
IK = {q: o for q, o in IK.items() if not (read_png(M+q) == o).all()}
if '--zapisz' in sys.argv:
    k = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'/'
    for q in ST: assert open(M+q, 'rb').read() == ST[q], ('plik zmienil sie w trakcie', q)
    for q in [*zm, *IK]: os.makedirs(os.path.dirname(k+q), exist_ok=True); open(k+q, 'wb').write(ST[q])
    for q in zm: open(M+q, 'wb').write(NOWE[q])
    for q, o in IK.items(): write_png(M+q, o); assert (read_png(M+q) == o).all()
    print('zapisane, kopie:', k)
