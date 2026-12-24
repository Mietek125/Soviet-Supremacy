"""wpisy.py <vehicles.txt z RHM> <vehicles.txt z SSMod, tylko mozdzierz> <wynik.txt>: gotowe wpisy do vehicles.txt dla modow znajomego. Statystyki skopiowane z podobnych oryginalow, zmienione tylko nazwa, symbol, kola, waga, ruch i obrot."""
import re, sys
from opisy import *; from opisy_broni import *
t, t2 = (open(p, encoding='latin1').read().replace('\r\n', '\n') for p in sys.argv[1:3])
def blok(rodz, n): m = re.search(r'(?m)^[ \t]*%s +%d *\n(?:(?![ \t]*(?:%s|END_OF_CHASSIS|END_OF_WEAPONS)\b).*\n)*' % (rodz, n, rodz), t2 if n == 84 else t); return m[0]
def ust(b, k, w): b, n = re.subn(r'(?m)^([ \t]*)%s\b.*$' % k, lambda m: '%s%s %s' % (m[1], k, w), b, count=1); return b if n else re.sub(r'(?m)^([ \t]*)(SYMBOL .*)$', lambda m: '%s%s\n%s%s %s' % (m[1], m[2], m[1], k, w), b, count=1)
bez = lambda b, k: re.sub(r'(?m)^[ \t]*%s\b.*\n' % k, '', b)
o = ['{Wpisy do Data/GameInit/vehicles.txt. Wkleic kazda czesc przed END_OF_WHEELS_AND_TRACKS, END_OF_CHASSIS i END_OF_WEAPONS.}', '{Numery (kola i podwozia 40+, bronie 180+) sa przykladowe, zmienic na wolne. Limity gry: 50 kol, 100 podwozi, 200 broni.}', '{Statystyki, koszty, PRODUCED_IN i TECHNOLOGY sa skopiowane z podobnych pojazdow i broni (RHM), do ustawienia wedlug potrzeb.}', '{NATION American, bo gra zna tylko trzy nacje.}', '', '{--- WHEELS_AND_TRACKS ---}']
KN = {}; r = {'x-small': 'WHEEL', 'x-big': 'WHEEL', 'x-med': 'WHEEL', 'x-fan': 'HOVER', 'x-prop': 'HOVER', 'x-morph': 'SPEC', 'x-halftrack': 'TRACK', 'x-heavytrack': 'TRACK'}
for i, (k, s) in enumerate(r.items()): KN[k] = 40+i; o.append('       %s %d 1 wh-%s' % (s, KN[k], k))
o += ['', '{--- CHASSIS ---}']
for i, (p, z, nz, w, ru) in enumerate((('lw', 12, 'Xenian light trike', 1, 'Wheeled'), ('mh', 11, 'Xenian medium hovercraft', 2, 'Hover'), ('morph', 5, 'Xenian light morphling', 1, 'Special_tracks'), ('ht', 14, 'Xenian half-track', 2, 'Tracked'), ('heavyt', 24, 'Xenian heavy tracked', 3, 'Tracked'))):
    b = blok('CHASSIS_TYPE', z); b = re.sub(r'CHASSIS_TYPE +\d+', 'CHASSIS_TYPE  %d' % (40+i), b, count=1)
    for k, v in (('NAME', '"E(%s)C(%s)"' % (nz, nz)), ('NATION', 'American'), ('WEIGHT', w), ('SYMBOL', SYMBOL[p]), ('MOVEMENT_TYPE', ru), ('ANIM_ENGINE', '1 1 1 10 10 10'), ('ANIM_CONTROL', '1 36 1 1 1 1 1 10 10 10'), ('WHEELS', '%d   %s' % (len(KOLA[p]), '  '.join(str(KN[k[0]]) for k in KOLA[p])))): b = ust(b, k, v)
    if p == 'morph': b = ust(b, 'UNIT_SIZE', 7)
    if p in ('lw', 'morph', 'heavyt'): b = b.rstrip('\n')+'\n        DENY_ENGINE %d\n' % (2 if p == 'heavyt' else 3)      # brak grafiki tego silnika
    o.append(b.rstrip('\n'))
o += ['', '{--- WEAPONS ---}']
for i, (k, z, nz, w, uw) in enumerate((('qmg', 24, 'Quad machine gun', 1, ''), ('dlg', 3, 'Double light gun', 1, ''), ('dgun', 5, 'Double gun', 2, ''), ('dgg', 25, 'Double Gatling gun', 2, ''), ('tgun', 6, 'Triple heavy gun', 3, ''), ('dlas', 9, 'Double laser', 2, 'CUSTOMLASER n'), ('dflame', 26, 'Double flamethrower', 3, ''), ('rocket', 7, 'Rocket launcher', 2, ''), ('radmort', 84, 'Radioactive mortar', 3, ''), ('art', 84, 'Artillery gun', 4, ''))):
    b = blok('WEAPON_TYPE', z); b = re.sub(r'WEAPON_TYPE +\d+', 'WEAPON_TYPE  %d' % (180+i), b, count=1)
    for kk, v in (('NAME', '"E(%s)C(%s)"' % (nz, nz)), ('NATION', 'American'), ('SYMBOL', NAZWY[k]), ('ROTATE_TYPE', RODZAJ[k]), ('WEIGHT', '%d  %d' % (w, 4 if w == 4 else 3))): b = ust(b, kk, v)
    b = bez(bez(b, 'DENY_CHASSIS'), 'DENY_CHASSIS_HINT')
    if z == 84: b = bez(b, 'TECHNOLOGY')      # numer z SSMod, w innych modach znaczy co innego
    L = dict(qmg=4, dlg=2, dgun=2, tgun=3, dlas=2, dflame=2, rocket=2).get(k)      # tyle luf strzela na zmiane
    if L: b = re.sub(r'(ANIM +)\d+', lambda m: m[1]+str(L), b, count=1)
    if k == 'art': b = re.sub(r'MINMAX_RANGE.*', 'MINMAX_RANGE  10  25', re.sub(r'(?m)DAMAGE.*', 'DAMAGE 250 400 300', b, count=1), count=1)
    if k == 'dgg': b = ust(b, 'DISCHARGE', 'K6')
    if uw: b = b.rstrip('\n')+'\n        {%s: wpisac numer granatowego lasera z danego moda i usunac nawias}\n' % uw
    if k == 'art': b = b.rstrip('\n')+'\n        {tylko na budynki: DENY_CHASSIS i numery wszystkich podwozi danego moda}\n'
    o.append(b.rstrip('\n'))
open(sys.argv[3], 'w', encoding='latin1', newline='\r\n').write('\n'.join(o)+'\n')
