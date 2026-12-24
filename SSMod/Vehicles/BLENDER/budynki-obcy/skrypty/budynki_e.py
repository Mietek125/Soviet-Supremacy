"""budynki_e.py -- <budynek> <katalog> [zapisz.blend]: budynki obcej rasy w stylu E. Wejscie (heksy ENTRANCES) i strona fabryki w dobudowkach to +x."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from czesci import *
def magazyn():
    for n, s, x0, x1 in (('przod', 1, -88, -48), ('tyl', -1, 66, 28)):
        L = [YZ(x0+s*q, sklep(40*k, 63*k, .7)) for q, k in ((0, .62), (4, .82), (9, .94), (15, 1))]+[YZ(x1, sklep(40, 63, .7))]; loft(n, L, m['g1'], True)
        for q in (16, 27, 37): a, b = sorted((x0+s*q, x0+s*(q+2.4))); pas_skl(n+'_ob', a, b, 40, 63, 0, 1, -1, 2.6, m['jas'], .7, 28)
        a, b = sorted((x0+s*19.6, x0+s*21)); pas_skl(n+'_sw', a, b, 40, 63, 0, 1, -1, .9, m['sw'], .7, 28); a, b = sorted((x0+s*22, x0+s*26.4)); pas_skl('ow_'+n, a, b, 40, 63, .3, .7, 0, 1.8, m['strona'], .7, 14); brama_pola(n+'_br', x0+s*2, -s, 17, 31, m['sw2'], m['sw']) if s > 0 else wejscie(x0+s*2+1, 13, 28)
    G('plyta', [(-52, -42), (32, -42), (32, 42), (-52, 42)], 0, 8, m['g3'], 1.4)
    for i in range(4):
        x = -38+i*18.6
        for t in (-1, 1): zbiornik(x, t*27, 7.6, 8, 50, m['sw_b'], i); elipsa('ow_zb', (x, t*27, 47), (4.6, 4.6, 5.4), m['strona'], 16, 6, 0)
        elipsa('jajo', (x, 0, 12), (7.6, 9, (18, 24, 16, 21)[i]), m['g2'] if i % 2 else m['stal']); elipsa('jajo_s', (x, 0, 12+(18, 24, 16, 21)[i]-1.2), (3.6, 4.4, 2.4), m['sw'])
    for x in (-29, -10, 9): zebro_obr('szpon', x, 46, 69, 4.6, m['g2'], 0, 1, .8, 25)
    P('rdzen', (-52, 0, 67), (32, 0, 67), 2.4, m['sw'], 12); [elipsa('wezel', (x, 0, 68), (4, 4.4, 4.4), m['jas'], 16, 8) for x in (-29, -10, 9)]

def fabryka():
    w, h, e = 47, 76, .74; X = [-32, -10, 12, 34, 56]
    loft('hala', [YZ(-32, sklep(w-2, h-2, e)), YZ(8, sklep(w-2, h-2, e))], m['ciem'])
    for i in range(4):
        a, b = X[i]+2, X[i+1]-2
        for t0, t1, mm in ((0, .17, m['g1']), (.17, .20, m['jas']), (.205, .40, m['szk']), (.60, .795, m['szk']), (.80, .83, m['jas']), (.83, 1, m['g1']), (.40, .60, m['g2'])): pas_skl('pole', a, b, w, h, t0, t1, -2, 0 if mm != m['szk'] else -.6, mm, e, 8)
        for t0, t1 in ((.215, .30), (.61, .67)): pas_skl('odbl', a+3, a+9, w, h, t0, t1, -1, 0, m['szj'], e, 4)
        for q in (.27, .335, .665, .73): pas_skl('szpros', a, b, w, h, q-.004, q+.004, -1, .4, m['jas'], e, 1)
        for t in (-1, 1): elipsa('ok', ((a+b)/2, t*46, 16), (6, 3.4, 5), m['sw'])
    for i, x in enumerate(X):      # obrecze jak szpony, z kolorem strony na barkach
        zebro_obr('szpon', x, w+5, h+4, 6.4, m['g2'], 0, 1, e, 27); pas_skl('zeb_s', x+4.4, x+5.6, w, h, 0, 1, -1, .8, m['sw'], e, 26) if i < 4 else None
        for a, b in ((.22, .34), (.66, .78)): rura('ow_z', [(x, (w+6.4)*sg(math.cos(pi*q), e), (h+5.6)*abs(math.sin(pi*q))**e) for q in np.linspace(a, b, 6)], [2.4, 3.4, 3.7, 3.7, 3.4, 2.2], m['strona'], 10)
        for t in (-1, 1): elipsa('stopa', (x, t*(w+5), 0), (8, 9, 7), m['stal'], 16, 6, 0)
    rdzen(-34, 58, 88, 4.4, m['sw'], m['jas']); [elipsa('wsp', (x, 0, 78), (4.6, 7, 6), m['g2'], 16, 8) for x in X]
    loft('czolo', [YZ(-32-q, sklep(w*k, h*k, e)) for q, k in ((0, .95), (4, .9), (8, .76))], m['g3'], True); wyjazd(10, 60, 33, 54, w, h, e); [elipsa('okulus', (59, y, 65), (3, 4, 2.6), m['szj'], 16, 10) for y in (-13, 0, 13)]
    loft('sluza', [YZ(x, sklep(28*k, 46*k, .7)) for x, k in ((-82, .92), (-76, 1), (-30, 1))], m['g1'], True); [pas_skl('sl_ob', x, x+3, 28, 46, 0, 1, -1, 2.6, m['jas'], .7, 28) for x in (-75, -62, -50)]; pas_skl('sl_sw', -58, -56.6, 28, 46, 0, 1, -1, .9, m['sw'], .7, 28); pas_skl('ow_sl', -71, -63, 28, 46, .3, .7, 0, 1.9, m['strona'], .7, 14); tylna_sciana(-82, 28*.92, 46*.92, .7)
    for t in (-1, 1): zbiornik(-45, t*12, 6.2, 44, 68, m['sw_b'], 1)
    zbiornik(23, -78, 10, 0, 30, m['sw_b'], 1); rura('przyb_r', [(23, -72, 6), (23, -62, 11), (23, -46, 12)], 4, m['stal'], 12)

def baza():
    B('plyta', -72, 56, -17, 17, 0, 4, m['g3'], 1.4); [B('pl_s', -70, 54, t*14.4, t*15.6, 3.6, 4.6, m['sw']) for t in (-1, 1)]
    loft('kapsula', [YZ(x, sklep(15*k, 34*k, .95)) for x, k in ((-62, .3), (-59, .6), (-52, .86), (-42, 1), (18, 1), (26, .94))], m['szk'], True); [pas_skl('kaps_o', x, x+3, 15, 34, 0, 1, -1, 1.8, m['g2'], .95, 20) for x in (-42, -24, -6, 12)]; [pas_skl('kaps_s', x, x+1.4, 15, 34, 0, 1, -1, .9, m['sw'], .95, 20) for x in (-37, -19, -1)]
    pas_skl('kaps_g', -40, 18, 15, 34, .42, .58, -1, 1, m['g1'], .95, 8); [pas_skl('odbl', x, x+5, 15, 34, .2, .34, -1, .6, m['szj'], .95, 4) for x in (-33, -15, 3)]
    for x, w, h, r, b in ((-54, 33, 72, 4.6, 1), (-30, 27, 55, 3.4, 0), (-8, 27, 55, 3.4, 0), (30, 33, 74, 4.8, 1)):
        zebro_obr('szpon', x, w, h, r, m['g2'], 0, 1, .74, 27); [elipsa('stopa', (x, t*w, 0), (6, 7, 5), m['stal'], 16, 6, 0) for t in (-1, 1)]
        if b: barki(x, w, h, .74, 3.6, ((.30, .70),), .6, .8)
    P('rdzen', (-54, 0, 71), (30, 0, 73), 1.6, m['sw'], 10); [P('rd_w', (x, 0, 54), (x, 0, 72), 1.4, m['jas'], 8) for x in (-30, -8)]
    loft('sluza', [YZ(x, sklep(21*k, 40*k, .72)) for x, k in ((26, .92), (31, 1), (50, 1), (55, .9))], m['g1'], True); pas_skl('sl_s', 42, 43.4, 21, 40, 0, 1, -1, .9, m['sw'], .72, 24); pas_skl('sl_o', 37, 40, 21, 40, 0, 1, -1, 2, m['jas'], .72, 24); wejscie(52, 11, 24)
    for t in (-1, 1): zbiornik(40, t*27, 5.6, 0, 34, m['sw_b'], 1)

def warsztat():
    for i, (x0, x1, w, h) in enumerate(((-66, -46, 31, 54), (-44, -24, 34, 60), (-20, 6, 41, 70), (10, 34, 41, 70))): szklany_dach(x0, x1, w, h, .8, wneka=i < 3)
    for x, w, h, r in ((-67, 32, 55, 4.6), (-45, 34, 59, 4.6), (-22, 41, 70, 5.4), (8, 43, 72, 5.4)): zebro_obr('szpon', x, w+3, h+3, r, m['g2'], 0, 1, .8, 27); barki(x, w, h, .8, 3.4, ((.24, .35), (.65, .76)), 4, 3.4); [elipsa('stopa', (x, t*(w+3), 0), (6, 7, 5), m['stal'], 16, 6, 0) for t in (-1, 1)]
    zebro_obr('dzwig', 38, 62, 80, 6.4, m['g2'], 0, 1, .74, 33); barki(38, 62, 80, .74, 4.4, ((.40, .60),), .4, .6); [elipsa('stopa', (38, t*62, 0), (9, 9, 7), m['stal'], 16, 6, 0) for t in (-1, 1)]; [P('dz_lina', (38, y, 76), (38, y, 62), .8, m['sw'], 6) for y in (-12, 12)]
    czolo(-66, -1, 31, 54, .8, 6); tylna_sciana(-70, 27, 46, .8, 22, 8); wyjazd(8, 43, 31, 51, 41, 70, .8); [elipsa('okulus', (42, y, 60.5), (3, 3.6, 2.2), m['szj'], 16, 10) for y in (-11, 0, 11)]
    for x, y, h, i in ((-4, 58, 32, 0), (16, 62, 28, 1), (0, -58, 30, 1), (20, -60, 34, 0)): zbiornik(x, y, 8.4, 0, h, m['sw_b'], i)
    for t in (-1, 1): wezyk('rura', [(-4, t*58, 10), (-2, t*50, 14), (0, t*42, 14)], 2.6, m['stal'])

def zbrojownia():
    podstawa(52, 4); walec('mur', 0, 0, 33, 4, 26, m['g1'], 40, 31); pierscien('mur_s', 0, 0, 31, 33, 20, 21.4, m['sw']); kopula('dach', 0, 0, 25, 32, 34, m['szk'], 36); pierscien('mur_o', 0, 0, 30, 34, 25, 28, m['jas'])
    kopula('szczyt', 0, 0, 52, 14, 14, m['g2']); torus('szcz_o', 0, 0, 54, 15, 2.2, m['strona']); bpy.data.objects['szcz_o'].name = 'ow_szczyt'; kopula('szcz_s', 0, 0, 63, 5, 6, m['sw'])
    for k in range(30, 390, 60): szpon_r(0, 0, k, [(48, 0), (48, 16), (42, 38), (28, 56), (12, 63)], [5, 5, 4.4, 3.4, 1.4], None, (1.7, 2.7)); c, s = W_(k); elipsa('stopa', (48*c, 48*s, 0), (7, 7, 6), m['stal'], 16, 6, 0)
    for k in (60, 120, 180, 240, 300):      # pojemniki z bronia: kokony ze swiecaca szczelina i wystajacymi lufami
        c, s = W_(k); x, y = 46*c, 46*s; elipsa('kokon', (x, y, 4), (10, 10, 20), m['g1'], 20, 10, 0); torus('kok_o', x, y, 12, 9.8, 1.2, m['sw']); kopula('kok_g', x, y, 19, 6.4, 7, m['jas'], 20)
        for d in (-3, 3): P('lufa', (x-s*d+c*3, y+c*d+s*3, 14), (x-s*d+c*12, y+c*d+s*12, 30), 1.6, m['stal'], 8); elipsa('lufa_s', (x-s*d+c*12, y+c*d+s*12, 30), (1.9, 1.9, 1.9), m['sw'], 10, 6)
    loft('wejscie_t', [YZ(26, sklep(15, 30, .75)), YZ(41, sklep(15, 30, .75))], m['g1'], True); wejscie(41, 11, 24, 7, 4.4)

def koszary():
    podstawa(44, 5); walec('trzon', 0, 0, 34, 5, 60, m['g1'], 6*6, 30)
    for k in range(30, 390, 60):
        c, s = W_(k)
        if k != 330 or True:
            x, y = 42*c, 42*s
            if k % 360 not in (999,): elipsa('kapsula', (x, y, 26), (15, 15, 27), m['g2'] if k % 120 else m['g1'], 24, 14, -.96); torus('kap_o', x, y, 26, 14.8, 1.8, m['jas']); torus('kap_s', x, y, 31, 14.8, 1, m['sw']); kopula('kap_g', x, y, 45, 9.4, 11, m['szj'], 20)
            for d in (-26, 0, 26): c2, s2 = W_(k+d); elipsa('kap_ok', (x+14*c2, y+14*s2, 16), (3, 3, 5), m['sw'], 12, 8)
    for k in range(0, 360, 60): szpon_r(0, 0, k, [(47, 0), (46, 20), (42, 44), (33, 62), (22, 69)], [5, 4.6, 4, 3.4, 2], None, (1.8, 2.8)); c, s = W_(k); elipsa('stopa', (47*c, 47*s, 0), (6, 6, 6), m['stal'], 16, 6, 0)
    pierscien('wieniec', 0, 0, 20, 31, 58, 66, m['g2']); pierscien('ow_wieniec', 0, 0, 24, 29, 65.6, 67.6, m['strona']); pierscien('wien_s', 0, 0, 20.4, 22, 65.6, 67, m['sw']); kopula('swietlik', 0, 0, 62, 20, 13, m['szk'], 30); [wezyk('sw_z', [(20*a, 20*b, 62), (15*a, 15*b, 71), (0, 0, 75.6)], 1, m['jas']) for a, b in map(W_, range(0, 360, 60))]
    loft('wejscie_t', [YZ(30, sklep(12, 28, .75)), YZ(48, sklep(14, 30, .75))], m['g1'], True); wejscie(48, 10.5, 24, 6, 5.4, 8)

def lab_hala(w, h, X, e=.74, szklo=None, r=5., bark=((.22, .34), (.66, .78)), barwa='sw', pomin=()):      # wspolny kadlub laboratoriow: hala z obreczami-szponami i dwiema bramami
    for i in range(len(X)-1):
        if i not in pomin: szklany_dach(X[i]+2, X[i+1]-2, w, h, e, szklo)
    for i, x in enumerate(X):
        zebro_obr('szpon', x, w+4, h+4, r, m['g2'], 0, 1, e, 27); barki(x, w, h, e, r*.62, bark, 5, 4.6); pas_skl('zeb_s', x+r*.7, x+r*.7+1.2, w, h, 0, 1, -1, .8, m[barwa], e, 26) if i < len(X)-1 else None
        for t in (-1, 1): elipsa('stopa', (x, t*(w+4), 0), (6.4, 7, 5.6), m['stal'], 16, 6, 0)
    czolo(X[0], -1, w, h, e, 8); czolo(X[-1], 1, w, h, e, 8); wejscie(X[-1]+6, 11.5, 25, 7); loft('ryzalit', [YZ(X[0]-q, sklep(w*.5*k, h*.6*k, .8)) for q, k in ((4, 1.1), (9, 1.04), (11, .92))], m['stal'], True); [B('ryz_s', X[0]-11.8, X[0]-10, y-1.3, y+1.3, 5, h*(.44-abs(y)*.008), m[barwa] if y == 0 else m['szj'], .4) for y in (-9, 0, 9)]

def lab_podstawowe():
    lab_hala(32, 40, (-52, -26, 0, 26, 50), .8, None, 4.2, ((.25, .36), (.64, .75)))
    for t in (-1, 1): wezyk('luk', [(-58, t*22, 0), (-50, t*16, 38), (-20, t*4, 54), (0, 0, 56), (20, t*4, 54), (50, t*16, 38), (56, t*22, 0)], 2.6, m['jas'])
    elipsa('wezel', (0, 0, 55), (9, 9, 7), m['g2'], 20, 10); kopula('wez_s', 0, 0, 58, 5, 6, m['sw']); torus('ow_wezel', 0, 0, 55, 9.4, 1.8, m['strona'])

def lab_broni():
    for x0, x1, w, h in ((-56, -20, 33, 52), (-18, 18, 34, 62), (20, 54, 35, 72)):
        szklany_dach(x0, x1, w, h, .62)
        for x in (x0+1, x1-1): zebro_obr('szpon', x, w+3, h+3, 4.4, m['g2'], 0, 1, .62, 27); [elipsa('stopa', (x, t*(w+3), 0), (6, 7, 5), m['stal'], 16, 6, 0) for t in (-1, 1)]
        barki(x0+1, w, h, .62, 3.4, ((.20, .31), (.69, .80)), 4, 3.6); pas_skl('zeb_s', x0+5, x0+6.2, w, h, 0, 1, -1, .8, m['sw'], .62, 26)
    czolo(-56, -1, 33, 52, .62, 8); czolo(54, 1, 35, 72, .62, 8); wejscie(60, 12, 26, 6); elipsa('ok_s', (-64.4, 0, 28), (2, 8, 5), m['sw'], 16, 8)
    for t in (-1, 1):      # dwie lufy energetyczne na dachu
        P('lufa_l', (40, t*10, 84), (-34, t*10, 74), 5, m['g2'], 16); P('lufa', (-34, t*10, 74), (-62, t*10, 70.2), 3.2, m['jas'], 14); elipsa('wylot', (-62.6, t*10, 70), (2.4, 3.4, 3.4), m['sw'], 14, 8)
        for x in (-40, -46, -52): f = lambda q: 74+(q+34)*.135; rura('lufa_o', [(x, t*10+5*math.cos(q), f(x)+5*math.sin(q)) for q in np.linspace(0, 2*pi, 15)], 1.3, m['sw'], 8)
        for x, z in ((-22, 62), (30, 78)): elipsa('loze', (x, t*10, z), (6, 7, 11), m['stal'], 16, 8)
    elipsa('zamek', (42, 0, 86), (12, 18, 9), m['g1'], 24, 10); torus('ow_zamek', 42, 0, 88, 9, 2, m['strona']); kopula('zam_s', 42, 0, 92, 6, 6, m['sw'])

def lab_syberytowe():
    lab_hala(36, 62, (-54, -18, 18, 50), .74, None, 5.4, barwa='syb')
    for x in (-36, 0, 34):      # krysztaly syberytu wyrastaja przez dach
        elipsa('gniazdo', (x, 0, 61), (12, 13, 6), m['g3'], 20, 8); torus('gn_o', x, 0, 64, 12, 2, m['jas'])
        for dx, dy, h, r, a, b in ((0, 0, 24, 5.4, 0, 0), (-5, 4, 16, 3.6, -.35, .3), (5, -4, 17, 3.6, .35, -.3), (2, 6, 13, 3, .1, .5), (-2, -6, 13, 3, -.1, -.5)): krysztal(x+dx, dy, 62, h, r, (a, b))
        for t in (-1, 1): elipsa('okno', (x, t*37, 18), (6, 3, 5), m['syb'])

def lab_opto():
    lab_hala(34, 56, (-62, -30, 2, 34, 50), .7, None, 4.8, pomin=(3,)); loft('hala', [YZ(34, sklep(34, 56, .7)), YZ(50, sklep(34, 56, .7))], m['g1'], True)
    for i, x in enumerate((-46, -14, 18)):      # soczewki na przegubach, kazda pod innym katem
        elipsa('przegub', (x, 0, 56), (9, 9, 9), m['g2'], 20, 10); a = math.radians((40, 62, 40)[i]); d = V((-math.cos(a), 0, math.sin(a))); c = V((x, 0, 66)); q = d.to_track_quat('Z', 'Y').to_matrix(); R_ = 12
        kr = lambda r, z, n=24: [tuple(c+q @ V((r*math.cos(2*pi*i/n), r*math.sin(2*pi*i/n), z))) for i in range(n+1)]
        loft('socz_t', [kr(r, z)[:-1] for r, z in ((3, -9), (9, -5), (R_, 0))], m['g1'], True); loft('soczewka', [kr(r, z)[:-1] for r, z in ((R_-.6, 0), (9, 2.6), (5, 4), (.4, 4.6))], m['szj'], True); rura('socz_o', kr(R_, 0), 2.2, m['strona'] if i == 1 else m['jas'], 10); rura('socz_s', kr(R_-3.4, 2.4), .9, m['sw'], 8)
        if i == 1: bpy.data.objects['socz_o' if 'socz_o.001' not in bpy.data.objects else 'socz_o.001'].name = 'ow_soczewka'
    P('emiter', (42, 0, 54), (42, 0, 76), 2.4, m['jas'], 12); [torus('em_o', 42, 0, z, 6, 1.2, m['sw']) for z in (62, 68, 74)]; kopula('em_g', 42, 0, 76, 4, 5, m['sw'])

def lab_komputerowe():
    w, h, e = 33, 60, .5
    loft('hala', [YZ(-52, sklep(w-9, h, e)), YZ(50, sklep(w-9, h, e))], m['g3']); [B('grzb', -50, 48, y-3, y+3, h-.4, h+2, m['g2'], .8) for y in (-14, 14)]; P('rdzen', (-50, 0, h+4), (48, 0, h+4), 3.6, m['sw'], 14)
    for t in (-1, 1):      # szafy z pasami diod po bokach
        for i in range(8):
            x = -47+i*13.4
            if abs(x+2) < 8 : pass
            B('szafa', x-5, x+5, t*23, t*33, 0, 50, (m['g1'], m['g2'])[i % 2], 1.4); [B('dioda', x-3.6, x+(3.6 if (i*3+j) % 4 else -.4), t*32.8, t*33.8, 8+j*6, 9.8+j*6, m['sw_b'] if (i+j) % 5 else m['sw']) for j in range(7)]; B('szafa_g', x-3, x+3, t*25, t*31, 49.6, 51, m['sw_b'], .3)
    for x in (-56, 0, 54):      # trzy wysokie ramy jak w oryginale
        zebro_obr('szpon', x, 40, 76, 7, m['g2'], 0, 1, .6, 27); barki(x, 40, 76, .6, 5, ((.42, .58),), .6, .8); pas_skl('rama', x-3, x+3, 33, 66, 0, 1, -2, 2, m['g1'], .5, 26); [pas_skl('rama_s', x+q, x+q+1.2, 33, 66, 0, 1, -1, 2.6, m['sw_b'], .5, 26) for q in (-1.8, .8)]; [elipsa('stopa', (x, t*40, 0), (8.6, 8, 7), m['stal'], 16, 6, 0) for t in (-1, 1)]
    loft('front', [YZ(x, sklep(28*k, 58*k, .5)) for x, k in ((-52, 1), (-61, .97), (-64, .86))], m['g1'], True); [B('fr_s', -65, -63.6, y-1, y+1, 8, 44-abs(y)*.5, m['sw_b']) for y in (-16, -8, 0, 8, 16)]; loft('tyl', [YZ(x, sklep(28*k, 58*k, .5)) for x, k in ((50, 1), (59, .97), (62, .86))], m['g1'], True); wejscie(59, 12, 26, 7)

def lab_biologiczne():
    w, h, e = 38, 78, .9
    X = (-52, -26, 0, 26, 50); lab_hala(w, h, X, e, m['ziel'], 5.2, ((.28, .37), (.63, .72)), 'syb')
    for i in range(4):      # wyhodowane pedy przebijaja szklarnie
        x = -39+i*26
        for t, dx, z in ((-1, 0, 1.), (1, 4, .8)): wezyk('ped', [(x+dx, t*8, h-4), (x+dx+3, t*13, h+6*z), (x+dx-2, t*20, h+9*z), (x+dx-5, t*25, h+2*z)], [2.4]*10+[1.4]*6, m['ziel']); elipsa('pak', (x+dx-5, t*26, h+1), (4, 4, 5), m['syb'], 14, 8)
        for t in (-1, 1): elipsa('kokon', (x, t*41, 0), (8, 8, 26), m['szj'], 20, 10, 0); torus('kok_o', x, t*41, 9, 7.8, 1.4, m['syb'])
    P('rdzen', (-54, 0, h+3), (52, 0, h+3), 2.6, m['syb'], 12)

def lab_chemiczne():
    podl = B('plyta', -60, 58, -36, 36, 0, 6, m['g3'], 1.6); [B('pl_s', -58, 56, t*33, t*34.4, 5.6, 6.8, m['sw']) for t in (-1, 1)]
    for x, r, mm, z in ((-36, 20, m['zol'], 30), (4, 23, m['sw_b'], 34)):      # kuliste reaktory w szponach
        walec('reak_p', x, 0, r*.8, 6, 14, m['stal'], 30, r*.65); elipsa('reaktor', (x, 0, z), (r, r, r), m['szk'], 32, 18); torus('reak_o', x, 0, z, r+.4, 2.2, m['jas']); torus('ciecz', x, 0, z+5, r-.2, 2, mm); torus('ciecz2', x, 0, z-6, r-.6, 1.6, mm); kopula('reak_g', x, 0, z+r-3, 8, 7, m['g2'], 20); torus('ow_reak', x, 0, z+r-1, 8, 2, m['strona']); kopula('reak_s', x, 0, z+r+3, 4, 4, mm, 16)
        for k in (45, 135, 225, 315): szpon_r(x, 0, k, [(r+7, 0), (r+7, z*.7), (r+2, z+r*.6), (r*.4, z+r+2)], [4.4, 4.2, 3.4, 1.4], None, (1.2, 1.9))
    wezyk('rura', [(-36, 0, 58), (-26, 0, 70), (-8, 0, 72), (4, 0, 62)], 3, m['stal'])
    loft('blok', [YZ(x, sklep(30*k, 54*k, .7)) for x, k in ((32, .92), (36, 1), (54, 1), (59, .88))], m['g1'], True); zebro_obr('szpon', 44, 33, 57, 5, m['g2'], 0, 1, .7, 27); barki(44, 30, 54, .7, 3.4, ((.22, .34), (.66, .78)), 4, 3.6); wejscie(56, 11.5, 25, 7, 6.4)
    for t in (-1, 1): walec('komin', 44, t*14, 5, 50, 74, m['stal'], 18, 3.6); torus('kom_o', 44, t*14, 73, 4, 1.4, m['jas']); walec('kom_s', 44, t*14, 2.8, 73, 74.4, m['zol'], 16); wezyk('rura_b', [(4, t*23, 30), (18, t*30, 20), (34, t*28, 20)], 2.6, m['stal']); zbiornik(-16, t*29, 6, 6, 32, m['sw_b'] if t > 0 else m['zol'], 1)

def dob_baza(sz=58, gl=26):      # wspolna plyta dobudowki, dluga w poprzek; +x = fabryka
    G('plyta', [(-gl*.55, -sz), (gl*.75, -sz), (gl, -sz*.6), (gl, sz*.6), (gl*.75, sz), (-gl*.55, sz), (-gl, sz*.5), (-gl, -sz*.5)], 0, 5, m['g3'], 1.4); lacznik(18, 42)

def rozb_gasienice():
    dob_baza(); walec('wieza', 0, 0, 27, 5, 34, m['g1'], 36, 21); pierscien('wieza_o', 0, 0, 13, 22, 33, 38, m['g2']); pierscien('ow_wieza', 0, 0, 16, 20.4, 37.6, 40, m['strona']); pierscien('wieza_s', 0, 0, 13, 14.6, 37.6, 39, m['sw']); kopula('wieza_g', 0, 0, 33, 12.6, 6, m['sw2'], 24)
    for t in (-1, 1):      # na skrzydlach petla gasienicy na rolkach
        for y in (30, 50): walec_x = [(-9, t*y, 20), (9, t*y, 20)]; P('rolka', *walec_x, 8.4, m['stal'], 20); P('rolka_s', (-9.8, t*y, 20), (9.8, t*y, 20), 3, m['sw_b'], 14)
        for i in range(22):
            q = i/22*(40+2*pi*11); L = 20
            if q < L: y, z, a = 30+q, 31, 0
            elif q < L+pi*11: b = (q-L)/11; y, z, a = 50+11*math.sin(b), 20+11*math.cos(b), b
            elif q < 2*L+pi*11: y, z, a = 50-(q-L-pi*11), 9, pi
            else: b = (q-2*L-pi*11)/11; y, z, a = 30-11*math.sin(b), 20-11*math.cos(b), pi+b
            o = klocek('ogniwo', -11, 11, -1.9, 1.9, -1.4, 1.4, m['jas'] if i % 2 else m['g2'], OB @ M.Translation((0, t*y, z)) @ M.Rotation(-a*t, 4, 'X'), .5)
        for k in (-20, 200): pass
        zebro = [(x, t*62, 0) for x in (-8, 8)]; [szpon_r(x, 0, 90*t, [(62, 0), (64, 18), (58, 34), (46, 40)], [4, 4, 3.2, 1.2], None, (1.4, 2.4)) for x in (-14, 14)]
    for k in (120, 180, 240): szpon_r(0, 0, k, [(33, 0), (31, 16), (24, 32), (18, 40)], [5, 4.4, 3.4, 1.6])

def rozb_dziala():
    dob_baza(60); loft('grzbiet', [[(x, y, z*zz) for x, z in ((-20, 5), (-15, 30), (-4, 40), (8, 38), (16, 5))] for y, zz in ((-62, .35), (-50, .72), (-20, 1), (20, 1), (50, .72), (62, .35))], m['g1'], False, 1.6)
    for y in (-44, -31, -18, 18, 31, 44):      # stojak z gotowymi lufami
        z = 38*(1-max(0, abs(y)-20)/110); P('lufa', (4, y, z-6), (-14, y, z+15), 2.7, m['jas'], 14); elipsa('lufa_s', (-14, y, z+15), (2.7, 2.7, 2.7), m['sw'], 12, 6); [P('lufa_o', (4-18*q, y, z-6+21*q), (4-18*q-1.6, y, z-6+21*q+1.9), 3.7, m['g2'], 14) for q in (.5, .72)]
    for y in (-52, -25, 25, 52): z = 42*(1-max(0, abs(y)-20)/100); rura('ow_pas' if abs(y) < 30 else 'pas', gladko([(-22, y, 2), (-17, y, z*.74), (-5, y, z), (9, y, z*.94), (18, y, 3)], 4), [3.4]*17, m['strona'] if abs(y) < 30 else m['g2'], 10)
    for t in (-1, 1): P('dzialo', (6, t*7, 34), (-34, t*7, 26), 6, m['g2'], 18); P('dzialo_l', (-34, t*7, 26), (-46, t*7, 23.6), 4, m['jas'], 16); elipsa('dzialo_s', (-46.4, t*7, 23.5), (1.6, 3.1, 3.1), m['sw'], 14, 8); [rura('dz_o', [(x, t*7+6.6*math.cos(q), 33+x*.2+6.6*math.sin(q)) for q in np.linspace(0, 2*pi, 17)], 1, m['sw'], 8) for x in (-20, -26)]
    elipsa('zamek', (6, 0, 38), (13, 17, 13), m['g1'], 24, 12); kopula('zamek_s', 6, 0, 48, 6, 6, m['sw']); torus('ow_zamek', 6, 0, 46, 10, 2, m['strona'])

def rozb_rakiety():
    dob_baza(); walec('beben', 0, 0, 25, 5, 32, m['g1'], 36, 24); pierscien('beben_o', 0, 0, 19, 26, 30, 36, m['g2']); pierscien('ow_beben', 0, 0, 21, 24.6, 35.6, 37.6, m['strona']); pierscien('beben_s', 0, 0, 25, 26, 17, 18.4, m['sw']); walec('beben_d', 0, 0, 19, 30, 32, m['ciem'], 30)
    for i, (x, y) in enumerate([(0, 0)]+[(11.4*W_(k)[0], 11.4*W_(k)[1]) for k in range(0, 360, 60)]): h = 52 if i == 0 else 45; walec('rak', x, y, 3.8, 31, h, m['sreb'], 16); elipsa('rak_g', (x, y, h), (3.8, 3.8, 8), m['sw'], 16, 8, 0); torus('rak_o', x, y, h-3, 3.9, .9, m['g1'])
    for k in (60, 120, 180, 240, 300): szpon_r(0, 0, k, [(33, 0), (32, 18), (28, 34), (21, 44)], [4.6, 4.2, 3.2, 1.2])
    for t in (-1, 1):      # magazynki: lezace kokony z rakietami
        for x in (-9, 9): P('mag', (x, t*34, 13), (x, t*55, 13), 7, m['szk'], 18); [rura('mag_o', [(x+7.4*math.cos(q), t*y, 13+7.4*math.sin(q)) for q in np.linspace(0, 2*pi, 17)], 1.4, m['jas'], 8) for y in (37, 46)]; elipsa('mag_g', (x, t*55, 13), (6.6, 6, 6.6), m['g2'], 16, 10); elipsa('mag_s', (x, t*60, 13), (3, 2.4, 3), m['sw'], 12, 8)

def rozb_radio():
    dob_baza(56); kopula('kopula', 0, 0, 4, 24, 20, m['g1'], 32); torus('kop_s', 0, 0, 12, 22.6, 1.2, m['sw']); walec('trzon', 0, 0, 7, 20, 34, m['g2'], 20, 4)
    P('maszt', (0, 0, 30), (0, 0, 68), 2, m['jas'], 12); [torus('fala', 0, 0, z, r, 1.3, m['sw']) for z, r in ((42, 14), (52, 10), (61, 6))]; [P('fala_w', (-r, 0, z), (r, 0, z), .8, m['jas'], 6) for z, r in ((42, 14), (52, 10), (61, 6))]; kopula('maszt_g', 0, 0, 67, 3.6, 5, m['sw'])
    for t in (-1, 1):      # boczne anteny: szpony z zawieszonym pierscieniem
        elipsa('gniazdo', (0, t*42, 5), (13, 13, 12), m['g2'], 24, 10, 0); walec('gn_s', 0, t*42, 5, 14, 19, m['sw_b'], 16)
        for x in (-14, 14): wezyk('szpon', [(x, t*46, 2), (x*1.1, t*52, 20), (x*.8, t*48, 38), (x*.2, t*40, 46)], [4]*7+[3]*5+[1.6]*4, m['g2'])
        wezyk('ow_szpon', [(-11.6, t*48.4, 37), (-4, t*41.6, 45.6), (4, t*41.6, 45.6), (11.6, t*48.4, 37)], 3, m['strona']); wezyk('kabel', [(0, t*42, 18), (0, t*30, 30), (0, t*14, 24), (0, t*6, 28)], 1.3, m['jas'])

def rozb_radar():
    dob_baza(52); walec('cokol', 0, 0, 20, 5, 17, m['g1'], 30, 15); torus('cok_s', 0, 0, 12, 18, 1.2, m['sw']); kopula('przegub', 0, 0, 16, 11, 9, m['stal'])
    a = math.radians(48); q = V((-math.cos(a), 0, math.sin(a))).to_track_quat('Z', 'Y').to_matrix(); c = V((0, 0, 30)); kr = lambda r, z, sy=1.75, n=32: [tuple(c+q @ V((r*math.cos(2*pi*i/n)*(1), r*math.sin(2*pi*i/n)*sy, z))) for i in range(n)]      # czasza szeroka w poprzek
    loft('czasza_t', [kr(r, z) for r, z in ((4, -5), (14, -1), (24, 7), (26, 11))], m['g1'], True, 0, False); cz_ = loft('czasza', [kr(r, z) for r, z in ((26, 11), (23.6, 8.6), (14, 1.6), (.5, -1.6))], m['szj'], True, 0, False); cz_.data.flip_normals()      # lico czaszy do srodka
    for r0, z0 in ((10, .7), (18, 4.8)): rura('cz_s', kr(r0, z0)+kr(r0, z0)[:1], .9, m['sw'], 6)
    k = kr(26, 11); rura('czasza_o', k+k[:1], 2, m['jas'], 8); [rura('ow_czasza', k[i-3:i+4], [2, 3, 3.4, 3.4, 3.4, 3, 2], m['strona'], 10) for i in (8, 24)]
    e = c+q @ V((0, 0, 27)); [P('wsp', kr(24, 10)[i], e, 1.1, m['jas'], 8) for i in (0, 11, 21)]; elipsa('emiter', tuple(e), (4.4, 4.4, 4.4), m['sw'], 16, 10)
    for t in (-1, 1): zbiornik(4, t*42, 6, 4, 26, m['sw_b'], 1); wezyk('kabel', [(4, t*40, 12), (2, t*28, 9), (0, t*16, 12)], 1.8, m['stal'])

def rozb_syberyt():
    dob_baza(56, 27)
    for t in (-1, 1):      # dwa reaktory z rdzeniem z syberytu w klatce ze szponow
        y = t*32; walec('reak_p', 0, y, 22, 4, 12, m['g1'], 32, 20); pierscien('reak_s', 0, y, 20, 21.4, 7, 8.4, m['syb']); walec('rdzen_t', 0, y, 11, 11, 34, m['szk'], 24, 10); [krysztal(dx, y+dy, 12, h, 4, (0, 0)) for dx, dy, h in ((0, 0, 30), (-7, 3, 20), (6, -5, 22), (-3, -8, 18), (5, 7, 17))]
        for k in range(0, 360, 45): szpon_r(0, y, k, [(20, 6), (22, 20), (18, 34), (11, 40)], [2.6, 2.6, 2.2, 1.6], m['g2'])
        torus('reak_o', 0, y, 40, 11, 2.6, m['jas']); torus('ow_reak', 0, y, 26, 21.6, 2.1, m['strona']); kopula('reak_g', 0, y, 39, 9, 6, m['g2'], 20); kopula('reak_gs', 0, y, 43, 3.4, 3.4, m['syb'], 14)
    wezyk('rura', [(0, -32, 46), (0, -16, 52), (0, 16, 52), (0, 32, 46)], 3.6, m['stal']); torus('wez', 0, 0, 52, .1, 5, m['g2']); wezyk('rura_b', [(0, 0, 50), (10, 0, 46), (24, 0, 26)], 3, m['stal'])

def rozb_szyjaca():
    dob_baza(56); segm = [(-30, -20, .74), (-18, -7, .92), (-5, 7, 1.), (9, 20, .94)]
    for i, (x0, x1, s) in enumerate(segm): pas_skl('luska', x0, x1, 36*s, 56*s, 0, 1, -3, .6, (m['g1'], m['g2'])[i % 2], .85, 26, True, 36*s+3, 56*s+3); pas_skl('luska_o', x1-1.6, x1+.4, 36*s+3, 56*s+3, 0, 1, -1.4, .8, m['jas'], .85, 26); pas_skl('luska_s', x1, x1+2, 36*s-.6, 56*s-.6, 0, 1, -2, 0, m['sw'], .85, 26)
    pas_skl('ow_luska', -3, 3.6, 37, 57.4, .34, .66, 0, 2.6, m['strona'], .85, 14)
    loft('wnetrze', [YZ(-26, sklep(24, 38, .85)), YZ(20, sklep(30, 48, .85))], m['ciem']); loft('nos', [YZ(x, sklep(27*k, 42*k, .85)) for x, k in ((-28, .92), (-34, .8), (-38, .56))], m['g3'], True)
    for i, y in enumerate((-15, -5, 5, 15)): wezyk('igla', [(-24, y, 42), (-36, y*1.2, 46), (-45, y*1.3, 30), (-44, y*1.3, 12)], [2.6]*6+[1.8]*5+[.9]*5, m['jas']); P('nic', (-44, y*1.3, 12), (-36, y*.8, 4), .8, m['sw'], 6)
    for t in (-1, 1):      # szpule z nicia
        for x in (-9, 9): walec('szp_d', x, t*50, 8, 5, 8, m['stal'], 20); walec('szpula', x, t*50, 6, 8, 21, m['sw'] if x > 0 else m['sw_b'], 20); [torus('szp_n', x, t*50, z, 6, .8, m['jas']) for z in (11, 14.5, 18)]; walec('szp_g', x, t*50, 8, 21, 24, m['g2'], 20, 6)
        wezyk('nic_d', [(9, t*50, 23), (8, t*46, 40), (4, t*30, 50)], .9, m['sw'])

def rozb_poduszkowce():
    dob_baza(50)
    torus('fartuch', 0, 0, 13, 31, 8.4, m['g3'], sp=1); torus('fart_g', 0, 0, 20, 31, 4.6, m['g1']); torus('fart_s', 0, 0, 7, 38.6, 1.2, m['sw']); pierscien('kanal', 0, 0, 22, 28, 14, 27, m['jas']); walec('kanal_d', 0, 0, 23, 6, 14, m['sw2'], 32)
    for i in range(8):      # wirnik
        c, s = W_(i*45); c2, s2 = W_(i*45+24); obj('lopata', [(5*c, 5*s, 20), (22*c, 22*s, 18), (22*c2, 22*s2, 23.6), (5*c2, 5*s2, 22), (5*c, 5*s, 18.6), (22*c, 22*s, 16.6), (22*c2, 22*s2, 22.2), (5*c2, 5*s2, 20.6)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m['g2'])
    kopula('piasta', 0, 0, 20, 7, 9, m['g1']); kopula('piasta_s', 0, 0, 27, 3.4, 4, m['sw'])
    for k in (60, 120, 180, 240, 300): szpon_r(0, 0, k, [(42, 0), (43, 16), (36, 34), (22, 44), (8, 47)], [4.8, 4.6, 3.8, 3, 1.4], None, (1.7, 2.7))
    torus('klatka', 0, 0, 46, 8, 2.2, m['jas'])
    for t in (-1, 1): walec('sil_p', 0, t*50, 10, 4, 10, m['stal'], 24); elipsa('silnik', (0, t*50, 18), (9, 10, 12), m['szj'], 22, 12); torus('sil_o', 0, t*50, 18, 9.8, 1.6, m['sw_b'])

def el_ropna():
    podstawa(37); walec('kolumna', 0, 0, 13, 5, 46, m['g1'], 28, 11); [pierscien('kol_s', 0, 0, 11, 13.6-z*.03, z, z+1.6, m['sw']) for z in (14, 22, 30)]; walec('komin', 0, 0, 8, 46, 58, m['stal'], 24, 6); torus('komin_o', 0, 0, 58, 6, 2, m['jas']); kopula('plomien', 0, 0, 57, 4.4, 9, m['zol'])
    for k in (30, 150, 270):
        c, s = W_(k); zbiornik(25*c, 25*s, 8, 5, 40, m['zol'], 0); wezyk('rura', [(25*c, 25*s, 40), (20*c, 20*s, 48), (10*c, 10*s, 44)], 2, m['stal'])
    for k in (90, 210, 330): szpon_r(0, 0, k, [(33, 4), (32, 22), (24, 42), (12, 50)], [4.8, 4.4, 3.6, 1.8], None, (1.4, 2.4))

def el_sloneczna():
    podstawa(37, 8); walec('piasta', 0, 0, 9, 8, 15, m['g1'], 24, 7); kopula('piasta_s', 0, 0, 14, 6, 7, m['sw'])
    for i, k in enumerate(range(30, 390, 60)):      # szesc platkow z ogniwami, jak otwarty kwiat
        c, s = W_(k); f = lambda r, w, z: (r*c-w*s, r*s+w*c, z); q = [f(10, -4.4, 13), f(33, -14, 22), f(40, 0, 25), f(33, 14, 22), f(10, 4.4, 13)]; obj('platek', q+[(x, y, z-2) for x, y, z in q], [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)]+[(j, (j+1) % 5, (j+1) % 5+5, j+5) for j in range(5)], m['szk'] if i % 2 else m['szj'], False, .4)
        [P('plat_o', q[a], q[a+1], 1.1, m['jas'], 8) for a in range(4)]; P('plat_z', f(10, 0, 13.6), f(39, 0, 25.4), .9, m['g2'], 6); [P('plat_p', f(r, -w, z), f(r, w, z), .6, m['g2'], 6) for r, w, z in ((18, 7.4, 16.6), (26, 10.6, 19.8))]; rura('ow_plat', [f(35, -11, 23), f(40.4, 0, 25.4), f(35, 11, 23)], [1.6, 2.6, 1.6], m['strona'], 8)

def el_syberytowa():
    podstawa(34); z = 98
    walec('rdzen', 0, 0, 12, 5, z-6, m['szk'], 28); [krysztal(6*W_(k)[0], 6*W_(k)[1], 8+i*21, 26, 8, (0, 0)) for i in range(4) for k in (i*70, i*70+150)]
    for i, h in enumerate((36, 67)): pierscien('pietro', 0, 0, 12, 30, h-2, h+2, m['g2']); pierscien('ow_pietro', 0, 0, 27.4, 31, h-1, h+2.8, m['strona']) if i else pierscien('pietro_s', 0, 0, 29.4, 31, h-1, h+1, m['syb'])
    for k in range(0, 360, 60): szpon_r(0, 0, k, [(32, 3), (32, 34), (31, 66), (26, 88), (14, z+3)], [4.6, 4.2, 4, 3.4, 1.8]); c, s = W_(k+30); zbiornik(22*c, 22*s, 5, 5+(k//60 % 2)*33, 30+(k//60 % 2)*33, m['syb'], 1)
    torus('korona', 0, 0, z, 16, 3, m['jas']); torus('ow_korona', 0, 0, z-9, 26, 2.6, m['strona']); krysztal(0, 0, z-8, 22, 7); pierscien('kor_s', 0, 0, 8, 15, z-4, z-2, m['g1'])

def szyb_naftowy():
    walec('kolnierz', 0, 0, 20, 0, 12, m['g1'], 32, 15); pierscien('ow_kol', 0, 0, 9, 14.6, 11, 22, m['strona']); pierscien('kol_o', 0, 0, 13.6, 16.4, 10, 14, m['jas']); walec('otwor', 0, 0, 9, 11, 14, m['zol'], 24)
    for k in range(0, 360, 60): szpon_r(0, 0, k, [(12, 14), (24, 20), (35, 12), (40, 0)], [3, 4.4, 4.2, 3.6]); c, s = W_(k); elipsa('stopa', (40*c, 40*s, 0), (6, 6, 4), m['stal'], 16, 6, 0); c, s = W_(k+30); zbiornik(23*c, 23*s, 4, 0, 14, m['zol'], 0)
    P('wiertlo', (0, 0, 10), (0, 0, 36), 3.6, m['jas'], 16); [torus('wier_s', 0, 0, z, 4.4, 1.2, m['sw']) for z in (24, 29, 34)]; kopula('wier_g', 0, 0, 35, 5, 5, m['g2'])

def kopalnia_syberytu():
    torus('wal', 0, 0, 5, 30, 7.4, m['g1']); torus('wal_o', 0, 0, 11.4, 30, 2, m['jas']); walec('lej', 0, 0, 24, 0, 3, m['ciem'], 32, 23); pierscien('lej_s', 0, 0, 20, 22.6, 2.6, 4, m['syb'])
    for x, y, h, r, a, b in ((-6, 5, 22, 5, -.2, .2), (7, -4, 26, 5.4, .1, -.1), (2, 11, 15, 4, .1, .4), (-8, -8, 14, 4, -.3, -.3), (13, 6, 13, 3.4, .4, .2)): krysztal(x, y, 2, h, r, (a, b))
    for i, k in enumerate(range(30, 390, 60)): szpon_r(0, 0, k, [(38, 0), (37, 11), (30, 18), (21, 17), (15, 11)], [4.6, 4.4, 3.8, 2.6, 1], None, (.9, 1.9) if i % 2 else None)
    loft('wejscie_t', [YZ(20, sklep(10, 19, .8)), YZ(31, sklep(11, 22, .8))], m['g1'], True); wejscie(31, 8, 19, 6, 2, 6)

def umocnienie():
    walec('dno', 0, 0, 27, 0, 3, m['g3'], 32); pierscien('dno_s', 0, 0, 22, 23.4, 2.6, 3.8, m['sw'])
    for i in range(8):      # wieniec tarcz-kokonow, przerwa na wejscie od strony +x
        k = 45+i*270/7; c, s = W_(k); h = 30 if i % 2 else 36; x, y = 35*c, 35*s
        a = math.radians(k); T = OB @ M.Translation((x, y, 0)) @ M.Rotation(a, 4, 'Z'); o = loft('tarcza', [[(px*q, py*q, z) for px, py in ((7, -11), (9, 0), (7, 11), (-4, 11), (-6, 0), (-4, -11))] for z, q in ((0, 1), (h*.55, .96), (h*.9, .78), (h, .45))], m['g1'] if i % 2 else m['g2'], False, 1.8); o.matrix_world = T
        o = loft('tar_s', [[(px, py, z) for px, py in ((9.4, -1), (9.4, 1), (6, 1), (6, -1))] for z in (6, h*.55)], m['sw']); o.matrix_world = T; o = loft('ow_tar', [[(px*q, py*q, z) for px, py in ((8, -11.8), (10, 0), (8, 11.8), (-4.6, 11.8), (-6.6, 0), (-4.6, -11.8))] for z, q in ((h*.62, .97), (h*.76, .90))], m['strona']); o.matrix_world = T
    for k in (38, -38): c, s = W_(k); walec('slup', 38*c, 38*s, 3.4, 0, 16, m['jas'], 14); kopula('slup_s', 38*c, 38*s, 15, 3.4, 4, m['sw_b'])

def glowica(z=16, r=19, zdalna=False):      # obrotowa glowica (osobne klatki w grze); czesci zaczynaja sie od gl_; bron stoi w (1, 0, z+14)
    k = r/14; walec('gl_szyja', 0, 0, r*.62, z-6, z+3, m['stal'], 24); elipsa('gl_korpus', (3*k, 0, z+5), (r*1.05, r*.92, 9), m['g1'], 28, 14)
    for t in (-1, 1): wezyk('gl_ramie', [(13*k, t*8*k, z+4), (2*k, t*(r+1), z+8), (-11*k, t*(r-3*k), z+7), (-19*k, t*6*k, z+3)], [3.6*k]*6+[3*k]*5+[1.4*k]*5, m['g2']); wezyk('ow_gl', [(8*k, t*12.4*k, z+7.4), (1*k, t*(r+1.2), z+8.6), (-7*k, t*(r-.6*k), z+8)], 3.8*k, m['strona'])
    elipsa('gl_oko', (-11*k, 0, z+6), (4*k, 5*k, 4.6), m['sw'], 16, 10); torus('gl_loze', 1, 0, z+13, 6, 1.6, m['jas']); walec('gl_loze_d', 1, 0, 6, z+9, z+13, m['stal'], 20)
    if zdalna: P('gl_ant', (12*k, 0, z+8), (12*k+4, 0, z+30), 1.1, m['jas'], 8); [torus('gl_ant_s', 12*k+2.4+q, 0, z+20+q*5, 4-q, .9, m['sw_b']) for q in (0, 1.2)]; elipsa('gl_ant_g', (12*k+4, 0, z+31), (2.2, 2.2, 2.2), m['sw_b'], 12, 8)

def bunkier():      # wzor: b-u-bunker-s3 (zwezajacy sie beben z ciemna tarcza na dachu, porecza i strzelnica z przodu)
    walec('talerz', 0, 0, 42, 0, 4, m['g3'], 48, 40); prof = lambda z: 39-(z-3)*.105
    for i in range(6): z = 3+i*6.2; walec('beben', 0, 0, prof(z), z, z+5.4, m['g1'] if i % 2 else m['g2'], 48, prof(z+5.4)); walec('beben_f', 0, 0, prof(z+5)-1.4, z+5.2, z+6.4, m['ciem'], 48)
    pierscien('beb_s', 0, 0, 30, prof(22)+.7, 20.8, 22.2, m['sw'], 48); walec('dach', 0, 0, 34.6, 40, 43, m['g2'], 48, 34); pierscien('dach_o', 0, 0, 30.4, 35, 42, 45, m['jas'], 48); walec('tarcza', 0, 0, 25, 42.6, 43.6, m['ciem'], 44); pierscien('ow_tarcza', 0, 0, 23, 26.4, 43, 45, m['strona'], 44)
    for k in range(0, 360, 30): c, s = W_(k+15); P('por_s', (33*c, 33*s, 44), (33*c, 33*s, 50), .8, m['jas'], 6)
    torus('porecz', 0, 0, 50, 33, 1, m['jas'], k=44)
    for k in range(30, 390, 60): szpon_r(0, 0, k, [(43, 0), (42, 16), (39, 33), (34, 46)], [5, 4.6, 3.8, 2], None, (1.2, 2.1)); c, s = W_(k); elipsa('stopa', (43*c, 43*s, 0), (6, 6, 5), m['stal'], 16, 6, 0)
    for k in (60, 120, 180, 240, 300):      # strzelnice, przednia najwieksza
        c, s = W_(k); g = 1.25 if k == 180 else .8; n_ = lambda r, w, z: (r*c-w*s, r*s+w*c, z); loft('strz', [[n_(r, w*g, z) for w, z in ((-9, 9), (9, 9), (9, 18), (-9, 18))] for r in (32, 41.4)], m['stal'], False, 1); loft('strz_c', [[n_(r, w*g, z) for w, z in ((-7, 11), (7, 11), (7, 16.4), (-7, 16.4))] for r in (40, 41.8)], m['mrok']); P('strz_s', n_(42, -6*g, 12), n_(42, 6*g, 12), .7, m['sw'], 6)
    loft('wejscie_t', [YZ(28, sklep(14, 31, .75)), YZ(37, sklep(14, 30, .75))], m['g1'], True); wejscie(37, 10.5, 24, 6, 3, 7)
    # obrotowa kopula
    walec('gl_kolnierz', 0, 0, 22, 43, 47, m['stal'], 36, 21); elipsa('gl_kopula', (0, 0, 46), (20.5, 20.5, 15), m['szk'], 34, 12, 0); torus('ow_gl', 0, 0, 47, 21.4, 1.8, m['strona'])
    for k in range(30, 390, 60): c, s = W_(k); wezyk('gl_zebro', [(21*c, 21*s, 46), (17*c, 17*s, 55), (9*c, 9*s, 60.4), (4*c, 4*s, 61.8)], 1.4, m['jas'])
    walec('gl_wlaz', 5, 0, 6.4, 58, 63, m['g2'], 22, 5.4); torus('gl_wl_s', 5, 0, 63, 4.4, .9, m['sw']); loft('gl_szcz', [[(x, y, z) for y, z in ((-7, 49), (7, 49), (6, 56), (-6, 56))] for x in (-21.6, -9)], m['g1'], False, 1); loft('gl_szcz_c', [[(x, y, z) for y, z in ((-5, 50.6), (5, 50.6), (4.4, 54.4), (-4.4, 54.4))] for x in (-22.2, -20)], m['mrok']); P('gl_lufa', (-18, 0, 52.4), (-30, 0, 53.4), 1.7, m['jas'], 12); elipsa('gl_lufa_s', (-30, 0, 53.4), (1.9, 1.9, 1.9), m['sw'], 12, 6)

def wiezyczka_auto():
    walec('talerz', 0, 0, 39, 0, 4, m['g3'], 44, 36); torus('ow_talerz', 0, 0, 4, 35.4, 1.7, m['strona']); walec('tarcza', 0, 0, 33, 4, 9, m['g1'], 40, 20)
    for k in range(0, 360, 45): c, s = W_(k); P('szprycha', (34*c, 34*s, 5), (17*c, 17*s, 10.4), 1.7, m['jas'], 10); c, s = W_(k+22.5); P('szpr_s', (30*c, 30*s, 6), (20*c, 20*s, 9.6), 1, m['sw'], 8)
    walec('gniazdo', 0, 0, 15, 8, 12, m['g2'], 30, 12); torus('gn_o', 0, 0, 12, 12, 1.6, m['jas']); glowica(16, 20)
    loft('wejscie_t', [YZ(15, sklep(9, 13, .8)), YZ(26, sklep(10, 18, .8))], m['g1'], True); wejscie(26, 8, 16, 5, 4, 7)

def wiezyczka_zdalna():
    walec('talerz', 0, 0, 22, 0, 5, m['g3'], 36, 20); torus('tal_s', 0, 0, 5, 18, 1.2, m['sw_b'])
    for k in range(30, 390, 60): szpon_r(0, 0, k, [(39, 0), (32, 12), (20, 15), (10, 13)], [3.4, 4.4, 4, 2.4], None, (.9, 1.8) if k % 120 == 30 else None); c, s = W_(k); elipsa('stopa', (39*c, 39*s, 0), (5.6, 5.6, 4), m['stal'], 16, 6, 0)
    for k in (60, 180, 300): zbiornik(22*W_(k)[0], 22*W_(k)[1], 4.4, 3, 18, m['sw_b'], 1)
    walec('gniazdo', 0, 0, 12, 5, 17, m['g2'], 30, 10); torus('gn_o', 0, 0, 16, 10, 1.6, m['jas']); glowica(20, 17, True)
    loft('wejscie_t', [YZ(8, sklep(9, 14, .8)), YZ(24, sklep(10, 18, .8))], m['g1'], True); wejscie(24, 8, 16, 5, 3, 7)

def fort():
    walec('mur', 0, 0, 44, 0, 30, m['g1'], 6, 40); walec('mur_w', 0, 0, 36, 30, 31, m['g3'], 6); [pierscien('mur_o', 0, 0, 36, 41.6, z, z+3, mm, 6) for z, mm in ((29, m['jas']),)]
    for k in range(0, 360, 60):      # szesc baszt-kokonow w szponach
        c, s = W_(k)
        if k: x, y = 45*c, 45*s; walec('baszta', x, y, 13, 0, 36, m['g2'], 28, 11.4); torus('bas_s', x, y, 27, 12, 1.2, m['sw']); torus('ow_baszta', x, y, 36, 11, 2.4, m['strona']); kopula('bas_g', x, y, 35, 10.4, 11, m['szk'], 24); P('bas_l', (x+c*6, y+s*6, 40), (x+c*19, y+s*19, 43), 2, m['jas'], 12); elipsa('bas_ls', (x+c*19, y+s*19, 43), (2.1, 2.1, 2.1), m['sw'], 12, 6)
        c, s = W_(k+30); x, y = 38*c, 38*s; P('mur_szcz', (x-s*12, y+c*12, 17), (x+s*12, y-c*12, 17), 1.6, m['sw'], 8); szpon_r(0, 0, k+30, [(47, 0), (44, 18), (36, 36), (24, 48)], [5, 4.8, 4, 2])
    walec('donzon', 0, 0, 23, 30, 48, m['g1'], 32, 20); torus('don_s', 0, 0, 39, 21.6, 1.3, m['sw']); pierscien('ow_donzon', 0, 0, 16, 21, 47, 50, m['strona']); kopula('don_g', 0, 0, 47, 16, 13, m['szk'], 28); P('rdzen', (0, 0, 58), (0, 0, 72), 1.8, m['jas'], 10); kopula('don_gs', 0, 0, 71, 3.6, 4.4, m['sw'])
    loft('wejscie_t', [YZ(30, sklep(17, 38, .75)), YZ(52, sklep(17, 36, .75))], m['g2'], True); wejscie(50, 12, 26, 6)

def most_podstawowy():
    for x in (-32, 0, 32): zebro_obr('szpon', x, 24, 78, 5.4, m['g2'], 0, 1, .62, 27); barki(x, 24, 78, .62, 3.6, ((.36, .64),), .6, .8); [elipsa('stopa', (x, t*24, 0), (7, 6, 5), m['stal'], 16, 6, 0) for t in (-1, 1)]
    for a, b in ((-28, -4), (4, 28)): pas_skl('oslona', a, b, 20, 73, .24, .76, -2, 0, m['szk'], .62, 14); pas_skl('osl_g', a, b, 20, 73, .42, .58, -1, 1, m['g1'], .62, 8); [pas_skl('osl_o', x, x+1.6, 20, 73, .22, .78, -2.4, .8, m['jas'], .62, 14) for x in (a, b-1.6)]
    B('belka', -38, 38, -7, 7, 54, 60, m['g3'], 1.4); P('rdzen', (-38, 0, 53), (38, 0, 53), 2.6, m['sw'], 12)
    loft('przedsionek', [YZ(x, sklep(14*k, 31*k, .75)) for x, k in ((-10, .8), (-5, 1), (22, 1), (26, .96))], m['g1'], True); pas_skl('prz_s', -1, .4, 14, 31, 0, 1, -1, .9, m['sw'], .75, 20); pas_skl('prz_o', 8, 11, 14, 31, 0, 1, -1, 1.8, m['jas'], .75, 20); P('winda', (0, 0, 28), (0, 0, 56), 6, m['szk'], 20); [torus('win_o', 0, 0, z, 6, 1.1, m['jas']) for z in (34, 42, 50)]; wejscie(25, 10.5, 24, 8)      # wejscie i szyb windy na kladke

def most_ulepszony():
    for t in (-1, 1): loft('filar', [[(t*(33+dx*q), y*w, z) for dx, y in ((-5, -15), (5, -15), (5, 15), (-5, 15))] for z, w, q in ((0, 1.1, 1.2), (30, .94, 1), (56, .9, 1), (72, .5, .8))], m['g1'], False, 1.6); [wezyk('szpon', [(t*36, s*18, 0), (t*36, s*18, 34), (t*35, s*14, 60), (t*30, s*5, 74)], [4.2]*8+[3.4]*8, m['g2']) for s in (-1, 1)]; B('fil_s', t*38, t*39.4, -2, 2, 10, 52, m['sw']); elipsa('stopa', (t*35, 0, 0), (9, 20, 6), m['stal'], 24, 6, 0)
    loft('belka', [[(x, y, z) for y, z in ((-9, 62), (-11, 68), (-5, 75), (5, 75), (11, 68), (9, 62))] for x in (-36, 36)], m['g1'], False, 1.2); P('rdzen', (-34, 0, 77), (34, 0, 77), 3, m['sw'], 14); [rura('rd_ob', [(x, 5.4*math.cos(q), 77+5.4*math.sin(q)) for q in np.linspace(0, 2*pi, 17)], 1.5, m['jas'], 8) for x in (-16, 0, 16)]; [rura('ow_belka', [(x, y, z) for y, z in ((-11.6, 68), (-5.6, 76), (0, 77), (5.6, 76), (11.6, 68))], 2.8, m['strona'], 10) for x in (-29, 29)]
    wejscie(39, 9.5, 24, 6)
    [elipsa('okulus', (40, 0, z), (3, 4, 3), m['szj'], 14, 8) for z in (38, 48)]
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; os.makedirs(a[1], exist_ok=True); globals()[a[0]]()
    if os.environ.get('ETAP'): import etapy_e; etapy_e.wlacz(bpy.context.scene, a[0])
    gotowe(bpy.context.scene, a[1], a[2] if len(a) > 2 else None)
