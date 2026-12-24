"""przycisk_elektrowni.py [--zapisz]: przycisk ulepszenia elektrowni syberytowej USA (27) do drugiego poziomu (102). Mozna uruchamiac wielokrotnie.
Zwykly UpgradeBuilding widac tylko przy bezczynnym budynku, a elektrownia pracuje bez przerwy, w dodatku pracujaca nie zaczyna zleconego ulepszenia. Dlatego strona PowerPlantSiberium (24) Amerykanow ma
wlasny przycisk UpgradeSibPower (komenda SAIL 115, Soviet_UpgradeSibPower): ComUpgrade, a potem SetNoActivity, ktore przerywa prace na czas przebudowy. Chowa go commpanel.lua (isSibPowerButtonHidden)."""
import os, re, struct, sys, time, shutil
T = os.path.dirname(os.path.abspath(__file__)); M = T+'/../../../../'; ST = {}; N = {}; NAZWA = b'UpgradeSibPower'; TEKST = 25023; SAIL = b'115'
def rd(p): ST[p] = open(M+p, 'rb').read(); return ST[p]
p = 'Interface/CommButtons.dat'; d = bytearray(rd(p)); s, b = struct.unpack_from('<2I', d); bo = 8+199*s
naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]])
nr = next((i for i in range(b) if naz(i) == NAZWA), b)
if nr == b:
    e = bo+117*b; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*b
    r = bytes([len(NAZWA)])+NAZWA.ljust(50, b'\0')+struct.pack('<4HBH', 19, 0, 0, 0, 0, 248)+bytes([len(SAIL)])+SAIL.ljust(50, b'\0')+struct.pack('<2H', TEKST, 0); assert len(r) == 117
    d[e:e] = r; d += struct.pack('<H', 0); struct.pack_into('<I', d, 4, b+1)
i, = [i for i in range(s) if struct.unpack_from('<H', d, 8+199*i)[0] == 24]; o = 8+199*i+55+2*(18+2); assert struct.unpack_from('<H', d, o)[0] in (0, 42, nr+1); struct.pack_into('<H', d, o, nr+1); N[p] = bytes(d); print('numer przycisku', nr)
def kod(p, enc, *zm):
    x = rd(p).decode(enc); nl = '\r\n' if '\r\n' in x else '\n'
    for a, z in zm:
        a, z = a.replace('\n', nl), z.replace('\n', nl)
        if z in x: continue
        assert x.count(a) == 1, (p, a, x.count(a)); x = x.replace(a, z)
    N[p] = x.encode(enc)
kod('lua/CommPanel/commpanel.lua', 'utf-8', ('-- Nowe moduly laboratorium: hangarowe 49', '''-- Ulepszenie elektrowni syberytowej USA (rodzaj 28) do drugiego poziomu: przycisk UpgradeSibPower (SAIL 115). Zwykly UpgradeBuilding
-- gra pokazuje tylko przy bezczynnym budynku, a elektrownia pracuje bez przerwy.
BUTTON_UPGRADE_SIBPOWER = %d;
BUILDING_SIBPOWER_LEVEL2 = 102; -- numer budynku drugiego poziomu (buildings.txt)

function isSibPowerButtonHidden(STATE)
    local U = STATE.CURUNIT;
    return isNewContentHidden() or (U == nil) or (U.NATION ~= nation_am) or (U.BUILDINGID == BUILDING_SIBPOWER_LEVEL2)
        or not isInArray(U.ACTIVITY, {act_none, act_make_power, act_suspend, act_stand_by});
end;

-- Nowe moduly laboratorium: hangarowe 49''' % nr),
    ('elseif isNewLabButton(STATE, BUT.ID) or', 'elseif ((BUT.ID == BUTTON_UPGRADE_SIBPOWER) and isSibPowerButtonHidden(STATE)) or isNewLabButton(STATE, BUT.ID) or'))
kod('Libraries/Soviet_WeaponsLogic.src', 'cp1250', ('(przycisk LabHangar)\n', '(przycisk LabHangar)\n// 115  = CommPanelCommand p1: drugi poziom elektrowni syberytowej, USA (przycisk UpgradeSibPower)\n'),
    ('Export Function Soviet_CommPanelCommand(units,', '''// Przycisk UpgradeSibPower: ulepsza amerykanska elektrownie syberytowa do drugiego poziomu. Pracujaca elektrownia
// nie zaczyna zleconego ulepszenia, wiec po ComUpgrade trzeba przerwac jej prace (SetNoActivity). Potem pracuje dalej sama.
Export Function Soviet_UpgradeSibPower(units);
var i;
begin
if GetTech(900, 0) = state_researched then // wylaczone w misjach kampanii (Soviet_HideNewContent)
   exit;

for i in units do
    if GetType(i) = unit_building then
       if GetBType(i) = b_siberite_power and GetNation(i) = nation_american and BuildingStatus(i) <> bs_build then
          begin
          ComUpgrade(i);
          SetNoActivity(i);
          end;
End;

Export Function Soviet_CommPanelCommand(units,'''),
    ('   Soviet_UpgradeLabCustom(units, b_LabHangar, [nation_american]);\n', '   Soviet_UpgradeLabCustom(units, b_LabHangar, [nation_american]);\n\nif p1 = 115 then\n   Soviet_UpgradeSibPower(units);\n'))
for l, x in (('POL', 'Rozbuduj elektrownię do poziomu Mk. 2. Daje 20 energii więcej.~Koszt: 15 skrzyń i 10 syberytu.'), ('Eng', 'Upgrade the power plant to Mk. 2. It gives 20 more energy.~Cost: 15 crates and 10 siberite.')):
    p = 'Texts/Lang%s.wri' % l; q = rd(p); assert q[:2] == b'\xff\xfe'; q = re.sub(r'(?m)^%d=[^\n]*\n' % TEKST, '', q[2:].decode('utf-16-le')); m = re.search(r'(?m)^%d=[^\n]*\n' % (TEKST-1), q); N[p] = b'\xff\xfe'+(q[:m.end()]+'%d=%s\r\n' % (TEKST, x)+q[m.end():]).encode('utf-16-le')
for p in N: print(p, 'zmiana' if N[p] != ST[p] else 'bez zmian')
if '--zapisz' in sys.argv:
    k = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_przycisk_elektrowni'; os.makedirs(k); [shutil.copy2(M+p, k) for p in N]
    for p in N: assert open(M+p, 'rb').read() == ST[p], p
    for p in N: open(M+p, 'wb').write(N[p])
    print('zapisane, kopia w', k)
