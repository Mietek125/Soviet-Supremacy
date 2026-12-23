"""Wieza z kratownicy (elektrownia syberytowa USA z bety). Wymiary z klatki 3 sprite'a b-u-siberiumpower i ze screena Mietka.
blender.exe -b --factory-startup --python wieza_syberyt.py -- <pietra 3|2> <katalog wyjsciowy> [zapisz.blend]
pietra=2 = wersja z gry, sluzy do porownania liczbowego z oryginalem."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; P = int(a[0]); OUT = a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto()
R = 34.3; T = 36.; Z = P*T; HW = 24.5       # promien, wysokosc pietra, polowa kata skrzyni
blacha = material('blacha_jasna', C(196, 204, 198), .45, .13, (9., 1.15, .8)); boki = material('blacha_boki', C(150, 155, 150), .35, .5, (4., 1.2, .9))
slup = material('slup', C(122, 134, 142), .35, .16, None, .2, .5); obr = material('obrecz', C(128, 124, 138), .38, .2, None, .2, .5); drut = material('drut', C(158, 171, 178), .2, .6, None, .2, .45, .25, .07)
ciemny = material('ciemny', C(22, 24, 26), .4, .5); lam = material('lamele', C(200, 206, 200), .3, .8, (3., 1.5, .5)); strona = material('ow_side', C(30, 60, 220), .05, .3); maszt = material('maszt', C(96, 98, 98), .3, .8, None, .2, .5)
yo = R*math.sin(math.radians(HW)); xo = R*math.cos(math.radians(HW))
for k, ang in enumerate((-60, 60, 180)):       # trzy skrzynie co 120 stopni
    m = obrot(ang); n = 'Skrzynia%d_' % k
    graniasto(n+'korpus', [(4.5, -2.8), (xo-2.2, -yo+3.4), (xo-2.2, yo-3.4), (4.5, 2.8)], .5, Z-2.6, boki, m)
    daszek(n+'dach', 3.8, 5.2, xo-.6, yo, Z+1, 2.6, blacha, m)
    for s in (-1, 1):
        y0, y1 = sorted((s*yo, s*(yo-6.4)))
        klocek(n+'slup%d' % s, xo-3.2, xo+.6, y0, y1, 0, Z-.8, slup, m, .8)
    for p in range(P):
        z = p*T; klocek(n+'belka%d' % p, xo-2, xo+1.6, -yo-.4, yo+.4, z, z+4.6, slup, m, 1.5)
        klocek(n+'wneka%d' % p, xo-2.6, xo-1.9, -yo+5, yo-5, z+3, z+T-1, ciemny, m)
        for i, (w, g) in enumerate(((5.6, 2.2), (9, 1), (13.2, 1.3), (18, 1.3), (22.8, 1.3), (27.4, 1.6), (31, 1.8))): klocek(n+'lamela%d_%d' % (p, i), xo-2.2, xo+.3, -yo+6, yo-6, z+w, z+w+g, lam, m, .3)
        for s in (-1, 1): klocek(n+'szpros%d_%d' % (p, s), xo-2.2, xo-1.2, s*3-.6, s*3+.6, z+9, z+28, boki, m)
        for s in (-1, 1): klocek(n+'rama%d_%d' % (p, s), xo-2, xo-.2, *sorted((s*(yo-6.2), s*(yo-7.6))), z+3, z+T-1.5, boki, m)
    klocek(n+'nadproze', xo-2.4, xo+.8, -yo+4, yo-4, Z-4.4, Z-1, slup, m, .6)
for k, c in enumerate((0, 120, 240)):          # kratownice miedzy skrzyniami
    a0, a1 = c-60+HW, c+60-HW; n = 'Krata%d_' % k
    for p in range(P+1):
        z = min(p*T, Z-4.2)
        if p == P:                             # niebieska korona (kolor strony) jak na starej elektrowni
            for q0, q1 in ((a0, c-10), (c+10, a1)): luk(n+'korona%d' % q0, R-1.8, R+.5, q0, q1, Z-3, Z+.6, strona, 10, .6)
            luk(n+'drut_gora', R-.6, R+.4, a0, a1, Z-1.6, Z-.6, drut)
        else: luk(n+'obrecz%d' % p, R-(3 if p == P else 1.6), R+.6, a0, a1, z, z+4.4, obr, 20, .7)
        if p < P:
            for i in range(1, 5): luk(n+'poziom%d_%d' % (p, i), R-.75, R+.25, a0, a1, z+3.4+i*6.3, z+4.4+i*6.3, drut)
    for i in range(9):
        q = math.radians(a0+(a1-a0)*i/8); x, y = (R-.2)*math.cos(q), (R-.2)*math.sin(q); pret(n+'pion%d' % i, (x, y, 0), (x, y, Z-1), .55, drut, 6)
    for p in range(P+1):                       # niebieskie plytki przy rdzeniu na kazdym pietrze
        q = [math.radians(c+w) for w in (-34, 34)]; z = min(p*T+.5, Z-8)
        graniasto(n+'plytka%d' % p, [(8*math.cos(q[0]), 8*math.sin(q[0])), (14*math.cos(q[0]), 14*math.sin(q[0])), (14*math.cos(q[1]), 14*math.sin(q[1])), (8*math.cos(q[1]), 8*math.sin(q[1]))], z, z+2, strona)
pret('Rdzen', (0, 0, 0), (0, 0, Z-8), 5, ciemny, 12)
for k, (w, h) in enumerate(((0, 60 if P == 3 else 26), (120, 56 if P == 3 else 30), (240, 69 if P == 3 else 23.5))):
    x, y = 6.3*math.cos(math.radians(w)), 6.3*math.sin(math.radians(w)); pret('Maszt%d' % k, (x, y, Z-40), (x, y, Z+h), 1.35, maszt, 8)
    if P == 3:
        klocek('Maszt%d_koncowka' % k, x-1., x+1., y-1., y+1., Z+h-.4, Z+h+.4, lam); klocek('Maszt%d_opaska' % k, x-1.2, x+1.2, y-1.2, y+1.2, Z+h-13, Z+h-12.2, lam)
gotowe(SC, OUT, a[2] if len(a) > 2 else None)
