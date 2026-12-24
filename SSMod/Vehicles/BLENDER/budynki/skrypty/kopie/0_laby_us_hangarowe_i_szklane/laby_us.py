"""laby_us.py [--zapisz]: robi z budynkow 103 (rodzaj 49, 'hangar') i 106 (rodzaj 52, szklany) moduly amerykanskiego laboratorium, na razie bez badan. Zmienia tylko wlasne wpisy, mozna powtarzac.
Wyglad i animacje podmienia osobno podmien_wyglad.py. Przyciski: 321 LabHangar (SAIL 114, ikona IKONY[0]), 322 LabGlass (SAIL 113, ikona IKONY[1]) na stronie zamiany laboratorium (strona 55, USA)."""
import sys; from dodaj_do_gry import *
st = {}; nowe = {}; rd = lambda p: st.setdefault(p, open(W.M+'/'+p, 'rb').read())
T1 = 'Data/GameInit/buildings.txt'; t = rd(T1); bl = lambda nr: re.search(rb'(?m)^[ \t]*BUILDING +%d[ \t]*\r?\n(?:(?![ \t]*BUILDING +\d|[ \t]*END_OF_BUILDINGS).*\n)*' % nr, t).group()
for n, ik in (('hangar', '1Hangar'), ('szyby', '1GlassBuilding')):
    q = B[n]; s = bl(q['wzor'])
    for k, v in (('BUILDING', '%d ' % q['nr']), ('NAME', '"E(%s)C(%s)"' % (q['en'], q['en'])), ('KIND', str(q['kind'])), ('ICON', ik), ('IDENT', q['ident'])): s, i = re.subn(rb'(?m)^([ \t]*%s +)[^\r\n]*' % k.encode(), lambda m: m.group(1)+v.encode(), s); assert i == 1, k
    a = bl(q['nr']); assert q['ident'].encode() in a; t = t.replace(a, s.rstrip()+b'\r\n'); print(s.decode())
nowe[T1] = t
def wri(p, pary):
    x = rd(p).decode('utf-16')
    for w, z in pary: x, i = re.subn(w, z, x); assert i == 1, (p, w)
    nowe[p] = b'\xff\xfe'+x.encode('utf-16-le')
wri('Data/GameInit/BuildNames.wri', ((r'(?m)^49 "[^"]*"', '49 "hangar lab"'), (r'(?m)^52 "[^"]*"', '52 "glass lab"'))); wri('Data/GameInit/#POL/BuildNames.wri', ((r'(?m)^49 "[^"]*"', '49 "Lab. hangarowe"'), (r'(?m)^52 "[^"]*"', '52 "Lab. szklane"')))
wri('Texts/LangEng.wri', ((r'(?m)^25016=[^\r\n]*', '25016=Upgrade to Hangar lab'), (r'(?m)^25017=[^\r\n]*', '25017=Upgrade to Glass lab'))); wri('Texts/LangPOL.wri', ((r'(?m)^25016=[^\r\n]*', '25016=Zamień w Laboratorium hangarowe'), (r'(?m)^25017=[^\r\n]*', '25017=Zamień w Laboratorium szklane')))
CB = 'Interface/CommButtons.dat'; d = bytearray(rd(CB)); s_, n_ = struct.unpack_from('<2I', d); bo = 8+199*s_
IKONY = (20, 21)      # tymczasowe (B_BasicLab i LabBasicResearch); Mietek rysuje wlasne i sam zajmuje pola od 213, wiec arkuszy buttons.png stad nie ruszac
for i, stara, naz, arg, ik in ((321, b'B_Hangar', b'LabHangar', b'114', IKONY[0]), (322, b'B_GlassBuilding', b'LabGlass', b'113', IKONY[1])):
    o = bo+117*i; assert bytes(d[o+1:o+1+d[o]]) in (stara, naz); d[o:o+51] = bytes([len(naz)])+naz.ljust(50, b'\0'); struct.pack_into('<H', d, o+51, ik); struct.pack_into('<H', d, o+60, 248); d[o+62:o+113] = b'\x03'+arg.ljust(50, b'\0')
o, = [8+199*j+55+2*18 for j in range(s_) if struct.unpack_from('<H', d, 8+199*j)[0] == 55]
for pole, i in ((12, 322), (14, 321)): w = struct.unpack_from('<H', d, o+2*pole)[0]; assert w in (0, i+1), w; struct.pack_into('<H', d, o+2*pole, i+1)
nowe[CB] = bytes(d)
def kod(p, enc, *pary):
    x = rd(p).decode(enc); nl = '\r\n' if '\r\n' in x else '\n'
    for a, z in pary:
        a, z = a.replace('\n', nl), z.replace('\n', nl)
        if z in x or '[505]' in z and '[505]' in x: continue
        assert x.count(a) == 1, (p, a, x.count(a)); x = x.replace(a, z)
    nowe[p] = x.encode(enc)
kod('Libraries/Soviet_WeaponsLogic.src', 'cp1250', ('(przycisk LabChemical)\n', '(przycisk LabChemical)\n// 113  = CommPanelCommand p1: laboratorium szklane, USA (przycisk LabGlass)\n// 114  = CommPanelCommand p1: laboratorium hangarowe, USA (przycisk LabHangar)\n'),
    ('// Przycisk LabChemical (strona rozbudowy laboratorium, Arabowie i Rosjanie): modul chemiczny (rodzaj 53).\nExport Function Soviet_UpgradeLabChemical(units);\n', '// Przyciski LabChemical (Arabowie i Rosjanie, rodzaj 53), LabGlass (USA, rodzaj 52) i LabHangar (USA, rodzaj 49) na stronie\n// zamiany laboratorium: zamienia pierwsza polowke w modul podanego rodzaju. nations = nacje, ktore moga go miec.\nExport Function Soviet_UpgradeLabCustom(units, kind, nations);\n'),
    ('GetNation(lab) in [nation_arabian, nation_russian] then\n       if GetLabKind(lab, 1) <> 53 and BuildingStatus(lab) <> bs_build then\n          ComUpgradeLab(lab, 53);\n', 'GetNation(lab) in nations then\n       if GetLabKind(lab, 1) <> kind and BuildingStatus(lab) <> bs_build then\n          ComUpgradeLab(lab, kind);\n'),
    ('if p1 = 112 then\n   Soviet_UpgradeLabChemical(units);\n', 'if p1 = 112 then\n   Soviet_UpgradeLabCustom(units, b_LabChemical, [nation_arabian, nation_russian]);\n\nif p1 = 113 then\n   Soviet_UpgradeLabCustom(units, b_LabGlass, [nation_american]);\n\nif p1 = 114 then\n   Soviet_UpgradeLabCustom(units, b_LabHangar, [nation_american]);\n'))
x = rd('Libraries/Soviet_GlobalVars.src').decode('cp1250')
for a, z in (('b_GlassBuilding', 'b_LabGlass'), ('b_Hangar', 'b_LabHangar')): x = re.sub(r'\b%s\b' % a, z, x)
x = re.sub(r'(?m)^(b_LabGlass +:= 52;)[^\r\n]*', r'\1 // lab module, building 106 (us)', re.sub(r'(?m)^(b_LabHangar +:= 49;)[^\r\n]*', r'\1 // lab module, building 103 (us)', x)); nowe['Libraries/Soviet_GlobalVars.src'] = x.encode('cp1250')
kod('lua/CommPanel/commpanel.lua', 'utf-8', ('-- Laboratorium chemiczne (rodzaj 53). Silnik nie zna jego przycisku badan, wiec po rozbudowie\n', '-- Nowe moduly laboratorium: hangarowe 49 i szklane 52 (USA), chemiczne 53 (Arabowie, Rosjanie). Silnik nie zna ich przyciskow badan, wiec po rozbudowie\n'),
    ('BUTTON_LABCHEMICAL = 323;\n', 'BUTTON_LABHANGAR   = 321;\nBUTTON_LABGLASS    = 322;\nBUTTON_LABCHEMICAL = 323;\n'), ('bud_lab_chemical   = 53;\n\nfunction isChemicalLabButton(STATE, BUTTONID)\n    if (BUTTONID == BUTTON_LABCHEMICAL) and isNewContentHidden() then\n', 'NEW_LAB_KINDS      = { [49] = BUTTON_LABHANGAR, [52] = BUTTON_LABGLASS, [53] = BUTTON_LABCHEMICAL };\n\n-- Czy przycisk ma zniknac: nowe moduly w kampanii, przycisk modulu juz postawionego i przycisk badan modulu bez badan.\nfunction isNewLabButton(STATE, BUTTONID)\n    local NEWLAB = (BUTTONID == BUTTON_LABHANGAR) or (BUTTONID == BUTTON_LABGLASS) or (BUTTONID == BUTTON_LABCHEMICAL);\n    if NEWLAB and isNewContentHidden() then\n'),
    ('    if (BUTTONID == 198) or (BUTTONID == BUTTON_LABCHEMICAL) then\n        return (U.KIND ~= 6) and (U.KIND1 == bud_lab_chemical);\n    end;\n    return (BUTTONID == 199) and (U.KIND2 == bud_lab_chemical);\n', '    if NEWLAB then\n        return (U.KIND ~= 6) and (U.KIND1 ~= nil) and (NEW_LAB_KINDS[U.KIND1] == BUTTONID);\n    end;\n    if (BUTTONID == 198) then\n        return (U.KIND ~= 6) and (U.KIND1 ~= nil) and (NEW_LAB_KINDS[U.KIND1] ~= nil);\n    end;\n    return (BUTTONID == 199) and (U.KIND2 ~= nil) and (NEW_LAB_KINDS[U.KIND2] ~= nil);\n'),
    ('elseif isChemicalLabButton(STATE, BUT.ID) or', 'elseif isNewLabButton(STATE, BUT.ID) or'))
kod('lua/soviet_tech.lua', 'utf-8', ('bud_lab_chemical   = 53; -- budynki 107 i 108\n', 'bud_lab_chemical   = 53; -- budynki 107 i 108\nbud_lab_hangar     = 49; -- budynek 103\nbud_lab_glass      = 52; -- budynek 106\n'), ('    [504] = 215, -- rozbudowa kriogeniczna, budynek 104\n', '    [504] = 215, -- rozbudowa kriogeniczna, budynek 104\n    [505] = %d, -- laboratorium hangarowe (LabHangar)\n    [506] = %d, -- laboratorium szklane (LabGlass)\n' % IKONY+''),
    ('-- Ikona laboratorium chemicznego w panelu', '-- Ikony laboratorium chemicznego, hangarowego i szklanego w panelu'), ('        return 503;\n    end;\n', '        return 503;\n    elseif (KIND == bud_lab_hangar) then\n        return 505;\n    elseif (KIND == bud_lab_glass) then\n        return 506;\n    end;\n'))
for k, ik in ((505, IKONY[0]), (506, IKONY[1])): x = nowe['lua/soviet_tech.lua']; nowe['lua/soviet_tech.lua'] = re.sub(rb'(\[%d\] = )\d+' % k, rb'\g<1>%d' % ik, x)
for p in nowe: print(p, 'zmiana' if nowe[p] != st[p] else 'bez zmian')
if '--zapisz' in sys.argv:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_laby_us'; os.makedirs(kop+'/POL'); [shutil.copy2(W.M+'/'+p, kop+('/POL' if '#POL' in p else '')) for p in st]
    for p in nowe: assert open(W.M+'/'+p, 'rb').read() == st[p], ('plik zmienil sie w trakcie', p)
    for p in nowe: open(W.M+'/'+p, 'wb').write(nowe[p])
    print('zapisane, kopia w', kop)
