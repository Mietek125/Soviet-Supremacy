"""dodaj_do_gry.py [--zapisz]: podwozie 34, gasienica 29, DENY_CHASSIS 34 dla broni 53 i 90 (vehicles.txt) i nazwy (VehicleNames.wri, takze #POL). Zmienia tylko te linie, kopie w kopie/."""
import sys, os, re, shutil, time, difflib
T = os.path.dirname(os.path.abspath(__file__)); GI = os.path.abspath(T+'/../../../../Data/GameInit'); Z = '--zapisz' in sys.argv
def zapisz(p, st, b, nazwa):
    if not Z or b == st: return
    os.makedirs(T+'/kopie', exist_ok=True); shutil.copy2(p, T+'/kopie/'+time.strftime('%Y%m%d_%H%M%S_')+nazwa); assert open(p, 'rb').read() == st; open(p, 'wb').write(b); print('zapisane', p)
p = GI+'/vehicles.txt'; b = st = open(p, 'rb').read(); nl = b'\r\n' if b'\r\n' in b else b'\n'
def blok(pocz, nast): m = re.search(pocz, b); assert m, pocz; return m.start(), m.end()+re.search(nast, b[m.end():]).start()
if not re.search(rb'CHASSIS_TYPE +34\b', b):
    assert not re.search(rb'(TRACK|WHEEL|HOVER|SPEC) +29 ', b)
    b, n = re.subn(rb'( +TRACK 28 1 wh-r-minesweepr[ \t]*\r?\n)', lambda m: m[1]+b'       TRACK 29 1 wh-r-superheavy'+nl, b); assert n == 1
    W = '''      CHASSIS_TYPE  34 
        NAME "E(Superheavy tracked)C(Superheavy tracked)"
        NATION Russian
        WEIGHT 3
        SYMBOL r-superheavy
        OIL 0
        SIBERIUM 0
        CANS 100
        TIME 130
        SOUND_NAME heavyTrack
        SOUND_TYPE 1
        SEL_XY 0 -30
        DEFEND 130
        PROTECTION 135
        SPEED 5
        MOVEMENT_TYPE Tracked
        ANIM_ENGINE 1 1 1 10 10 10
        ANIM_CONTROL 1 1 1 1 1 10 10 10 10 10
        UNIT_SIZE 10
        TRAMPLE Big 3 3  0 3
        VEHICLE_TYPE Combined
        WHEELS 2   29  29
        PRODUCED_IN 16
        PRODUCED_IN_EX 44
        DENY_ENGINE 1
        DENY_ENGINE_HINT 6888
        TECHNOLOGY 84
'''.replace('\n', nl.decode()).encode()
    b, n = re.subn(rb'(?m)^( +END_OF_CHASSIS\b)', lambda m: W+m[1], b); assert n == 1
for w in (53, 90):
    i, j = blok(rb'WEAPON_TYPE +%d\b' % w, rb'WEAPON_TYPE|END_OF_WEAPONS'); t = b[i:j]
    if b'DENY_CHASSIS' not in t: t, n = re.subn(rb'( +WEIGHT +3 +3[ \t]*\r?\n)', lambda m: m[1]+b'        DENY_CHASSIS 34'+nl, t); assert n == 1; b = b[:i]+t+b[j:]
print('\n'.join(l for l in difflib.unified_diff(st.decode('latin1').splitlines(), b.decode('latin1').splitlines(), lineterm='', n=1))); zapisz(p, st, b, 'vehicles.txt')
for q, na, n0 in (('', 'Superheavy tracked', 'VehicleNames.wri'), ('/#POL', 'Superciężkie poj. gąs.', 'POL_VehicleNames.wri')):
    p = GI+q+'/VehicleNames.wri'; st = open(p, 'rb').read(); t = st.decode('utf-16')
    if not re.search(r'(?m)^Chassis 34 ', t): t, n = re.subn(r'(Chassis 33 "[^"]*"\r?\n)', lambda m: m[1]+'Chassis 34 "%s"\r\n' % na, t); assert n == 1; print(p, na)
    zapisz(p, st, b'\xff\xfe'+t.encode('utf-16-le'), n0)
