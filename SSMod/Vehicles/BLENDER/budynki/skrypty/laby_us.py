"""laby_us.py [--zapisz]: amerykanskie laboratorium biologiczne (budynek 106, szklany, KIND 13) i chemiczne (budynek 103, hangar, KIND 53). Zmienia tylko wlasne wpisy, mozna powtarzac. Na razie bez badan.
Rodzaje sa te same co u innych nacji, wiec nazwy, ikona biologicznego i lista w edytorze dzialaja same. Przyciskow LabBio exe nie pokazuje Amerykanom, dlatego sa wlasne na stronie 55 (USA):
321 LabChemicalUs (SAIL 114, ikona IK_CHEM) i 322 LabBioUs (SAIL 113, ikona 83 = LabBio). Wczesniejsza wersja (rodzaje 49 i 52): kopie/0_laby_us_hangarowe_i_szklane."""
NIEAKTUALNE = 'Przyciski, badania i ikony sa teraz w chemia.py (24.12.2026); ponowne uruchomienie tego skryptu cofneloby zmiany.'
import sys as _s; _s.exit(NIEAKTUALNE)
import sys; from dodaj_do_gry import *
IK_CHEM = 20      # tymczasowo B_BasicLab; po zatwierdzeniu ikon przez Mietka wpisac numer fiolki
st = {}; nowe = {}; rd = lambda p: st.setdefault(p, open(W.M+'/'+p, 'rb').read())
T1 = 'Data/GameInit/buildings.txt'; t = rd(T1); bl = lambda nr: re.search(rb'(?m)^[ \t]*BUILDING +%d[ \t]*\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % nr, t).group()
for n, ik in (('hangar', '1Hangar'), ('szyby', '1GlassBuilding')):
    q = B[n]; s = bl(q['wzor'])
    for k, v in (('BUILDING', '%d ' % q['nr']), ('NAME', '"E(%s)C(%s)"' % (q['en'], q['en'])), ('KIND', str(q['kind'])), ('ICON', ik), ('IDENT', q['ident'])): s, i = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), s); assert i == 1, k
    a = bl(q['nr']); assert q['ident'].encode() in a; t = t.replace(a, s.rstrip()+b'\r\n')
nowe[T1] = t
def wri(p, *pary):
    x = rd(p).decode('utf-16')
    for w, z in pary: x, i = re.subn(w, z, x); assert i <= 1 and (i or not z), (p, w)
    nowe[p] = b'\xff\xfe'+x.encode('utf-16-le')
for p in ('Data/GameInit/BuildNames.wri', 'Data/GameInit/#POL/BuildNames.wri'): wri(p, (r'(?m)^49 "[^"]*"[^\n]*\n', ''), (r'(?m)^52 "[^"]*"[^\n]*\n', ''))
wri('Texts/LangEng.wri', (r'(?m)^25016=[^\r\n]*', '25016=Upgrade to Chemical lab'), (r'(?m)^25017=[^\r\n]*', '25017=Upgrade to Bio lab')); wri('Texts/LangPOL.wri', (r'(?m)^25016=[^\r\n]*', '25016=Zamień w Laboratorium chemiczne'), (r'(?m)^25017=[^\r\n]*', '25017=Zamień w Laboratorium biologiczne'))
CB = 'Interface/CommButtons.dat'; d = bytearray(rd(CB)); s_, n_ = struct.unpack_from('<2I', d); bo = 8+199*s_
for i, stare, naz, arg, ik in ((321, (b'LabHangar',), b'LabChemicalUs', b'114', IK_CHEM), (322, (b'LabGlass',), b'LabBioUs', b'113', 83)):
    o = bo+117*i; assert bytes(d[o+1:o+1+d[o]]) in stare+(naz,); d[o:o+51] = bytes([len(naz)])+naz.ljust(50, b'\0'); struct.pack_into('<H', d, o+51, ik); struct.pack_into('<H', d, o+60, 248); d[o+62:o+113] = b'\x03'+arg.ljust(50, b'\0')
o, = [8+199*j+55+2*18 for j in range(s_) if struct.unpack_from('<H', d, 8+199*j)[0] == 55]
for pole, i in ((12, 322), (14, 321)): w = struct.unpack_from('<H', d, o+2*pole)[0]; assert w in (0, i+1), w; struct.pack_into('<H', d, o+2*pole, i+1)
nowe[CB] = bytes(d)
def kod(p, enc, *pary):
    x = rd(p).decode(enc); nl = '\r\n' if '\r\n' in x else '\n'
    for a, z, znak in pary:      # znak = tekst, po ktorym widac, ze zmiana juz jest
        a, z, znak = (q.replace('\n', nl) for q in (a, z, znak))
        if znak in x: continue
        assert x.count(a) == 1, (p, a, x.count(a)); x = x.replace(a, z)
    nowe[p] = x.encode(enc)
SR = 'Libraries/Soviet_WeaponsLogic.src'; z1, z2 = '// 113  = CommPanelCommand p1: laboratorium biologiczne, USA (przycisk LabBioUs)', '// 114  = CommPanelCommand p1: laboratorium chemiczne, USA (przycisk LabChemicalUs)'; z3 = 'LabBioUs (USA, rodzaj 13) i LabChemicalUs (USA, rodzaj 53)'
kod(SR, 'cp1250', ('// 113  = CommPanelCommand p1: laboratorium szklane, USA (przycisk LabGlass)', z1, z1), ('// 114  = CommPanelCommand p1: laboratorium hangarowe, USA (przycisk LabHangar)', z2, z2), ('LabGlass (USA, rodzaj 52) i LabHangar (USA, rodzaj 49)', z3, z3),
    ('Soviet_UpgradeLabCustom(units, b_LabGlass, [', 'Soviet_UpgradeLabCustom(units, b_lab_biological, [', 'units, b_lab_biological, ['), ('Soviet_UpgradeLabCustom(units, b_LabHangar, [nation_american])', 'Soviet_UpgradeLabCustom(units, b_LabChemical, [nation_american])', 'units, b_LabChemical, [nation_american]'))
G = 'Libraries/Soviet_GlobalVars.src'; x = rd(G).decode('cp1250'); x = re.sub(r', b_LabHangar\b|, b_LabGlass\b', '', x); x = re.sub(r'(?m)^b_Lab(Hangar|Glass) *:=[^\n]*\n', '', x); x = x.replace('// lab module, buildings 107 (ar) and 108 (ru)', '// lab module, buildings 107 (ar), 108 (ru) and 103 (us)'); nowe[G] = x.encode('cp1250')
F = 'Libraries/Soviet_Functions.src'
kod(F, 'cp1250', ('// Rodzaje: 49 hangar, 50 rozbudowa kriogeniczna, 52 budynek ze szklanym dachem, 53 laboratorium chemiczne.', '// Rodzaje: 50 rozbudowa kriogeniczna, 53 laboratorium chemiczne. Amerykanskie biologiczne (13) blokuje sam znak 900, bo rodzaj 13 maja tez Arabowie.', 'Amerykanskie biologiczne (13)'), ('for i in [49, 50, 52, 53] do', 'for i in [50, 53] do', 'for i in [50, 53] do'))
L = 'lua/CommPanel/commpanel.lua'; x = rd(L).decode('utf-8'); nl = '\r\n' if '\r\n' in x else '\n'
if 'NEW_LAB_BUTTONS' not in x:
    i = x.index('-- Nowe moduly laboratorium: hangarowe 49'); j = x.index('end;'+nl, x.index("return (BUTTONID == 199)", i))+4+len(nl)
    N_ = '''-- Nowe moduly laboratorium: biologiczne USA (rodzaj 13, budynek 106) i chemiczne (rodzaj 53: USA 103, Arabowie 107, Rosjanie 108).
-- Nie maja jeszcze badan, wiec po rozbudowie polowki zostalby stary przycisk rozbudowy (198, 199) albo pusta strona badan
-- biologicznych (188, 189). Chowamy je do czasu dodania technologii.
BUTTON_LABCHEMICALUS = 321;
BUTTON_LABBIOUS      = 322;
BUTTON_LABCHEMICAL   = 323;
BUTTON_FE_ADVANCEDRU = 324; -- rosyjska rozbudowa zaawansowana (budynek 109), w kampanii schowana
BUTTON_BIORESEARCH1  = 188;
BUTTON_BIORESEARCH2  = 189;
NEW_LAB_BUTTONS      = { [BUTTON_LABCHEMICALUS] = 53, [BUTTON_LABBIOUS] = 13, [BUTTON_LABCHEMICAL] = 53 };

-- Czy modul tego rodzaju nie ma jeszcze zadnych badan.
function isLabWithoutTechs(KIND, NATION)
    return (KIND == 53) or ((KIND == 13) and (NATION == nation_am));
end;

-- Czy przycisk ma zniknac: nowe moduly w kampanii, przycisk modulu juz postawionego i przycisk badan modulu bez badan.
function isNewLabButton(STATE, BUTTONID)
    local NEWKIND = NEW_LAB_BUTTONS[BUTTONID];
    if (NEWKIND ~= nil) and isNewContentHidden() then
        return true;
    end;
    local U = STATE.CURUNIT;
    if (U == nil) then
        return false;
    end;
    if (NEWKIND ~= nil) then
        return (U.KIND ~= 6) and (U.KIND1 == NEWKIND);
    end;
    if (BUTTONID == BUTTON_UPGRADELAB1) or (BUTTONID == BUTTON_BIORESEARCH1) then
        return (U.KIND ~= 6) and isLabWithoutTechs(U.KIND1, U.NATION);
    end;
    return ((BUTTONID == BUTTON_UPGRADELAB2) or (BUTTONID == BUTTON_BIORESEARCH2)) and isLabWithoutTechs(U.KIND2, U.NATION);
end;
'''.replace('\n', nl); x = x[:i]+N_+x[j:]
nowe[L] = x.encode('utf-8')
z = '''    [505] = %d, -- laboratorium chemiczne USA (LabChemicalUs)\n''' % IK_CHEM
kod('lua/soviet_tech.lua', 'utf-8', ('bud_lab_chemical   = 53; -- budynki 107 i 108\nbud_lab_hangar     = 49; -- budynek 103\nbud_lab_glass      = 52; -- budynek 106\n', 'bud_lab_chemical   = 53; -- budynki 103 (USA), 107 (Arabowie) i 108 (Rosjanie)\n', 'budynki 103 (USA)'),
    ('    [505] = 20, -- laboratorium hangarowe (LabHangar)\n    [506] = 21, -- laboratorium szklane (LabGlass)\n', z, '(LabChemicalUs)'), ('-- Ikony laboratorium chemicznego, hangarowego i szklanego w panelu', '-- Ikona laboratorium chemicznego w panelu', '-- Ikona laboratorium chemicznego w panelu'),
    ('''    if (KIND == bud_lab_chemical) then
        return 503;
    elseif (KIND == bud_lab_hangar) then
        return 505;
    elseif (KIND == bud_lab_glass) then
        return 506;
    end;
''', '''    if (KIND == bud_lab_chemical) then
        -- arkusz ikon zalezy od interfejsu gracza, a amerykanski ma na razie inne pole
        local SIDE = (interface.current or {}).side;
        if (SIDE == 'Arab') or (SIDE == 'Rus') then
            return 503;
        end;
        return 505;
    end;
''', "(SIDE == 'Arab') or (SIDE == 'Rus')"))
x = nowe['lua/soviet_tech.lua']; nowe['lua/soviet_tech.lua'] = re.sub(rb'(\[505\] = )\d+', rb'\g<1>%d' % IK_CHEM, x)
P = 'lua/InGame/game_info.lua'; x = rd(P).decode('utf-8'); m = re.search(r'\[1\] = \{[^}]*\[15\] = true[^}]*\}', x); assert m; nowe[P] = (x[:m.start()]+re.sub(r'\[49\] = true', '[13] = true', re.sub(r'\[52\] = true', '[53] = true', m[0]))+x[m.end():]).encode('utf-8')
for p in nowe: print(p, 'zmiana' if nowe[p] != st[p] else 'bez zmian')
if '--zapisz' in sys.argv:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_laby_us'; os.makedirs(kop+'/POL'); [shutil.copy2(W.M+'/'+p, kop+('/POL' if '#POL' in p else '')) for p in st]
    for p in nowe: assert open(W.M+'/'+p, 'rb').read() == st[p], ('plik zmienil sie w trakcie', p)
    for p in nowe: open(W.M+'/'+p, 'wb').write(nowe[p])
    print('zapisane, kopia w', kop)
