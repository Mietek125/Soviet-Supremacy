"""kriogenika.py [--zapisz]: badanie 156 Kriogenika (USA, laboratorium syberytowe, po Energii z syberytu), wymagane do rozbudowy kriogenicznej (budynek 104, przycisk 310).
Przy okazji podpina ikony, ktore Mietek juz ma w arkuszach: 213 Automatyka, 214 konstrukcja nosna, 216 dziala dlugolufowe i amerykanska rozbudowa zaawansowana, 123 Mk. 2. Nie rusza arkuszy buttons.png.
IK = ikona badania (tymczasowa 21; docelowo platek sniegu, wtedy zmienic IK i IKF). Zmienia tylko wlasne wpisy, mozna powtarzac."""
NIEAKTUALNE = 'Przyciski, badania i ikony sa teraz w chemia.py (24.12.2026); ponowne uruchomienie tego skryptu cofneloby zmiany.'
import sys as _s; _s.exit(NIEAKTUALNE)
import os, re, struct, sys, time
T = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(T))))+'/'; ST = {}; N = {}; GI = 'Data/GameInit/'
IK, IKF = 21, None      # IKF = ikona przycisku rozbudowy 310 (None = bez zmian)
def cz(p): ST.setdefault(p, open(M+p, 'rb').read()); return N.get(p, ST[p])
def raz(p, a, z, znak):
    x = cz(p); nl = '\r\n' if b'\r\n' in x else '\n'; a, z, k = (q.replace('\n', nl).encode('cp1250') for q in (a, z, znak))
    if k in x: return
    assert x.count(a) == 1, (p, a, x.count(a)); N[p] = x.replace(a, z)
raz(GI+'technologies.txt', '      TECHNOLOGY  160 \n', '      TECHNOLOGY  156 \n      NAME "Cryogenics"\n      NATIONS 1 0 0\n      REQUIRES 1 21\n      LAB  11 \n      TIME 100\n      HINT 25021\n\n      TECHNOLOGY  160 \n', 'TECHNOLOGY  156 ')
raz(GI+'buildings.txt', '      IDENT u-watertower\n', '      IDENT u-watertower\n      TECHNOLOGY 156\n', 'TECHNOLOGY 156')
def wri(p, f): x = cz(p); assert x[:2] == b'\xff\xfe'; N[p] = b'\xff\xfe'+f(x[2:].decode('utf-16-le')).encode('utf-16-le')
def nazwa(s, q):
    if re.search(r'(?m)^156 "', s): return s
    assert len(re.findall(r'(?m)^160 "', s)) == 1; return re.sub(r'(?m)^160 "', '156 "%s"\r\n160 "' % q, s)
wri(GI+'TechNames.wri', lambda s: nazwa(s, 'Cryogenics')); wri(GI+'#POL/TechNames.wri', lambda s: nazwa(s, 'Kriogenika'))
def tekst(s, a, b):
    if re.search(r'(?m)^25020=', s): assert a in s and b in s, 'teksty 25020/25021 zajete'; return s
    m = re.search(r'(?m)^25019=[^\r\n]*(\r\n)?', s); return s[:m.end()]+('' if m[1] else '\r\n')+'25020=%s\r\n25021=%s\r\n' % (a, b)+s[m.end():]
wri('Texts/LangPOL.wri', lambda s: tekst(s, 'Zbadaj Kriogenikę.~Umożliwia kriogeniczną rozbudowę fabryki.', 'Wymaga znajomości Kriogeniki.'))
wri('Texts/LangEng.wri', lambda s: tekst(s, 'Research Cryogenics.~Allows to build the cryogenic factory extension.', 'Requires Cryogenics.'))
CB = 'Interface/CommButtons.dat'; d = bytearray(cz(CB)); s, n = struct.unpack_from('<2I', d); bo = 8+199*s; naz = lambda i: bytes(d[bo+117*i+1:bo+117*i+1+d[bo+117*i]])
ktory = lambda q: next((i for i in range(n) if naz(i) == q), None); K = b'LR_Criogenic'
if ktory(K) is None:
    e = bo+117*n; assert d[e:e+4] == b'CBEx' and len(d) == e+6+2*n; wz = ktory(b'LR_SibEng'); wym, tw = struct.unpack_from('<H', d, bo+117*wz+53)[0], struct.unpack_from('<H', d, bo+117*ktory(b'LR_SibPow')+115)[0]
    d[e:e] = bytes([len(K)])+K.ljust(50, b'\0')+struct.pack('<4HBH', IK, 21, 156, 0, 0, 242)+b'\x03'+b'156'.ljust(50, b'\0')+struct.pack('<2H', 25020, tw); d.extend(b'\0\0'); n += 1; struct.pack_into('<I', d, 4, n)
k = ktory(K); struct.pack_into('<H', d, bo+117*k+51, IK)
o, = [8+199*i+55+2*(18+10) for i in range(s) if struct.unpack_from('<H', d, 8+199*i)[0] == 62]; w = struct.unpack_from('<H', d, o)[0]; assert w in (0, k+1), w; struct.pack_into('<H', d, o, k+1)
o = bo+117*ktory(b'FE_Criogenic'); struct.pack_into('<H', d, o+53, 156); struct.pack_into('<2H', d, o+113, 25015, 25021)
if IKF: struct.pack_into('<H', d, o+51, IKF)
for q, i in ((b'LR_Automation', 213), (b'LR_RSS', 214), (b'LR_LongBarrelGun', 216), (b'FE_Advanced', 216), (b'UpgradeRocketExt', 123)): struct.pack_into('<H', d, bo+117*ktory(q)+51, i)
N[CB] = bytes(d)
L = 'lua/soviet_tech.lua'
raz(L, 'IT_LR_Automation = 160;\n', 'IT_LR_Criogenic = 156;\nIT_LR_Automation = 160;\n', 'IT_LR_Criogenic = 156')
raz(L, '    {\n        TECH = IT_LR_Automation,\n', '    {\n        TECH = IT_LR_Criogenic,\n        BUTTON = %d\n    },\n    {\n        TECH = IT_LR_Automation,\n' % IK, 'TECH = IT_LR_Criogenic,')
x = cz(L); x, i = re.subn(rb'(TECH = IT_LR_Criogenic,\s+BUTTON = )\d+', lambda m: m[1]+b'%d' % IK, x); assert i == 1; N[L] = x
G, F = 'Libraries/Soviet_GlobalVars.src', 'Libraries/Soviet_Functions.src'
raz(G, 'tech_Automation, tech_ReinforcedStructure,', 'tech_Cryogenics, tech_Automation, tech_ReinforcedStructure,', 'tech_Cryogenics, ')
raz(G, 'tech_Automation               := 160;\n', 'tech_Cryogenics               := 156;\ntech_Automation               := 160;\n', 'tech_Cryogenics               :=')
raz(F, '    for i := 160 to 162 do\n        SetTech(i, side, state_disabled);\n', '    SetTech(156, side, state_disabled);\n\n    for i := 160 to 162 do\n        SetTech(i, side, state_disabled);\n', 'SetTech(156, side')
raz(F, '// 160 automatyka, 161', '// 156 kriogenika, 160 automatyka, 161', '// 156 kriogenika')
zm = [p for p in N if N[p] != ST[p]]; print('zmiany:', *zm, sep='\n  ')
if '--zapisz' in sys.argv and zm:
    kop = T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S')+'_kriogenika/'
    for p in ST: assert open(M+p, 'rb').read() == ST[p], ('plik zmienil sie w trakcie', p)
    for p in zm: os.makedirs(os.path.dirname(kop+p), exist_ok=True); open(kop+p, 'wb').write(ST[p])
    for p in zm: open(M+p, 'wb').write(N[p])
    print('zapisane, kopia', kop)
