"""waga_sterowania.py [--zapisz]: sterowania 1, 2, 3 i 5 pasuja tez do podwozi klasy 4 (trał 33, ciezkie gasienicowe USA 4).
Bronie 93 i 94 dostaja DENY_CHASSIS, zeby przez to nie dalo sie ich zlozyc z Behemotem (25, 26), a zurawia 93 z podwoziem trału."""
import sys, os, re, shutil, time, difflib
T = os.path.dirname(os.path.abspath(__file__)); p = os.path.abspath(T+'/../../../../Data/GameInit/vehicles.txt'); b = st = open(p, 'rb').read(); nl = b'\r\n' if b'\r\n' in b else b'\n'
def zmien(b, pocz, nast, f):
    m = re.search(pocz, b); assert m, pocz; j = m.end()+re.search(nast, b[m.end():]).start(); return b[:m.start()]+f(b[m.start():j])+b[j:]
for c in (1, 2, 3, 5):
    def f(t): t, n = re.subn(rb'(WEIGHT +1 +)[34]', rb'\g<1>4', t); assert n == 1; return t
    b = zmien(b, rb'CONTROL_TYPE +%d\b' % c, rb'CONTROL_TYPE|END_OF_CONTROLS', f)
for w, d in ((93, b'25 26 33'), (94, b'25 26')):
    def f(t):
        if b'DENY_CHASSIS' in t: return t
        t, n = re.subn(rb'(        WEIGHT +4 +4[ \t]*\r?\n)', lambda m: m[1]+b'        DENY_CHASSIS '+d+nl, t); assert n == 1; return t
    b = zmien(b, rb'WEAPON_TYPE +%d\b' % w, rb'WEAPON_TYPE|END_OF_WEAPONS', f)
print('\n'.join(l for l in difflib.unified_diff(st.decode('latin1').splitlines(), b.decode('latin1').splitlines(), lineterm='', n=1)))
if '--zapisz' in sys.argv and b != st: shutil.copy2(p, T+time.strftime('/kopie/vehicles_%Y%m%d_%H%M%S.txt')); assert open(p, 'rb').read() == st; open(p, 'wb').write(b); print('zapisane')
