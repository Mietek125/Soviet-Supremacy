"""dodaj_do_gry.py [--zapisz]: podwozie 33 i bron 94 dostaja wlasna grafike w vehicles.txt (zmienia tylko te linie, kopia w kopie/)"""
import sys, os, re, shutil, time
p = os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../Data/GameInit/vehicles.txt'); b = open(p, 'rb').read(); st = b
def blok(b, pocz, nast):
    m = re.search(pocz, b); assert m, pocz; k = re.search(nast, b[m.end():]); return m.start(), m.end()+k.start()
def zam(t, a, c): assert len(re.findall(a, t)) == 1, a; return re.sub(a, c, t)
if b'wh-r-minesweep' not in b: b = zam(b, rb'( +)(HOVER 26 1 wh-a-hehoverentire[ \t]*)(\r?\n)', rb'\1\2\3\1TRACK 27 1 wh-r-minesweep\3')
i, j = blok(b, rb'CHASSIS_TYPE +33\b', rb'CHASSIS_TYPE|END_OF_CHASSIS'); b = b[:i]+zam(zam(b[i:j], rb'SYMBOL r-(heavyt|minesweep)', b'SYMBOL r-minesweep'), rb'WHEELS 2 +(24 +24|27 +27)', b'WHEELS 2   27  27')+b[j:]
i, j = blok(b, rb'WEAPON_TYPE +94\b', rb'WEAPON_TYPE|END_OF_WEAPONS'); b = b[:i]+zam(b[i:j], rb'SYMBOL n-(doze|trawl)', b'SYMBOL n-trawl')+b[j:]
import difflib; print('\n'.join(l for l in difflib.unified_diff(st.decode('latin1').splitlines(), b.decode('latin1').splitlines(), lineterm='', n=2)))
if '--zapisz' in sys.argv and b != st:
    k = os.path.dirname(os.path.abspath(__file__))+'/kopie'; os.makedirs(k, exist_ok=True); shutil.copy2(p, k+time.strftime('/vehicles_%Y%m%d_%H%M%S.txt')); open(p, 'wb').write(b); print('zapisane')
