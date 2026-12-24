"""Rosyjska rozbudowa fabryki na zaawansowane bronie (budynek 109). blender.exe -b --factory-startup --python zaaw_ru.py -- <katalog> [zapisz.blend]
Wlasny projekt w stylu rosyjskich dobudowek z gry: zebrowany kolnierz, odlewana kopula, w srodku swiecacy rdzen w szponach, po bokach cewki, z tylu lufa. Uklad kierunku 1: fabryka po prawej (+x), boki na +-y."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; OUT = a[0]; os.makedirs(OUT, exist_ok=True); SC = czysto(); random.seed(9); Tr = M.Translation
q = open(os.path.dirname(os.path.abspath(__file__))+'/lab_chemiczny.py', encoding='utf-8').read(); exec(q[q.index('def mat('):q.index('def arabska')])      # te same materialy i bryly co w laboratoriach
oliw = mat('oliwka', (84, 98, 68), .7, .22, 0, .03, .9, None, .55, .8, ((112, 80, 50), .55)); ciol = mat('oliwka_c', (66, 72, 50), .7, .25, 0, .03, .9, None, .6, .8, ((92, 72, 46), .56)); braz = mat('braz', (104, 92, 58), .55, .3, 0, .03, .5); zeb = mat('zebra', (84, 78, 48), .4, .3)
stal = mat('stal', (150, 156, 136), .3, .3, .3, .05, .2, None, .35); ciem = mat('ciemny', (16, 18, 14), .2); rdz = mat('rdzen', (120, 170, 255), .25, .3, 0, 1.1, .1, None, .3, .25); izo = mat('izolator', (150, 92, 58), .3, .4, 0, .06, .3)
def melon(n, prof, m, plat, amp, t=None, k=96):      # bryla obrotowa z wypuklymi platami i ostrymi szwami, jak kopuly rosyjskich dobudowek
    v = [(r*(1-amp+amp*abs(math.sin(plat*w/2))**.55)*math.cos(w), r*(1-amp+amp*abs(math.sin(plat*w/2))**.55)*math.sin(w), z) for r, z in prof for w in [2*math.pi*i/k for i in range(k)]]
    return gladko(siatka(n, v, [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(prof)-1) for i in range(k)], m, t))
# kolnierz z zebrami i kopula z otwartym srodkiem
tocz('stopa', [(32, 0), (33.5, 2), (33, 5), (30, 8), (27, 9)], ciol, None, 48)
for i in range(44): klocek('zeberko%d' % i, 30.6, 34.6, -.9, .9, .4, 6.4, zeb, obrot(i*360/44), .4)
melon('kopula', [(30, 6), (31.5, 12), (31, 18), (28.6, 25), (24.6, 31), (20, 35), (17.6, 36), (16, 34), (15.4, 28), (15, 20)], oliw, 10, .085)
tocz('dno', [(16, 20), (16, 21), (.5, 21)], ciem, None, 32)
tocz('ow_obrecz', [(16.4, 34.4), (19.6, 34.6), (20.2, 36.6), (19, 38.6), (16.8, 38.6), (16.2, 36.6)], strona, None, 40)
for i in range(20): klocek('nit%d' % i, 17.2, 19, -.7, .7, 38, 39.2, ciol, obrot(i*18), .3)
for i in range(10): w = obrot(i*36); rura('szew%d' % i, [w @ V(p) for p in ((29.6, 0, 7), (29.4, 0, 14), (28.6, 0, 19), (26.2, 0, 26), (22.4, 0, 32), (19.6, 0, 35))], 1.1, zeb, 6)
# rdzen: kula w pierscieniach, trzymana przez cztery szpony, u gory iglica
R0 = Tr((0, 0, 42)); tocz('trzon', [(9, 21), (7, 26), (5.4, 31), (6.4, 34), (3, 35)], stal, None, 20); tocz('kula', [(9.4*math.cos(t), 9.4*math.sin(t)) for t in np.linspace(-1.55, 1.55, 14)], rdz, R0, 28)
for i, k in enumerate((20, -24)): tocz('obrecz_k%d' % i, [(9.8, -1), (11, -1), (11, 1), (9.8, 1)], stal, R0 @ M.Rotation(math.radians(k), 4, 'X' if i else 'Y'), 32)
for i in range(4):
    w = obrot(45+i*90); rura('szpon%d' % i, [w @ V(p) for p in ((18, 0, 33), (20.5, 0, 42), (17.5, 0, 52), (10, 0, 58.5), (3, 0, 60.5))], 2.3, ciol, 10); rura('szpon_z%d' % i, [w @ V(p) for p in ((20.2, 0, 35), (22.7, 0, 42), (19.4, 0, 53.5), (11, 0, 60.4))], .8, stal, 6)
    klocek('szpon_s%d' % i, 15.6, 23.6, -3.4, 3.4, 32, 38.4, braz, w, 1.2); klocek('szpon_p%d' % i, 18.6, 22.8, -2.9, 2.9, 44, 47, zeb, w, .8)
tocz('glowica', [(4.6, 57), (5.8, 59.5), (5.2, 62.5), (3, 64), (2.4, 67), (3.2, 68), (3.2, 69.5), (1.2, 70.5), (.9, 76), (.3, 77)], stal, None, 18)
# boki: cewki na ciezkich stopach, kable do kopuly
for s in (-1, 1):
    t = Tr((0, s*43, 0)); melon('stopa_b%d' % s, [(13.5, 0), (14.4, 3), (13.6, 8), (10.6, 12.6), (6, 14.4), (.5, 15)], oliw, 7, .1, t, 56); tocz('stopa_o%d' % s, [(14.2, 0), (15.6, 0), (15.6, 2.4), (14.2, 3)], zeb, t, 32)
    for j in range(4): r = 7.2-j*.75; tocz('dysk%d_%d' % (s, j), [(3.4, 14+j*4.6), (r, 15+j*4.6), (r+.3, 16.6+j*4.6), (3.4, 17.8+j*4.6)], izo, t, 24)
    tocz('trzpien%d' % s, [(3, 12), (3, 33)], stal, t, 14); tocz('kulka%d' % s, [(4.7*math.cos(q_), 35.6+4.7*math.sin(q_)) for q_ in np.linspace(-1.5, 1.5, 9)], rdz, t, 20); tocz('ow_opaska%d' % s, [(11.4, 11.4), (12.6, 10.4), (9.6, 13.8), (8.6, 14.2)], strona, t, 28)
    klocek('lacze%d' % s, -8, 8, *sorted((s*26, s*37)), 0, 9, ciol, None, 2); [klocek('lacze_z%d_%d' % (s, j), -9, 9, *sorted((s*(29+j*3), s*(30.4+j*3))), 0, 10, zeb, None, .5) for j in range(3)]
    for j, x in enumerate((-6, 6)): rura('kabel%d_%d' % (s, j), [(x*.6, s*47, 13), (x*1.7, s*50, 24), (x*1.9, s*40, 38), (x*1.6, s*28, 37), (x, s*19, 33)], 1.9, braz, 10); [tocz('kab_o%d_%d_%d' % (s, j, m_), [(2, -1), (2.7, -1), (2.7, 1), (2, 1)], zeb, Tr(p) @ M.Rotation(math.radians(r_), 4, 'X'), 12) for m_, (p, r_) in enumerate((((x*1.72, s*45, 33.5), s*55), ((x*1.72, s*33.5, 37.6), 90)))]
# strona fabryki: karbowany tunel; tyl: krotka gruba lufa w jarzmie
X = M(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))      # os bryly = +x
for i in range(5): x = 25+i*3.7; tocz('tunel%d' % i, [(12.6, 0), (14, 1), (14, 2.8), (12.6, 3.7)], (ciol, oliw)[i % 2], Tr((x, 0, 11)) @ X, 28)
tocz('tunel_kolnierz', [(11.6, 0), (15, 0), (15, 2.6), (11.6, 2.6)], braz, Tr((43, 0, 11)) @ X, 28); tocz('tunel_c', [(12.4, 0), (12.4, .4)], ciem, Tr((44, 0, 11)) @ X, 28)
Y = Tr((-26, 0, 17)) @ M.Rotation(math.radians(-90-9), 4, 'Y')      # lufa lekko uniesiona, w strone -x
tocz('jarzmo', [(11, -4), (11.6, 0), (10.6, 4), (8, 7)], ciol, Y, 28); tocz('lufa', [(6.6, 4), (6.6, 12), (5.4, 13), (5.4, 26), (7.4, 26.6), (7.4, 33), (5.2, 33)], stal, Y, 24); tocz('lufa_c', [(4.4, 33.1), (4.4, 33.4)], ciem, Y, 20); [tocz('lufa_o%d' % i, [(6.8, z), (7.9, z), (7.9, z+1.8), (6.8, z+1.8)], braz, Y, 24) for i, z in enumerate((6, 10))]; tocz('ow_lufa', [(5.5, 18), (6.3, 18), (6.3, 21), (5.5, 21)], strona, Y, 24)
[klocek('lufa_s%d' % s, -46, -30, *sorted((s*5, s*8)), 0, 15, ciol, None, 1) for s in (-1, 1)]; klocek('lufa_p', -47, -28, -9, 9, 0, 4, zeb, None, 1)
# latki pancerza, luki techniczne
for i, (w, z, r) in enumerate(((198, 20, 29.2), (162, 21, 29), (234, 17, 30), (126, 18, 29.8), (306, 19, 29.6), (54, 18, 29.8))): klocek('latka%d' % i, -1.4, 1.4, -4.4, 4.4, -4.6, 4.6, (braz, ciol)[i % 2], obrot(w) @ Tr((r, 0, z)) @ M.Rotation(math.radians(-14), 4, 'Y'), .9)
bpy.context.view_layer.update()
for o in SC.objects:
    if o.type == 'MESH': o.matrix_world = obrot(60) @ M.Scale(.93, 4) @ o.matrix_world
gotowe(SC, OUT, a[1] if len(a) > 1 else None)
