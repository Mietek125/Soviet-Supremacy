"""chemia.py [--zapisz]: badania laboratorium chemicznego (KIND 53) i wspolny przycisk tego laboratorium dla trzech nacji (Mietek 24.12.2026).
Badania: 156 Kriogenika (USA, przeniesiona z lab. syberytowego), 163 Miotacz cieklego syberytu (Arabowie, bron 86), 157-159 Rozwiniecie technologii chemicznych 1-3 (wszyscy, na razie bez efektow).
Strona IG_ChemResearch (167) na koncu CommButtons.dat, grupa technologii 8. Przycisk 321 (dawny LabChemicalUs) jest teraz wejsciem do badan (ChemResearch), 323 LabChemical buduje laboratorium u wszystkich.
Zastepuje laby_us.py i kriogenika.py w tym, co dotyczy przyciskow. Zmienia tylko wlasne wpisy, mozna powtarzac. Nie rusza arkuszy buttons.png."""
import os, re, struct, sys, time
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))+'/'; ST = {}; N = {}; GI = 'Data/GameInit/'
IK_MIOTACZ = 200      # tymczasowo znak skazenia; osobnej ikony miotacza jeszcze nie ma
def cz(p): ST.setdefault(p, open(M+p, 'rb').read()); return N.get(p, ST[p])
def raz(p, a, z, znak, ile=1):
    x = cz(p); nl = '\r\n' if b'\r\n' in x else '\n'; a, z, k = (q.replace('\n', nl).encode('utf-8' if p.endswith('.lua') else 'cp1250') for q in (a, z, znak))
    if k in x: return
    assert x.count(a) == ile, (p, a, x.count(a)); N[p] = x.replace(a, z)
def wri(p, f): x = cz(p); assert x[:2] == b'\xff\xfe'; N[p] = b'\xff\xfe'+f(x[2:].decode('utf-16-le')).encode('utf-16-le')
# technologie
F = GI+'technologies.txt'; x = cz(F); x, i = re.subn(rb'(TECHNOLOGY  156 (?:(?!TECHNOLOGY)[\s\S])*?LAB  )(?:11|53)', rb'\g<1>53', x); assert i == 1; N[F] = x
for k in (5, 8, 66, 67, 68): x = cz(F); x, i = re.subn(rb'(TECHNOLOGY  %d[ \t]*\r?\n(?:(?!TECHNOLOGY)[\s\S])*?NATIONS )[01] 1 0' % k, rb'\g<1>1 1 0', x); assert i == 1, k; N[F] = x   # biologia takze dla USA (Mietek 24.12)
def tech(n, naz, nac, wym, czas, hint): return '      TECHNOLOGY  %d \n      NAME "%s"\n      NATIONS %s\n      REQUIRES %s\n      LAB  53 \n      TIME %d\n      HINT %d\n\n' % (n, naz, nac, wym, czas, hint)
m = re.search(rb'TECHNOLOGY  156 (?:(?!TECHNOLOGY)[\s\S])*', cz(F)); b = re.sub(rb'TIME \d+', b'TIME 125', re.sub(rb'REQUIRES [\d ]+', b'REQUIRES 0', m[0])); N[F] = cz(F)[:m.start()]+b+cz(F)[m.end():]
raz(F, '      TECHNOLOGY  160 \n', tech(157, 'Chemical upgrade 1', '1 1 1', '0', 100, 25031)+tech(158, 'Chemical upgrade 2', '1 1 1', '1 157', 200, 25032)+tech(159, 'Chemical upgrade 3', '1 1 1', '1 158', 400, 25033)+'      TECHNOLOGY  160 \n', 'TECHNOLOGY  157 ')
x = cz(F); m = re.search(rb'(?m)^[ \t]*TECHNOLOGY  162 [\s\S]*?HINT 6960[^\n]*\n', x); assert m
if b'TECHNOLOGY  163 ' not in x: N[F] = x[:m.end()]+('\n'+tech(163, 'Liquid siberite thrower', '0 1 0', '2 70 26', 150, 25027)).rstrip('\n').replace('\n', '\r\n' if b'\r\n' in x else '\n').encode()+(b'\r\n' if b'\r\n' in x else b'\n')+x[m.end():]
V = GI+'vehicles.txt'; x = cz(V); m = re.search(rb'WEAPON_TYPE +86\b(?:(?!WEAPON_TYPE)[\s\S])*?TECHNOLOGY (70|163)', x); assert m; N[V] = x[:m.start(1)]+b'163'+x[m.end(1):]
raz(GI+'techgroups.txt', '  END_OF_TECHGROUPS', '\tGROUP 8\n\tTECH 156\n\tTECH 157\n\tTECH 158\n\tTECH 159\n\tTECH 163\n  END_OF_TECHGROUPS', 'GROUP 8')
def nazwy(L):
    def f(s):
        for n, q in L:
            if re.search(r'(?m)^%d "' % n, s): continue
            po = max(int(k) for k in re.findall(r'(?m)^(\d+) "', s) if int(k) < n)
            m = re.search(r'(?m)^%d "[^"\n]*"[^\r\n]*(\r?\n)?' % po, s)
            s = s[:m.end()]+('' if m[1] else '\r\n')+'%d "%s"' % (n, q)+('\r\n' if m[1] else '')+s[m.end():]
        return s
    return f
wri(GI+'TechNames.wri', nazwy([(157, 'Chemical upgrade 1'), (158, 'Chemical upgrade 2'), (159, 'Chemical upgrade 3'), (163, 'Liquid siberite thrower')]))
wri(GI+'#POL/TechNames.wri', nazwy([(157, 'Rozwinięcie technologii chemicznych 1'), (158, 'Rozwinięcie technologii chemicznych 2'), (159, 'Rozwinięcie technologii chemicznych 3'), (163, 'Miotacz ciekłego syberytu')]))
def teksty(L, stare):
    def f(s):
        w = [k for k, _ in L if re.search(r'(?m)^%d=' % k, s)]; assert not w or len(w) == len(L), w
        if w: s = re.sub(r'(?m)^(%s)=[^\r\n]*' % '|'.join(map(str, w)), lambda m: m[1]+'='+dict(L)[int(m[1])], s)
        else: m = re.search(r'(?m)^25024=[^\r\n]*(\r\n)?', s); s = s[:m.end()]+('' if m[1] else '\r\n')+''.join('%d=%s\r\n' % q for q in L)+s[m.end():]
        return s.replace(stare, '')
    return f
wri('Texts/LangPOL.wri', teksty([(25025, '[|H] Przeprowadź badania chemiczne'), (25026, '[|M] Zbadaj Miotacz ciekłego syberytu.~Pozwala na konstrukcję miotacza ciekłego syberytu. Produkcja wymaga rozbudowy pojemników i syberytowej.'), (25027, 'Wymaga znajomości Miotacza ciekłego syberytu.'),
    (25028, '[|X] Zbadaj Rozwinięcie technologii chemicznych 1.~Podstawy syntezy i oczyszczania związków chemicznych. Otwiera drogę do Rozwinięcia 2.'), (25029, '[|Y] Zbadaj Rozwinięcie technologii chemicznych 2.~Wydajniejsze katalizatory i trwalsze mieszanki. Otwiera drogę do Rozwinięcia 3.'), (25030, '[|Z] Zbadaj Rozwinięcie technologii chemicznych 3.~Synteza związków z udziałem syberytu. Najwyższy stopień rozwoju chemii.'), (25031, 'Wymaga Rozwinięcia technologii chemicznych 1'), (25032, 'Wymaga Rozwinięcia technologii chemicznych 2'), (25033, 'Wymaga Rozwinięcia technologii chemicznych 3')], ' Arabski miotacz płynnego syberytu wymaga rozbudowy pojemników i syberytowej.'))
wri('Texts/LangEng.wri', teksty([(25025, '[|H] Do chemical research'), (25026, '[|M] Research Liquid siberite thrower.~Allows construction of liquid siberite thrower vehicles. Production requires the stitching and siberite extensions.'), (25027, 'Requires Liquid siberite thrower.'),
    (25028, '[|X] Research Chemical upgrade 1.~Basics of synthesis and purification of chemical compounds. Opens the way to upgrade 2.'), (25029, '[|Y] Research Chemical upgrade 2.~More efficient catalysts and more stable mixtures. Opens the way to upgrade 3.'), (25030, '[|Z] Research Chemical upgrade 3.~Synthesis of compounds using siberite. The highest level of chemistry.'), (25031, 'Requires Chemical upgrade 1 technology'), (25032, 'Requires Chemical upgrade 2 technology'), (25033, 'Requires Chemical upgrade 3 technology')], ' The Arabian liquid siberite thrower requires the stitching and siberite extensions.'))
# przyciski i strony
CB = 'Interface/CommButtons.dat'; d = cz(CB); s, n = struct.unpack_from('<2I', d); pg = [bytearray(d[8+199*i:207+199*i]) for i in range(s)]; bo = 8+199*s; bt = [bytearray(d[bo+117*i:bo+117*i+117]) for i in range(n)]; og = d[bo+117*n:]; assert og[:4] == b'CBEx' and len(og) == 6+2*n; ex = bytearray(og)
naz = lambda b: bytes(b[1:1+b[0]]); kt = lambda q: next((i for i, b in enumerate(bt) if naz(b) == q), None)
def przyc(nm, ik, wym, tec, nast, kom, arg, t1, t2): return bytearray(bytes([len(nm)])+nm.ljust(50, b'\0')+struct.pack('<4HBH', ik, wym, tec, nast, 0, kom)+bytes([len(arg)])+arg.ljust(50, b'\0')+struct.pack('<2H', t1, t2))
str_ = lambda r: next((i for i, p in enumerate(pg) if struct.unpack_from('<H', p)[0] == r), None)
if str_(165) is not None and naz(pg[str_(165)][4:55]) == b'IG_ChemResearch': struct.pack_into('<H', pg[str_(165)], 0, len(pg)+68)   # gra otwiera strone o numerze ponad 69 jako indeks = numer - 69
if str_(167) is None: nm = b'IG_ChemResearch'; pg.append(bytearray(struct.pack('<2H', 167, 0)+bytes([len(nm)])+nm.ljust(50, b'\0')+bytes(144)))
assert naz(pg[str_(167)][4:55]) == b'IG_ChemResearch' and str_(167) == 98
assert naz(bt[321]) in (b'LabChemicalUs', b'ChemResearch'); bt[321] = przyc(b'ChemResearch', 217, 0, 0, str_(167)+1, 245, b'8', 25025, 0)
for q in (przyc(b'LR_SibThrower', IK_MIOTACZ, 70, 163, 0, 242, b'163', 25026, 246), przyc(b'LR_Chem1', 221, 0, 157, 0, 242, b'157', 25028, 25031), przyc(b'LR_Chem2', 222, 157, 158, 0, 242, b'158', 25029, 25031), przyc(b'LR_Chem3', 223, 158, 159, 0, 242, b'159', 25030, 25032)):
    i = kt(naz(q))
    if i is None: bt.append(q); ex += b'\0\0'
    else: bt[i] = q
for q in bt: assert len(q) == 117
i = kt(b'LR_Criogenic'); struct.pack_into('<4H', bt[i], 51, 220, 0, 156, 0); struct.pack_into('<2H', bt[i], 113, 25020, 0)
def pole(r, nac, k, stare, nowy):
    p = pg[str_(r)]; o = 55+2*(18*nac+k); w = struct.unpack_from('<H', p, o)[0]; z = 0 if nowy is None else kt(nowy)+1
    assert w in [0 if q is None else kt(q)+1 for q in stare]+[z], (r, nac, k, w); struct.pack_into('<H', p, o, z)
pole(55, 1, 14, [None, b'ChemResearch'], None); pole(55, 1, 6, [b'LabBio'], b'LabBioUs'); pole(55, 1, 12, [b'LabBioUs'], b'LabChemical')
pole(62, 1, 10, [b'LR_Criogenic'], None)
for nac in (1, 2, 3): pole(167, nac, 14, [None], b'LR_Chem1'); pole(167, nac, 16, [None], b'IconGroupCancel')
pole(167, 1, 0, [None], b'LR_Criogenic'); pole(167, 2, 0, [None], b'LR_SibThrower')
for k, q in ((0, b'LR_ApeNeural'), (2, b'LR_ApeBrain'), (12, b'LR_RadMat')): pole(58, 1, k, [q], None)   # biologia USA: bez badan, ktorych Amerykanie nie moga zrobic
N[CB] = struct.pack('<2I', len(pg), len(bt))+b''.join(pg)+b''.join(bt)+bytes(ex); C1 = kt(b'LR_Chem1')
# panel rozkazow
L = 'lua/CommPanel/commpanel.lua'; x = cz(L).decode('utf-8'); nl = '\r\n' if '\r\n' in x else '\n'
if 'BUTTON_CHEMRESEARCH' not in x:
    i = x.index('-- Nowe moduly laboratorium: biologiczne USA'); j = x.index('end;'+nl, x.index('return ((BUTTONID == BUTTON_UPGRADELAB2)', i))+4+len(nl)
    x = x[:i]+'''-- Nowe moduly laboratorium: biologiczne USA (rodzaj 13, budynek 106) i chemiczne (rodzaj 53: USA 103, Arabowie 107, Rosjanie 108).
-- Exe nie zna rodzaju 53, wiec w miejscu przycisku rozbudowy (198, 199) sami wstawiamy wejscie do badan chemicznych.
-- Biologiczne USA ma rodzaj 13 jak arabskie, wiec wejscie do badan (188, 189) daje samo exe.
BUTTON_CHEMRESEARCH  = 321; -- otwiera strone IG_ChemResearch (grupa technologii 8)
BUTTON_LABBIOUS      = 322;
BUTTON_LABCHEMICAL   = 323; -- wspolny dla wszystkich nacji
BUTTON_FE_ADVANCEDRU = 324; -- rosyjska rozbudowa zaawansowana (budynek 109), w kampanii schowana
BUTTON_LR_CHEM1      = %d;
BUTTON_LR_CHEM2      = %d;
BUTTON_LR_CHEM3      = %d;
TECH_CHEM1           = 157;
TECH_CHEM2           = 158;
KIND_LAB_CHEMICAL    = 53;
NEW_LAB_BUTTONS      = { [BUTTON_LABBIOUS] = 13, [BUTTON_LABCHEMICAL] = KIND_LAB_CHEMICAL };

-- Laboratorium bada albo stoi wstrzymane: exe zamienia wtedy 198 i 199 na wstrzymanie, wznowienie i anulowanie.
function isLabBusy(U)
    return (U.ACTIVITY == act_research) or (U.ACTIVITY == act_stand_by);
end;

-- Zamiana przyciskow laboratorium chemicznego: wejscie do badan i kolejny stopien rozwiniecia (1 -> 2 -> 3).
function getChemButton(STATE, BUTTONID)
    local U = STATE.CURUNIT;
    if (U == nil) then
        return BUTTONID;
    end;
    if (BUTTONID == BUTTON_UPGRADELAB1) or (BUTTONID == BUTTON_UPGRADELAB2) then
        local KIND = U.KIND1;
        if (BUTTONID == BUTTON_UPGRADELAB2) then
            KIND = U.KIND2;
        end;
        -- rodzaj 6: laboratorium bez modulow, rodzaj 7: jeden modul, druga polowke mozna dopiero rozbudowac
        if (KIND == KIND_LAB_CHEMICAL) and not isLabBusy(U)
           and (((BUTTONID == BUTTON_UPGRADELAB1) and (U.KIND ~= 6)) or ((BUTTONID == BUTTON_UPGRADELAB2) and (U.KIND == 8))) then
            return BUTTON_CHEMRESEARCH;
        end;
    elseif (BUTTONID == BUTTON_LR_CHEM1) then
        local SIDE = getStateSide(STATE);
        if isTechResearched(TECH_CHEM2, SIDE) then
            return BUTTON_LR_CHEM3;
        elseif isTechResearched(TECH_CHEM1, SIDE) then
            return BUTTON_LR_CHEM2;
        end;
    end;
    return BUTTONID;
end;

-- Czy przycisk ma zniknac: nowe moduly w kampanii i przycisk modulu juz postawionego.
function isNewLabButton(STATE, BUTTONID)
    local NEWKIND = NEW_LAB_BUTTONS[BUTTONID];
    if ((NEWKIND ~= nil) or (BUTTONID == BUTTON_CHEMRESEARCH)) and isNewContentHidden() then
        return true;
    end;
    local U = STATE.CURUNIT;
    return (U ~= nil) and (NEWKIND ~= nil) and (U.KIND ~= 6) and (U.KIND1 == NEWKIND);
end;
'''.replace('\n', nl) % (C1, C1+1, C1+2)+x[j:]
    N[L] = x.encode('utf-8')
raz(L, '''                if BUT.ID >= 0 then
                    -- Handle State HERE!
''', '''                BUT_ID = getChemButton(STATE, BUT.ID);
                if BUT_ID ~= BUT.ID then
                    BUTTONS[b][h] = GET_BUTTON(BUT_ID);
                    BUT           = BUTTONS[b][h];
                end;

                if BUT.ID >= 0 then
                    -- Handle State HERE!
''', 'BUT_ID = getChemButton(STATE, BUT.ID);')
x = cz(L).decode('utf-8')
if '-- ChemResearch' not in x: m = re.search(r'(?m)^    \[307\] = \{[^\n]*\n', x); assert m; N[L] = (x[:m.end()]+'    [321] = { [1] = {156,157,158,159},      [2] = {157,158,159,163},      [3] = {157,158,159} },             -- ChemResearch'+nl+x[m.end():]).encode('utf-8')
# ikony kolejki badan i panelu
S = 'lua/soviet_tech.lua'
raz(S, 'IT_LR_Automation = 160;\n', 'IT_LR_Chem1 = 157;\nIT_LR_Chem2 = 158;\nIT_LR_Chem3 = 159;\nIT_LR_Automation = 160;\n', 'IT_LR_Chem1 = 157;'); raz(S, 'IT_LR_LongGun = 162;\n', 'IT_LR_LongGun = 162;\nIT_LR_SibThrower = 163;\n', 'IT_LR_SibThrower = 163;')
raz(S, '    {\n        TECH = IT_LR_Automation,\n', ''.join('    {\n        TECH = IT_LR_%s,\n        BUTTON = %d\n    },\n' % q for q in (('Chem1', 221), ('Chem2', 222), ('Chem3', 223), ('SibThrower', IK_MIOTACZ)))+'    {\n        TECH = IT_LR_Automation,\n', 'TECH = IT_LR_Chem1,')
x = cz(S).decode('utf-8'); x = re.sub(r'    \[505\] = [^\n]*\n', '', x); x = re.sub(r"        -- arkusz ikon zalezy od interfejsu[\s\S]*?return 505;", "        return 503;", x); assert '505' not in x; N[S] = x.encode('utf-8')
# SAIL
W = 'Libraries/Soviet_WeaponsLogic.src'
raz(W, 'Soviet_UpgradeLabCustom(units, b_LabChemical, [nation_arabian, nation_russian]);', 'Soviet_UpgradeLabCustom(units, b_LabChemical, [nation_american, nation_arabian, nation_russian]);', 'b_LabChemical, [nation_american, nation_arabian, nation_russian]')
x = cz(W).decode('cp1250'); x = re.sub(r'if p1 = 114 then\r?\n   Soviet_UpgradeLabCustom\([^\n]*\n\r?\n', '', x); x = re.sub(r'(?m)^// 114  = [^\n]*\n', '', x); x = x.replace('// Przyciski LabChemical (Arabowie i Rosjanie, rodzaj 53), LabBioUs (USA, rodzaj 13) i LabChemicalUs (USA, rodzaj 53) na stronie', '// Przyciski LabChemical (wszystkie nacje, rodzaj 53) i LabBioUs (USA, rodzaj 13) na stronie'); N[W] = x.encode('cp1250')
G, H = 'Libraries/Soviet_GlobalVars.src', 'Libraries/Soviet_Functions.src'
raz(G, 'tech_Cryogenics, tech_Automation,', 'tech_Cryogenics, tech_ChemUpgrade1, tech_ChemUpgrade2, tech_ChemUpgrade3, tech_LiquidSiberite, tech_Automation,', 'tech_ChemUpgrade1, ')
raz(G, 'tech_Cryogenics               := 156;\n', 'tech_Cryogenics               := 156;\ntech_ChemUpgrade1             := 157;\ntech_ChemUpgrade2             := 158;\ntech_ChemUpgrade3             := 159;\ntech_LiquidSiberite           := 163;\n', 'tech_ChemUpgrade1             :=')
raz(H, '    SetTech(156, side, state_disabled);\n', '    for i := 156 to 159 do\n        SetTech(i, side, state_disabled);\n\n    SetTech(163, side, state_disabled);\n', 'for i := 156 to 159 do')
raz(H, '// 156 kriogenika, 160', '// 156 kriogenika, 157-159 rozwiniecia chemiczne, 163 miotacz cieklego syberytu, 160', '157-159 rozwiniecia')
zm = [p for p in N if N[p] != ST[p]]; print('przycisk LR_Chem1:', C1, '| zmiany:', zm)
if '--zapisz' in sys.argv and zm:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_chemia/'
    for p in ST: assert open(M+p, 'rb').read() == ST[p], ('plik zmienil sie w trakcie', p)
    for p in zm: os.makedirs(os.path.dirname(kop+p), exist_ok=True); open(kop+p, 'wb').write(ST[p])
    for p in zm: open(M+p, 'wb').write(N[p])
    print('zapisane, kopia', kop)
