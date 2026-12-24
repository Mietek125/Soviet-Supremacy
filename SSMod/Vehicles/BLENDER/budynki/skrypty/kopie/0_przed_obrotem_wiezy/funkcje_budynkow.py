"""funkcje_budynkow.py [--zapisz]: nadaje funkcje budynkom 102-108. Uruchamiac PO dodaj_do_gry.py (tamten skrypt cofa dane 102 i 104 do wersji bez funkcji). Mozna powtarzac.
102 = drugi poziom elektrowni syberytowej USA (27): KIND 28, koszt 15/0/10, moc zawsze o 20 wieksza (ulepszenie 118: procenty tak dobrane, ze 35/45/60/90 daje 55/65/80/110;
      po zmianie UPGRADE 23 trzeba przeliczyc UPGRADE 118).
104 = rozbudowa kriogeniczna fabryki USA (KIND 50, ISEXTENSION, obrys dobudowki 9). Powtorzone KIND zaraz po ISEXTENSION jest celowe: gra liczy oznaczenie dobudowki przy linii KIND.   103, 106 = zwykle budynki z przyciskiem budowy.
107, 108 = laboratorium chemiczne: przycisk LabChemical wysyla komende SAIL 112 (Soviet_UpgradeLabChemical)."""
import os, re, struct, sys
M = os.path.dirname(os.path.abspath(__file__))+'/../../'; ST = {}; NOWE = {}
def czyt(p): ST[p] = open(M+p, 'rb').read(); return ST[p]
GI = 'Data/GameInit/'
def blok(t, nr): m = re.search(rb'^[ \t]*BUILDING +%d *\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % nr, t, re.M); assert m, nr; return m.group()
def ust(b, k, v, za=None):
    n, i = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), b)
    if i == 0: n, i = re.subn(rb'(?m)^(?=[ \t]*%s )' % za.encode(), b'      %s %s\r\n' % (k.encode(), v.encode()), b, count=1)
    assert i == 1, k; return n
t = czyt(GI+'buildings.txt'); a = blok(t, 27); t = t.replace(a, ust(a, 'UPGRADED_TO', '-102', 'IDENT')); a = blok(t, 102); b = a; wz = blok(t, 27)
for k, v in (('KIND', '28'), ('NAME', '"E(Am. siberium power level 2)C(Am. siberium power level 2)"'), ('CANS', '15'), ('OIL', '0'), ('SIBERIUM', '10'), ('TIME', '120'), ('POWER', '-55'), ('OBSTACLE', '0'), ('SHAPE', re.search(rb'SHAPE +([^\r\n]*)', wz)[1].decode())): b = ust(b, k, v)
t = t.replace(a, ust(b, 'UPGRADED_FROM', '28', 'IDENT')); a = blok(t, 104); b = a; wz = blok(t, 9)
for k, v in (('NAME', '"E(Am. criogenic ext. (water tower))C(Am. criogenic ext. (water tower))"'), ('CANS', '20'), ('TIME', '100'), ('POWER', '10'), ('SHAPE', re.search(rb'SHAPE +([^\r\n]*)', wz)[1].decode())): b = ust(b, k, v)
if b'ISEXTENSION' not in b: b = re.sub(rb'(?m)^(?=[ \t]*IDENT )', b'      ISEXTENSION\r\n      KIND 50\r\n      ICON 2FE_Solar\r\n', b)
NOWE[GI+'buildings.txt'] = t.replace(a, b)
u = czyt(GI+'upgrades.txt'); c = czyt(GI+'custom_upgrades.txt'); p23 = [int(x) for x in re.findall(rb'LEVEL +\d +(\d+)', re.search(rb'UPGRADE 23\r?\n.*?UBP', u, re.S).group())]; assert len(p23) == 4
pr = [next(q for q in range(100, 400) if x*q//100 == x+20) for x in p23]; print('moc elektrowni', p23, 'procenty', pr, 'po rozbudowie', [x*q//100 for x, q in zip(p23, pr)])
if b'UPGRADE 118' not in u: u = u.replace(b'  END_OF_UPGRADES', b'     UPGRADE 118\r\n'+b''.join(b'       LEVEL  %d  %d\r\n' % q for q in enumerate(pr))+b'       TECH 54 55 56\r\n       UBP\r\n  END_OF_UPGRADES')
if b'ID 118' not in c: c = c.replace(b'  END_OF_CUSTOM_UPGRADES', b'      ID 118\r\n       TYP SIBERITE_POWER\r\n       UNIT BUILDING\r\n       WEAPON 102\r\n       VALUE 100\r\n  END_OF_CUSTOM_UPGRADES')
NOWE[GI+'upgrades.txt'], NOWE[GI+'custom_upgrades.txt'] = u, c
def wri(p, f): x = czyt(p); assert x[:2] == b'\xff\xfe'; NOWE[p] = b'\xff\xfe'+f(x[2:].decode('utf-16-le')).encode('utf-16-le')
for p, n in ((GI+'BuildNames.wri', 'criogenic ext.'), (GI+'#POL/BuildNames.wri', 'Rozbud. kriogeniczna')): wri(p, lambda s: re.sub(r'(?m)^48 "[^\r\n]*\r\n', '', re.sub(r'(?m)^50 "[^"]*"', '50 "%s"' % n, s)))
TE = {'Texts/LangEng.wri': ['Extend the factory with a criogenic extension.', 'Build a hangar.', 'Build a building with a glass roof.', 'Upgrade to Chemical lab'], 'Texts/LangPOL.wri': ['Rozbuduj Fabrykę kriogenicznie', 'Zbuduj Hangar', 'Zbuduj Budynek ze szklanym dachem', 'Zamień w Laboratorium chemiczne']}
def teksty(s, l):
    for i, q in enumerate(l):
        if '\n%d=' % (25015+i) not in s: x = re.search(r'\n%d=[^\n]*\n' % (25014+i), s); assert x; s = s[:x.end()]+'%d=%s\r\n' % (25015+i, q)+s[x.end():]
    return s
for p, l in TE.items(): wri(p, lambda s: teksty(s, l))
d = bytearray(czyt('Interface/CommButtons.dat')); s, n = struct.unpack_from('<2I', d); bo = 8+199*s
naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]])
def przycisk(nazwa, ik, kom, arg, lang):
    global n
    i = next((i for i in range(n) if naz(i) == nazwa), n)
    if i == n:
        e = bo+117*n; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*n; d[e:e] = bytes([len(nazwa)])+nazwa.ljust(50, b'\0')+struct.pack('<4HBH', ik, 0, 0, 0, 0, kom)+bytes([len(arg)])+arg.ljust(50, b'\0')+struct.pack('<2H', lang, 0); d.extend(b'\0\0'); n += 1; struct.pack_into('<I', d, 4, n)
    return i
def wpisz(rid, nacja, pole, nr):
    i, = [i for i in range(s) if struct.unpack_from('<H', d, 8+199*i)[0] == rid]; o = 8+199*i+55+2*(18*nacja+pole); w = struct.unpack_from('<H', d, o)[0]; assert w in (0, nr+1), (rid, w); struct.pack_into('<H', d, o, nr+1)
wpisz(24, 1, 2, 41); assert naz(41) == b'UpgradeBuilding'
o = bo+117*310; assert naz(310) == b'FE_Criogenic'; assert bytes(d[o+62:o+65]) in (b'\x0299', b'\x03104'[:3]); d[o+62:o+113] = (b'\x03104').ljust(51, b'\0'); struct.pack_into('<H', d, o+113, 25015); struct.pack_into('<H', d, o+51, 215)
h = przycisk(b'B_Hangar', 216, 239, b'103', 25016); g = przycisk(b'B_GlassBuilding', 217, 239, b'106', 25017); l = przycisk(b'LabChemical', 218, 248, b'112', 25018)
# hangar i szklany dach usuniete z menu budowy na prosbe Mietka (przyciski i budynki zostaja): wpisz(63, 1, 12, h); wpisz(63, 1, 14, g)
for na in (2, 3): wpisz(55, na, 12, l)
NOWE['Interface/CommButtons.dat'] = bytes(d); print('przyciski', h, g, l)
def kod(p, enc, *pary):
    x = czyt(p).decode(enc); nl = '\r\n' if '\r\n' in x else '\n'
    for gdzie, jest, na in pary:
        if na.replace('\n', nl) in x: continue
        q = jest.replace('\n', nl); assert x.count(q) == 1, (p, gdzie, x.count(q)); x = x.replace(q, na.replace('\n', nl))
    NOWE[p] = x.encode(enc)
F = 'Export Function Soviet_CommPanelCommand(units, p1, p2, p3, p4, p5);\n'
kod('Libraries/Soviet_WeaponsLogic.src', 'cp1250', ('k', '(przycisk UpgradeRocketExt)\n', '(przycisk UpgradeRocketExt)\n// 112  = CommPanelCommand p1: laboratorium chemiczne (przycisk LabChemical)\n'), ('f', F, '''// Przycisk LabChemical (strona rozbudowy laboratorium, Arabowie i Rosjanie): modul chemiczny (rodzaj 53).
Export Function Soviet_UpgradeLabChemical(units);
var i, lab, list;
begin
list := [];

for i in units do
    begin
    lab := i;

    if GetType(i) = unit_human then
       lab := IsInUnit(i);

    if lab and not SW_IndexOf(list, lab) then
       if GetType(lab) = unit_building then
          list := Join(list, lab);
    end;

for lab in list do
    if GetBType(lab) in [b_lab, b_lab_half] and GetNation(lab) in [nation_arabian, nation_russian] then
       if GetLabKind(lab, 1) <> 53 and BuildingStatus(lab) <> bs_build then
          ComUpgradeLab(lab, 53);
End;

'''+F), ('w', 'if p1 in [106, 107, 108] then\n   Soviet_BazookaType', 'if p1 = 112 then\n   Soviet_UpgradeLabChemical(units);\n\nif p1 in [106, 107, 108] then\n   Soviet_BazookaType'))
kod('Libraries/Soviet_GlobalVars.src', 'cp1250', ('e', 'b_LatticeTower, b_Hangar, b_WaterTower, b_GlassBuilding;', 'b_SiberiumPower_2, b_Hangar, b_Criogenic_Ext, b_GlassBuilding;'), ('l', 'b_LatticeTower                := 48;', 'b_SiberiumPower_2             := -102; // building number, only for bc_type; GetBType returns b_siberium_power (28) for both levels'), ('k', 'b_WaterTower                  := 50;', 'b_Criogenic_Ext               := 50; // factory extension, building 104 (water tower)'))
# commpanel.lua poprawiany pozniej recznie (blokada kampanii, removeButton), wiec tylko przy braku wpisu
if b'isChemicalLabButton' not in czyt('lua/CommPanel/commpanel.lua'): kod('lua/CommPanel/commpanel.lua', 'utf-8', ('h', 'function hideButton(BUT)\n', '''-- Laboratorium chemiczne (rodzaj 53). Silnik nie zna jego przycisku badan, wiec po rozbudowie
-- polowki zostalby stary przycisk rozbudowy (198, 199). Chowamy go do czasu dodania technologii.
BUTTON_LABCHEMICAL = %d;
bud_lab_chemical   = 53;

function isChemicalLabButton(STATE, BUTTONID)
    local U = STATE.CURUNIT;
    if (U == nil) then
        return false;
    end;
    if (BUTTONID == 198) or (BUTTONID == BUTTON_LABCHEMICAL) then
        return (U.KIND ~= 6) and (U.KIND1 == bud_lab_chemical);
    end;
    return (BUTTONID == 199) and (U.KIND2 == bud_lab_chemical);
end;

function hideButton(BUT)
''' % l), ('u', '                    elseif (BUT.STATE == BUTTONSTATE_NORMAL) and isTechGroupResearched', '                    elseif isChemicalLabButton(STATE, BUT.ID) then\n                        removeButton(BUT);\n                    elseif (BUT.STATE == BUTTONSTATE_NORMAL) and isTechGroupResearched'))
kod('lua/soviet_tech.lua', 'utf-8', ('a', 'bud_ext_criogenic  = 47;\n', 'bud_ext_criogenic  = 47;\nbud_ext_criogenic2 = 50; -- budynek 104 (wieza cisnien)\nbud_lab_chemical   = 53; -- budynki 107 i 108\n'), ('b', '    [502] = 211, -- rozbudowa kriogeniczna (FE_Criogenic)\n', '    [502] = 211, -- rozbudowa kriogeniczna (FE_Criogenic)\n    [503] = 218, -- laboratorium chemiczne (LabChemical)\n    [504] = 215, -- rozbudowa kriogeniczna, budynek 104\n'), ('c', '    [bud_ext_criogenic]  = 502,\n', '    [bud_ext_criogenic]  = 502,\n    [bud_ext_criogenic2] = 504,\n'))
x = NOWE['lua/soviet_tech.lua'].decode('utf-8'); nl = '\r\n' if '\r\n' in x else '\n'
if 'SOVIET_OLD_BudLab2IT' not in x: x = x.rstrip()+'''

-- Ikona laboratorium chemicznego w panelu informacji (oryginalna BudLab2IT zna tylko rodzaje 9-15).
SOVIET_OLD_BudLab2IT = BudLab2IT;

function BudLab2IT(KIND)
    if (KIND == bud_lab_chemical) then
        return 503;
    end;

    return SOVIET_OLD_BudLab2IT(KIND);
end;
'''.replace('\n', nl); NOWE['lua/soviet_tech.lua'] = x.encode('utf-8')
for p in NOWE: print(p, 'zmiana' if NOWE[p] != ST[p] else 'bez zmian')
if '--zapisz' in sys.argv:
    for p in NOWE: assert open(M+p, 'rb').read() == ST[p], ('plik zmienil sie w trakcie', p)
    for p in NOWE:
        if NOWE[p] != ST[p]: open(M+p, 'wb').write(NOWE[p])
    print('zapisane')
