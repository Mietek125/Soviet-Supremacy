"""mapa_testowa.py <katalog misji>: stawia na pustej mapie 150x190 wszystkie budynki obcych w 6 pasach (od gory): gotowe, budowa 10%, 50%, 85%, uszkodzone, prawie zniszczone.
Pas ma dwa rzedy po 10 budynkow i dwie fabryki z rozbudowami po prawej. Pisze NEW_UNITS i SPECS (zloza pod kopalniami) oraz Main.src; potem skompilowac (owmcp compile_sail)."""
import sys, re
M = sys.argv[1]; p = M+'/map.txt'; t = open(p, encoding='latin1', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
STANY = [(1000, None), (150, .10), (500, .50), (850, .85), (500, None), (130, None)]
RZAD = [[1, 2, 5, 3, 4, 33, (17, 20, 20), (18, 21, 20), (19, 22, 23), (19, 24, 101)], [(19, 102, 21), 25, 26, 27, 28, 29, 30, 31, 32, 100]]      # numery z buildings.txt
KIER = [[3, 2, 3, 4, 3, 2, 3, 2, 3, 4], [3, 3, 2, 3, 4, 3, 3, 3, 3, 3]]
ROZB = {2: [((-3, 0), 1), ((-4, -4), 2), ((0, -3), 3), ((0, 4), 0), ((4, 0), 4)], 3: [((-3, -3), 2), ((3, 0), 4), ((0, -4), 3), ((-4, 0), 1), ((4, 4), 5)]}
FAB = [(2, [7, 8, 9, 97, 11]), (3, [12, 98, 99])]
TECH = {6: 120, 1: 100}
J = []; ZL = []; bohaterowie = []
def jedn(typ, x, y, d, stan):
    hp, bud = STANY[stan]; par = ''
    if isinstance(typ, tuple): typ, a, b = typ; par = ' PARAMS %d %d' % (a, b)
    akc = '18 T 2000 %d' % (2000*bud) if bud else '0 T 1 1'; wyp = ['        TURRET_WEAPON 4'] if typ in (31, 32, 100) and not bud else []
    J.append(['  UNIT %d BUILDING' % (len(J)+1), '    DEFINITION', '      POS %d %d %d' % (x, y, d), '      SIDE 1', '      NATION 1', '      HP %d' % hp, '      BUILDING', '        TYPE %d LEVEL 1 BASE 0%s' % (typ, par), '    END_OF_DEFINITION', '    GAME_STATE', '      ACTION '+akc]+(['      ACTION_PARAMS 0 0 0'] if bud else [])+['      MOVE %d %d %d 6 F' % (x, y, d), '      UNITMODE F %d %d' % (x, y), '      STATE 4 24', '      WEAPON_LOADING 0 0', '      ATTACK 0 %d F 0' % (d*6), '      PLAN 0 T', '      ANIM_STATES 0 0 0 0', '      MASHA_FLAG 0 DYING 0', '      SELECTION 0 0 0 0', '      DRAW %d %d 0' % (28*x-14*y, 18*y-20), '      FROM_TO_POS %d %d 0 %d %d 0' % (x, y, x, y), '      FROM_TO_XY 0 0 0 0', '      LAST_ACTION 0', '      BUILDING']+wyp+['    END_OF_GAME_STATE', ''])
    if typ in (28, 29): ZL.append((x, y, 1 if typ == 28 else 2))
for s in range(6):
    y0 = 18+30*s
    for r in (0, 1):
        for i, typ in enumerate(RZAD[r]): y = y0+13*r; jedn(typ, 9+10*i+y//2, y, KIER[r][i], s)
    for (d, l), kol in zip(FAB, (114, 134)):
        y = y0+6; x = kol+y//2; jedn(6, x, y, d, s)
        for typ, ((dx, dy), e) in zip(l, ROZB[d]): jedn(typ, x+dx, y+dy, e, s)
def sekcja(n, tresc):
    global t; w = re.compile(r'(?ms)^%s\r?\n.*?^END_OF_%s' % (n, n)); assert len(w.findall(t)) == 1, n; t = w.sub(lambda _: nl.join([n]+tresc+['END_OF_'+n]), t)
sekcja('NEW_UNITS', [l for j in J for l in j]); sekcja('SPECS', ['  PARAMS %d 9' % len(ZL)]+[l for x, y, k in ZL for l in ('    %d %d %d' % (x, y, k), '    '+' '.join('T'*10))])
open(p, 'w', encoding='latin1', newline='').write(t); print(len(J), 'budynkow', len(ZL), 'zloz')
open(M+'/Main.src', 'w', newline='\r\n').write('''// Mapa pokazowa budynkow obcych. Pasy od gory: gotowe, budowa 10%, 50% i 85%, uszkodzone, prawie zniszczone.
Export Ludzie;

Starting
var i, un;
begin
your_side := 1;
FogOff(true);
Ludzie := [];
for i := 1 to 10 do
    begin
    uc_side := 1;
    uc_nation := nation_american;
    PrepareHuman((i mod 2) + 1, class_engineer, 5);
    un := CreateHuman;
    PlaceUnitXY(un, 9 + 10 * (i - 1) + 12, 25, false);
    SetDir(un, 3);
    Ludzie := Ludzie ^ un;
    end;
CenterNowOnXY(42, 25);
End;
'''); open(M+'/texts.txt', 'w').write('') if False else None
