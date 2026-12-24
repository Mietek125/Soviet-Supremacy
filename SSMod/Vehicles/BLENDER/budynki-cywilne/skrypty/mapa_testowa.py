"""mapa_testowa.py <katalog misji> <numery budynkow>...: 5 pasow stanow (gotowe, budowa 25%, budowa 75%, uszkodzone, prawie zniszczone), w pasie kazdy budynek w 6 kierunkach. Potem skompilowac (owmcp compile_sail)."""
import sys, re
M, NR = sys.argv[1], [int(x) for x in sys.argv[2:]]; p = M+'/map.txt'; t = open(p, encoding='latin1', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'; STANY = [(1000, None), (250, .25), (750, .75), (500, None), (130, None)]; J = []
def jedn(typ, x, y, d, stan):
    hp, bud = STANY[stan]; akc = '18 T 2000 %d' % (2000*bud) if bud else '0 T 1 1'
    J.append(['  UNIT %d BUILDING' % (len(J)+1), '    DEFINITION', '      POS %d %d %d' % (x, y, d), '      SIDE 1', '      NATION 3', '      HP %d' % hp, '      BUILDING', '        TYPE %d LEVEL 1 BASE 0' % typ, '    END_OF_DEFINITION', '    GAME_STATE', '      ACTION '+akc]+(['      ACTION_PARAMS 0 0 0'] if bud else [])+['      MOVE %d %d %d 6 F' % (x, y, d), '      UNITMODE F %d %d' % (x, y), '      STATE 4 24', '      WEAPON_LOADING 0 0', '      ATTACK 0 %d F 0' % (d*6), '      PLAN 0 T', '      ANIM_STATES 0 0 0 0', '      MASHA_FLAG 0 DYING 0', '      SELECTION 0 0 0 0', '      DRAW %d %d 0' % (28*x-14*y, 18*y-20), '      FROM_TO_POS %d %d 0 %d %d 0' % (x, y, x, y), '      FROM_TO_XY 0 0 0 0', '      LAST_ACTION 0', '      BUILDING', '    END_OF_GAME_STATE', ''])
for s in range(5):
    for i, typ in enumerate(NR):
        for d in range(6): y = 20+(12*len(NR)+4)*s+12*i; jedn(typ, 12+12*d+y//2, y, d, s)
def sekcja(n, tresc):
    global t; w = re.compile(r'(?ms)^%s\r?\n.*?^END_OF_%s' % (n, n)); assert len(w.findall(t)) == 1, n; t = w.sub(lambda _: nl.join([n]+tresc+['END_OF_'+n]), t)
sekcja('NEW_UNITS', [l for j in J for l in j]); sekcja('SPECS', ['  PARAMS 0 9']); t = t.replace('MAP_GBI budynki_obcych.gbi', 'MAP_GBI budynki_cywilne.gbi'); open(p, 'w', encoding='latin1', newline='').write(t); print(len(J), 'budynkow')
open(M+'/Main.src', 'w', newline='\r\n').write('''// Mapa pokazowa budynkow cywilnych. Pasy od gory: gotowe, budowa 25% i 75%, uszkodzone, prawie zniszczone.
Export Ludzie;

Starting
var i, un;
begin
your_side := 1;
FogOff(true);
Ludzie := [];
for i := 1 to 6 do
    begin
    uc_side := 1;
    uc_nation := nation_russian;
    PrepareHuman((i mod 2) + 1, class_engineer, 5);
    un := CreateHuman;
    PlaceUnitXY(un, 10 + 12 * i, 13, false);
    SetDir(un, 3);
    Ludzie := Ludzie ^ un;
    end;
CenterNowOnXY(46, 20);
End;
''')
