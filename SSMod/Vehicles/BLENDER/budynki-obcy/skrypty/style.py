"""style.py -- <A|B|C|D|E> <magazyn|fabryka> <katalog> [zapisz.blend]: probne kierunki stylu dla budynkow obcej rasy (wybiera Mietek).
A = pancerny (kanciasty kadlub, blekitne szczeliny), B = organiczny (gladkie segmenty jak pancerz owada, fiolet), C = energetyczny (szklo, obrecze, swiecace rdzenie).
D = B+C z przewaga B (luski i szpony, w srodku szklo i rdzen energii), E = B+C z przewaga C (szklana hala i obrecze, zebra jak szpony, fioletowy rdzen)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obce import *
st, bud, OUT = (a := sys.argv[sys.argv.index('--')+1:])[:3]; os.makedirs(OUT, exist_ok=True); SC = czysto()
m = materialy(**{'A': dict(), 'B': dict(swiatlo=(196, 120, 255), jasny=(104, 120, 186)), 'C': dict(swiatlo=(110, 240, 235), jasny=(98, 122, 176)), 'D': dict(swiatlo=(110, 240, 235), jasny=(104, 120, 186)), 'E': dict(swiatlo=(196, 120, 255), jasny=(98, 122, 176))}[st]); m['sw_b'] = material('swiatlo_b', C(110, 240, 235), .06, .2, None, 0, .5, 0, 1.5); m['sw_f'] = material('swiatlo_f', C(196, 120, 255), .06, .2, None, 0, .5, 0, 1.5); g = [m['g1'], m['g1'], m['g2'], m['g3']]
kad = lambda w, h: [(w, 0), (w+4, h*.3), (w-5, h*.76), (w*.56, h), (-w*.56, h), (-w+5, h*.76), (-w-4, h*.3), (-w, 0)]      # kanciasty przekroj kadluba

def A_magazyn():
    for n, s, x0, x1 in (('przod', 1, -88, -48), ('tyl', -1, 66, 30)):
        S = [YZ(x0, kad(33, 44)), YZ(x0+s*13, kad(40, 68)), YZ(x1, kad(40, 68))]; loft(n+'_kadlub', S, m['ciem']); poszycie(n+'_plyta', S, g, 2, 1, 1.6); krawedzie(n+'_kraw', S, (1, 2, 3, 4, 5, 6), 1.2, m['jas']); obrys(n+'_obrys', S[1], 1.1, m['jas']); obrys(n+'_obrys2', S[2], 1.4, m['stal'])
        q = (S[1][3], S[2][3], S[2][4], S[1][4]); pole(n+'_szcz', q, .02, .98, .46, .54, 2.1, m['sw'], .2); [pole(n+'_went', q, .2+.18*i, .3+.18*i, v, v+.24, 2.6, m['ciem'], .3) for i in range(4) for v in (.1, .66)]
        f = (S[0][0], S[0][7], S[0][5], S[0][2]); c = (0, 0, 20)      # czolo
        pole(n+'_brama', f, .16, .84, 0, .74, 1.4, m['g3'], .6, c); [pole(n+'_lam', f, .2, .8, .06+i*.17, .17+i*.17, 2.6, m['stal'], .6, c) for i in range(4)]; pole(n+'_brsw', f, .14, .86, .78, .85, 2.4, m['sw'], .3, c)
        [pole(n+'_slup', f, u, u+.09, 0, .9, 3.2, m['jas'], .6, c) for u in (.04, .87)]
        q = (S[0][3], S[1][3], S[1][4], S[0][4]); pole('ow_'+n, q, .3, .72, .08, .92, 2.6, m['strona'], .5)
        for t in (-1, 1): G(n+'_pletwa', [(x1-s*30, t*38), (x1-s*2, t*38), (x1-s*2, t*43), (x1-s*22, t*43)], 30, 56, m['g2'], 1.2); B(n+'_pletwa_s', x1-s*24, x1-s*4, t*42.6, t*43.8, 44, 47, m['sw'])
    B('dno', -52, 34, -38, 38, 0, 7, m['ciem']); B('ladownia', -50, 32, -15, 15, 7, 9, m['g3'])
    for t in (-1, 1):
        r = [(t*y, z) for y, z in ((40, 0), (42, 22), (34, 50), (22, 62), (15, 62), (15, 0))]; S = [YZ(-50, r), YZ(32, r)]; loft('burta', S, m['ciem']); poszycie('burta_pl', S, g, 4, 1, 1.4, .02, (0, 1, 2, 3), (0, t*24, 24)); krawedzie('burta_kr', S, (2, 3, 4), 1.1, m['jas']); P('burta_sw', (-49, t*14.4, 55), (31, t*14.4, 55), 1.1, m['sw'], 6)
        for i in range(4):      # klinowe zasobniki na burtach
            x = -46+i*19.6; K = [[(x, t*30, 57), (x+15, t*30, 57), (x+15, t*30, 26), (x, t*30, 26)], [(x+1.5, t*48, 46), (x+13.5, t*48, 46), (x+12, t*50, 24), (x+3, t*50, 24)]]; loft('zasob', K, R.choice(g), False, 1.2)
            pole('ow_zasob', (K[0][0], K[0][1], K[1][1], K[1][0]), .12, .88, .5, .94, 1, m['strona'], .4, (x+7, t*30, 30)); pole('zas_sw', (K[1][0], K[1][1], K[1][2], K[1][3]), .25, .75, .3, .42, .8, m['sw'], .2, (x+7, t*30, 30)); B('zas_noga', x+4, x+11, t*38, t*46, 0, 24, m['stal'], 1)
    for i in range(4):      # ladunek: pojemniki ze swiecacym rdzeniem
        x = -40+i*20; h = (30, 38, 26, 34)[i]; G('poj', [(x-7, -11), (x+7, -11), (x+7, 11), (x-7, 11)], 9, h, (m['stal'], m['g2'], m['stal'], m['jas'])[i], 1.4); B('poj_sw', x-5, x+5, -2, 2, h-.3, h+.7, m['sw']); [B('poj_ob', x-7.6, x+7.6, y-1, y+1, 9, h+.9, m['ciem']) for y in (-7, 7)]
    for x in (-30, 10): B('suwnica', x-2.4, x+2.4, -17, 17, 61, 65, m['jas'], .8)

def A_fabryka():
    S = [YZ(-34, kad(40, 70)), YZ(-22, kad(48, 82)), YZ(48, kad(48, 82)), YZ(60, kad(42, 66))]; loft('hala', S, m['ciem']); poszycie('hala_pl', S, g, 4, 1, 1.4, .03); krawedzie('hala_kr', S, (2, 3, 4, 5), 1.2, m['jas']); obrys('hala_ob', S[1], 1.1, m['jas']); obrys('hala_ob2', S[2], 1.1, m['jas'])
    B('grzbiet', -24, 52, -11, 11, 81, 86, m['g3'], 1.2); [B('grz_pl', -22+i*10.4, -13.5+i*10.4, -7, 7, 85.8, 87.2, m['sw'] if i % 2 == 0 else m['stal'], .3) for i in range(7)]
    for t in (-1, 1):
        [B('krata', -22+i*4.6, -19.4+i*4.6, t*13, t*25, 83, 85, m['stal'], .3) for i in range(16)]
        for i in range(4):      # pletwy od ziemi do dachu
            x = -14+i*18; f = [(66, 0), (68, 10), (58, 56), (40, 88), (28, 90), (30, 82), (44, 60), (50, 0)]; K = [YZ(x+q, [(t*y, z) for y, z in f]) for q in (-4, 4)]; loft('pletwa', K, g[i % 3], False, .9); krawedzie('pl_kr', [[(x-4.2, t*y, z) for y, z in f[1:5]], [(x+4.2, t*y, z) for y, z in f[1:5]]], (0, 1, 2, 3), .8, m['jas']); [obrys('pl_ob', [(x+q, t*y, z) for y, z in f[:5]], .8, m['jas']) for q in (-4.2, 4.2)]
            q = ((x-4, t*58, 56), (x+4, t*58, 56), (x+4, t*40, 88), (x-4, t*40, 88)); pole('ow_pl', q, .1, .9, .55, .97, 1.3, m['strona'], .4, (x, 0, 20)); pole('pl_sw', q, .36, .64, .06, .46, .9, m['sw'], .2, (x, 0, 20)); B('pl_stopa', x-6, x+6, t*50, t*71, 0, 6, m['stal'], 1.2)
        for i in range(3): x = -5+i*18; B('okno', x-3.6, x+3.6, t*48, t*51.4, 22, 34, m['sw2'], .4); B('okno_d', x-5, x+5, t*48, t*52.4, 18, 21, m['jas'], .4)
    K = [YZ(-86, kad(26, 38)), YZ(-78, kad(30, 50)), YZ(-34, kad(30, 54))]; loft('sluza', K, m['ciem']); poszycie('sluza_pl', K, g, 2, 1, 1.4); krawedzie('sl_kr', K, (1, 2, 3, 4, 5, 6), 1.1, m['jas']); obrys('sl_ob', K[1], 1.1, m['jas'])      # sluza wjazdowa
    f = (K[0][0], K[0][7], K[0][5], K[0][2]); c = (0, 0, 20); [pole('brama', f, .15, .85, .02+i*.2, .19+i*.2, 1.6+i*.5, m['stal'] if i % 2 else m['g2'], .6, c) for i in range(4)]; pole('br_sw', f, .13, .87, .84, .92, 2.6, m['sw'], .3, c); [pole('br_sl', f, u, u+.1, 0, .96, 3.4, m['jas'], .7, c) for u in (.02, .88)]
    pole('ow_sl', (K[0][3], K[1][3], K[1][4], K[0][4]), .25, .8, .06, .94, 2.2, m['strona'], .4)
    for t in (-1, 1): G('kom', [(-58, t*4), (-44, t*4), (-44, t*17), (-58, t*17)], 52, 68, m['stal'], 1.6); B('kom_o', -56, -46, t*6, t*15, 67.6, 68.6, m['ciem']); B('kom_s', -54, -48, t*8, t*13, 68, 69, m['sw'])
    G('przyb', [(16, -84), (38, -84), (38, -66), (16, -66)], 0, 24, m['g2'], 2); B('przyb_s', 20, 34, -80, -70, 23.6, 24.8, m['sw']); B('przyb_l', 23, 31, -68, -46, 8, 17, m['stal'], 1)

def segmenty(n, w, h, X, e, m1, t0=0, t1=1, wz=3.2, sw=True):      # zachodzace na siebie luski; miedzy nimi swieci szczelina
    for i, (x0, x1, s) in enumerate(X):
        pas_skl(n+'%d' % i, x0, x1, w*s, h*s, t0, t1, -3, wz*.2, m1[i % len(m1)], e, 26, True, w*s+wz, h*s+wz); pas_skl(n+'_kr%d' % i, x1-1.6, x1+.4, w*s+wz, h*s+wz, t0, t1, -1.4, .8, m['jas'], e, 26)
        if sw: pas_skl(n+'_sw%d' % i, x1, x1+2.2, w*s-.6, h*s-.6, t0, t1, -2, 0, m['sw'], e, 26)
def szpon(n, x, t, pts, r, mm): rura(n, [(x+dx, t*y, z) for dx, y, z in pts], r, mm, 10)

def B_magazyn():
    w, h, e = 41, 66, .72
    for n, X in (('przod', [(-76, -66, .90), (-64, -54, 1.), (-52, -42, 1.)]), ('tyl', [(24, 34, 1.), (36, 46, 1.), (48, 58, .92)])): segmenty(n, w, h, X, e, (m['g1'], m['g2'], m['g3'])); x0, x1 = X[0][0]+3, X[-1][1]-1; loft(n+'_wn', [YZ(x0, sklep(w-5, h-5, e)), YZ(x1, sklep(w-5, h-5, e))], m['ciem'])
    for s, x in ((-1, -72), (1, 56)):      # zaokraglone czola z paszcza
        L = [YZ(x+s*q, sklep(w*k, h*k, e)) for q, k in ((0, .92), (6, .88), (11, .76), (14, .58))]; loft('czolo', L, m['g1'], True); L = [YZ(x+s*q, sklep(24*k, 36*k, .85)) for q, k in ((8, 1.12), (15.5, 1.05), (17, .8))]; loft('paszcza', L, m['stal'], True); loft('paszcza_s', [YZ(x+s*q, sklep(17, 26, .85)) for q in (12, 17.6)], m['sw2'])
        for i in range(5): y = -13+i*6.5; hh = 27-abs(y)*.55; rura('zab', [(x+s*18, y, 0), (x+s*19.5, y, hh*.6), (x+s*17, y*.9, hh)], [1.9, 1.5, .6], m['ciem'], 8)
        pas_skl('ow_czolo', x+s*3 if s > 0 else x-7, x+7 if s > 0 else x-3, w*.89, h*.89, .3, .7, 0, 1.8, m['strona'], e, 14)
    loft('dno', [YZ(-46, sklep(38, 12, .6)), YZ(28, sklep(38, 12, .6))], m['ciem'])
    for t in (-1, 1):      # burty: miekkie walki i zebra
        a, b = (0, .34) if t > 0 else (.66, 1); pas_skl('burta', -44, 26, 38, 60, a, b, -8, 0, m['g1'], .8, 12); rura('burta_w', [(-46, t*20, 57), (-9, t*22, 59), (28, t*20, 57)], 3.4, m['g2'], 12); rura('burta_s', [(-44, t*16.5, 55), (26, t*16.5, 55)], 1.2, m['sw'], 8)
        for i in range(4):
            x = -36+i*18; szpon('zebro', x, t, [(0, 17, 62), (0, 28, 63), (0, 40, 52), (0, 49, 30), (0, 50, 10), (0, 47, 0)], [1.6, 3.4, 4.6, 4.2, 3.2, 4.4], m['g2']); rura('ow_zebro', [(x, t*31, 65), (x, t*39, 57.5), (x, t*44.6, 48)], [2.4, 3.6, 2.6], m['strona'], 10); elipsa('zeb_ok', (x+9, t*42, 26), (3.6, 3.6, 5), m['sw'])
    for i in range(4): x = -34+i*17; elipsa('jajo', (x, (4, -4, 3, -3)[i], 18), (8.4, 8.4, (20, 24, 17, 22)[i]), (m['szk'], m['stal'], m['szk'], m['g2'])[i]); [rura('jajo_z', [(x+8.8*math.cos(q)*math.cos(a), (4, -4, 3, -3)[i]+8.8*math.sin(q)*math.cos(a), 18+(20, 24, 17, 22)[i]*1.03*math.sin(a)) for a in np.linspace(-.3, 1.5, 7)], .9, m['jas'], 6) for q in (.3, 2.4, 4.5)]; elipsa('jajo_s', (x, (4, -4, 3, -3)[i], 18+(20, 24, 17, 22)[i]-1), (2.6, 2.6, 2), m['sw'])

def B_fabryka():
    w, h, e = 50, 82, .74
    X = [(-34, -20, .88), (-18, -4, .97), (-2, 12, 1.), (14, 28, 1.), (30, 44, .96)]; segmenty('hala', w, h, X, e, (m['g1'], m['g2'], m['g3'])); loft('hala_wn', [YZ(-30, sklep(39, 67, e)), YZ(-16, sklep(44, 74, e)), YZ(42, sklep(44, 74, e))], m['ciem'])
    loft('kuper', [YZ(44+q, sklep(w*k, h*k, e)) for q, k in ((0, .93), (7, .87), (13, .72), (17, .5))], m['g1'], True); loft('czolo', [YZ(-32-q, sklep(w*k, h*k, e)) for q, k in ((0, .86), (4, .82), (8, .7))], m['g3'], True)
    for i in range(6): x = -27+i*14.5; z = (73, 80, 84, 84, 81, 74)[i]; rura('grzebien', [(x, 0, z-3), (x+1, 0, z+7), (x+5, 0, z+15)], [3.6, 2.6, .4], m['jas'], 10)
    for t in (-1, 1):
        for i in range(4):
            x = -11+i*16; szpon('zebro', x, t, [(0, 20, 86), (0, 34, 83), (0, 50, 68), (0, 63, 42), (0, 67, 16), (0, 62, 0)], [1.4, 3.6, 5.2, 4.8, 3.6, 5], m['g2']); rura('ow_z', [(x, t*36, 84.5), (x, t*45.5, 77), (x, t*52.6, 67)], [2.6, 4.2, 3], m['strona'], 10); elipsa('zeb_st', (x, t*63, 0), (7.5, 8.5, 6), m['stal'], 16, 6, 0)
            if i < 3: elipsa('ok', (x+8, t*49.5, 30), (4.2, 4, 7), m['sw'])
    # gardziel wjazdowa z zaluzja z platow
    segmenty('gardlo', 29, 50, [(-54, -44, .98), (-66, -56, .94), (-77, -68, .88)], .74, (m['g2'], m['g1'], m['g3'])); loft('gardlo_wn', [YZ(-74, sklep(23, 40, .74)), YZ(-34, sklep(26, 45, .74))], m['ciem'])
    pas_skl('warga', -86, -76, 25, 43, 0, 1, -5, 1.6, m['stal'], .74, 24, True, 27, 46); pas_skl('ow_warga', -84, -79, 25.6, 43.8, .3, .7, 0, 2.4, m['strona'], .74, 14)
    for i in range(4): loft('zaluzja', [YZ(-79-q, [(y, z+i*9.5) for y, z in ((20-i*1.6, 0), (20-i*1.6, 6), (17-i*1.6, 9), (-17+i*1.6, 9), (-20+i*1.6, 6), (-20+i*1.6, 0))]) for q in (0, 5-i)], (m['g2'], m['g3'])[i % 2], False, 1.2); B('zal_s', -82, -80.6+i*.2, -16+i*1.6, 16-i*1.6, 8.6+i*9.5, 9.7+i*9.5, m['sw'])
    for t in (-1, 1): walec('komin', -46, t*13, 7.4, 46, 63, m['stal'], 20, 5.4); walec('komin_k', -46, t*13, 6.6, 62, 65, m['jas'], 20, 6.6); walec('komin_s', -46, t*13, 4.4, 64.8, 65.8, m['sw'], 20)
    elipsa('przyb', (26, -76, 0), (15, 11, 24), m['g2'], 24, 10, 0); elipsa('przyb_s', (26, -76, 23), (4.4, 4.4, 3), m['sw']); rura('przyb_r', [(26, -72, 10), (26, -62, 15), (26, -46, 14)], 4.4, m['stal'], 12)

def obrecz(n, x, w, h, gr, sz, mm, e=.85, t0=0, t1=1, d=0): pas_skl(n, x-sz/2, x+sz/2, w, h, t0, t1, d, d+gr, mm, e, 30)
def C_magazyn():
    for n, s, x0, x1 in (('przod', 1, -86, -50), ('tyl', -1, 64, 30)):
        L = [YZ(x0+s*q, sklep(40*k, 62*k, .5)) for q, k in ((0, .8), (5, .95), (10, 1))]+[YZ(x1, sklep(40, 62, .5))]; loft(n, L, m['g1'], True); [pas_skl(n+'_ob', min(x, x+s*4), max(x, x+s*4), 40, 62, 0, 1, -1, 2.4, m['jas'], .5, 28) for x in (x0+s*10, x1-s*4)]; pas_skl(n+'_sw', min(x0+s*15, x0+s*17), max(x0+s*15, x0+s*17), 40, 62, 0, 1, -1, 1, m['sw'], .5, 28)
        pas_skl('ow_'+n, min(x0+s*19, x0+s*29), max(x0+s*19, x0+s*29), 40, 62, .34, .66, 0, 1.6, m['strona'], .5, 12)
        loft(n+'_por', [YZ(x0-s*q, sklep(24*k, 40*k, .5)) for q, k in ((-3, 1), (2.4, .97))], m['jas'], False); loft(n+'_pole', [YZ(x0-s*q, sklep(19*k, 35*k, .5)) for q, k in ((0, 1), (3.2, 1))], m['sw2']); [B(n+'_pl', x0-s*3, x0-s*4.2, -18, 18, z, z+1.2, m['sw']) for z in (6, 13, 20, 27)]
    G('plyta', [(-52, -40), (34, -40), (34, 40), (-52, 40)], 0, 8, m['g3'], 1.4); [B('pl_sw', -50, 32, t*37, t*38.6, 7.6, 8.8, m['sw']) for t in (-1, 1)]
    for i in range(4):      # cztery pary szklanych zbiornikow
        x = -38+i*19
        for t in (-1, 1): y = t*27; walec('zb_st', x, y, 9, 7, 14, m['stal'], 24); walec('zb', x, y, 7.4, 14, 46, m['szk'] if (i+t) % 2 else m['szj'], 24); walec('zb_rd', x, y, 7.7, 26, 30, m['sw'], 24); walec('zb_g', x, y, 8.8, 46, 51, m['g2'], 24); walec('ow_zb', x, y, 7.4, 51, 53.4, m['strona'], 24, 5.6)
        G('skrz', [(x-7, -9), (x+7, -9), (x+7, 9), (x-7, 9)], 8, (24, 30, 20, 27)[i], (m['jas'], m['g2'], m['stal'], m['g2'])[i], 1.6); B('skrz_s', x-7.4, x+7.4, -1.4, 1.4, 14, (24, 30, 20, 27)[i]+.7, m['sw'])
    for x in (-29, -9, 11): obrecz('obr', x, 40, 66, 3, 3, m['sreb'], .7)
    for t in (-1, 1): P('relsa', (-50, t*13, 64), (32, t*13, 64), 1.6, m['jas'], 10); P('relsa_s', (-50, t*13, 66), (32, t*13, 66), .8, m['sw'], 6)

def C_fabryka():
    w, h, e = 47, 76, .7
    loft('hala', [YZ(-32, sklep(w-2, h-2, e)), YZ(56, sklep(w-2, h-2, e))], m['ciem']); X = [-32, -10, 12, 34, 56]
    for i in range(4):
        a, b = X[i]+3, X[i+1]-3
        for t0, t1, mm in ((0, .17, m['g1']), (.17, .20, m['jas']), (.205, .40, m['szk']), (.60, .795, m['szk']), (.80, .83, m['jas']), (.83, 1, m['g1']), (.40, .60, m['g2'])): pas_skl('pole', a, b, w, h, t0, t1, -2, 0 if mm != m['szk'] else -.6, mm, e, 8)
        for t in (.27, .34, .66, .73): pas_skl('szpros', a, b, w, h, t-.004, t+.004, -1, .4, m['sreb'], e, 1)
        for t0, t1 in ((.215, .30), (.61, .67)): pas_skl('odbl', a+2, a+9, w, h, t0, t1, -1, 0, m['szj'], e, 4)
        for t in (-1, 1): B('okno', a+2, b-2, t*44, t*48.2, 12, 20, m['sw2'], .4)
    for i, x in enumerate(X):      # obrecze konstrukcji, co druga z kolorem strony
        obrecz('zebro', x, w, h, 6, 6, m['jas'] if i % 2 == 0 else m['g2'], e, 0, 1, -2); obrecz('zeb_s', x, w, h, 1, 1.4, m['sw'], e, 0, 1, 4)
        for t0, t1 in ((.24, .36), (.64, .76)): obrecz('ow_z', x, w, h, 2.4, 4.6, m['strona'], e, t0, t1, 3.4)
        for t in (-1, 1): G('stopa', [(x-6, t*44), (x+6, t*44), (x+4, t*61), (x-4, t*61)], 0, 9, m['stal'], 1.6)
    # rdzen energetyczny wzdluz kalenicy, na wspornikach
    P('rdzen', (-30, 0, 86), (54, 0, 86), 4.6, m['sw'], 16)
    for x in (-32, -10, 12, 34, 56): B('wsp', x-3, x+3, -7, 7, 76, 85, m['g2'], 1); rura('rd_ob', [(x, 7.4*math.cos(q), 86+7.4*math.sin(q)) for q in np.linspace(0, 2*pi, 21)], 1.7, m['sreb'], 8)
    [rura('rd_ob2', [(x, 5.4*math.cos(q), 86+5.4*math.sin(q)) for q in np.linspace(0, 2*pi, 17)], .8, m['g1'], 6) for x in (-21, 1, 23, 45)]
    L = [YZ(x, sklep(28, 46, .5)) for x in (-80, -30)]; loft('sluza', L, m['g1'], True); [pas_skl('sl_ob', x, x+4, 28, 46, 0, 1, -1, 2.4, mm, .5, 28) for x, mm in ((-84, m['jas']), (-66, m['g2']), (-50, m['jas']))]; pas_skl('sl_sw', -61, -59.4, 28, 46, 0, 1, -1, .8, m['sw'], .5, 28); pas_skl('ow_sl', -79, -69, 28, 46, .32, .68, 0, 1.8, m['strona'], .5, 14)
    loft('bramka', [YZ(-84, sklep(23, 40, .5)), YZ(-81, sklep(23, 40, .5))], m['sw2']); [B('br', -84.6, -83.4, -22, 22, z, z+1.2, m['sw']) for z in (6, 13, 20, 27, 34)]
    for t in (-1, 1): walec('kapsula', -41, t*12, 6.4, 46, 60, m['szj'], 20); walec('kaps_r', -41, t*12, 6.7, 51, 54, m['sw'], 20); walec('kaps_g', -41, t*12, 7.4, 60, 64, m['g2'], 20, 5)
    walec('pyl_p', 26, -74, 12, 0, 6, m['g3'], 24); walec('pyl', 26, -74, 6, 6, 26, m['szk'], 20); walec('pyl_s', 26, -74, 6.3, 14, 18, m['sw'], 20); walec('pyl_g', 26, -74, 9, 26, 31, m['jas'], 24, 6); P('pyl_r', (26, -66, 10), (26, -44, 10), 3, m['stal'], 12)
def brama_pola(n, x, s, w, h, mm, ml):      # brama z pola energii w miekkiej, organicznej oscieznicy; s = strona swiata (-1 przod, 1 tyl)
    loft(n+'_osc', [YZ(x+s*q, sklep((w+6)*k, (h+7)*k, .8)) for q, k in ((-6, 1.12), (1, 1.06), (4, .96))], m['stal'], True); loft(n+'_pole', [YZ(x+s*q, sklep(w, h, .8)) for q in (0, 4.8)], mm)
    for i in range(5):
        z = 5+i*(h-8)/4.6; y = w*max(.1, 1-(z/h)**2.2)**.5; B(n+'_pr%d' % i, x+s*4.6, x+s*5.6, -y, y, z, z+1.2, ml)
def zbiornik(x, y, r, z0, z1, ml, i=0):      # szklany zbiornik-kokon ze swiecacym pierscieniem
    walec('zb_st', x, y, r+1.6, z0, z0+6, m['stal'], 24, r+.4); elipsa('zb', (x, y, z0+6), (r, r, z1-z0-6), m['szj'] if i % 2 else m['szk'], 24, 12, 0); walec('zb_rd', x, y, r+.3, z0+13, z0+17, ml, 24)
    for q in (.5, 2.6, 4.7): rura('zb_z', [(x+(r+.6)*math.cos(q)*math.cos(a), y+(r+.6)*math.sin(q)*math.cos(a), z0+6+(z1-z0-5.4)*math.sin(a)) for a in np.linspace(0, 1.5, 7)], 1, m['jas'], 6)
def rdzen(x0, x1, z, r, ml, mo):      # rdzen energii w obreczach
    P('rdzen', (x0, 0, z), (x1, 0, z), r, ml, 16); n = 5
    for i in range(n): x = x0+2+(x1-x0-4)*i/(n-1); rura('rd_ob', [(x, (r+2.8)*math.cos(q), z+(r+2.8)*math.sin(q)) for q in np.linspace(0, 2*pi, 21)], 1.7, mo, 8)

def D_magazyn():
    w, h, e = 41, 66, .72
    for n, X in (('przod', [(-76, -66, .90), (-64, -54, 1.), (-52, -42, 1.)]), ('tyl', [(24, 34, 1.), (36, 46, 1.), (48, 58, .92)])): segmenty(n, w, h, X, e, (m['g1'], m['g2'], m['g3'])); loft(n+'_wn', [YZ(X[0][0]+3, sklep(w-5, h-5, e)), YZ(X[-1][1]-1, sklep(w-5, h-5, e))], m['ciem'])
    for s, x in ((-1, -72), (1, 56)):
        loft('czolo', [YZ(x+s*q, sklep(w*k, h*k, e)) for q, k in ((0, .92), (6, .88), (11, .76), (14, .58))], m['g1'], True); brama_pola('br', x+s*13, s, 17, 30, m['sw2'], m['sw'])
        pas_skl('ow_czolo', x+s*3 if s > 0 else x-7, x+7 if s > 0 else x-3, w*.89, h*.89, .3, .7, 0, 1.8, m['strona'], e, 14)
    loft('dno', [YZ(-46, sklep(40, 12, .6)), YZ(28, sklep(40, 12, .6))], m['g3'])
    for t in (-1, 1):
        rura('relsa', [(-46, t*14, 60), (-9, t*15, 63), (28, t*14, 60)], 2.6, m['g2'], 12); rura('relsa_s', [(-46, t*14, 62.6), (-9, t*15, 65.6), (28, t*14, 62.6)], 1, m['sw'], 8)
        for i in range(4):
            x = -36+i*18; szpon('zebro', x, t, [(0, 10, 63), (0, 26, 64), (0, 40, 54), (0, 49, 31), (0, 50, 10), (0, 47, 0)], [1.6, 3.2, 4.2, 3.8, 3, 4.2], m['g2']); rura('ow_zebro', [(x, t*31, 65), (x, t*39, 58.5), (x, t*44.6, 49)], [2.4, 3.4, 2.4], m['strona'], 10)
            if i < 3: zbiornik(x+9, t*32, 7.2, 10, 48, m['sw'], i)
    for i in range(4): x = -34+i*17; elipsa('jajo', (x, (4, -4, 3, -3)[i], 14), (8, 8, (20, 24, 17, 22)[i]), m['stal'] if i % 2 else m['g2']); elipsa('jajo_s', (x, (4, -4, 3, -3)[i], 14+(20, 24, 17, 22)[i]-1.2), (4, 4, 2.6), m['sw'])

def D_fabryka():
    w, h, e = 50, 80, .74
    X = [(-34, -20, .88), (-18, -4, .97), (-2, 12, 1.), (14, 28, 1.), (30, 44, .96)]; segmenty('hala', w, h, X, e, (m['g1'], m['g2'], m['g3'])); loft('hala_wn', [YZ(-30, sklep(39, 65, e)), YZ(-16, sklep(44, 72, e)), YZ(42, sklep(44, 72, e))], m['ciem'])
    for i, (x0, x1, s) in enumerate(X):      # szklane okna w luskach, po dwa na polac
        for a, b in ((.22, .40), (.60, .78)): pas_skl('szyba%d' % i, x0+3, x1-2.6, w*s+.6, h*s+.6, a, b, -1, 1, m['szk'], e, 8, True, w*s+2.6, h*s+2.6); pas_skl('odbl%d' % i, x0+4, x0+7.5, w*s+.8, h*s+.8, a+.02, a+.08, 0, 1.2, m['szj'], e, 4)
    loft('kuper', [YZ(44+q, sklep(w*k, h*k, e)) for q, k in ((0, .93), (7, .87), (12, .74))], m['g1'], True); loft('czolo', [YZ(-32-q, sklep(w*k, h*k, e)) for q, k in ((0, .86), (4, .82), (8, .7))], m['g3'], True); brama_pola('wyjazd', 55, 1, 24, 38, m['sw2'], m['sw'])
    rdzen(-30, 46, 87, 4.2, m['sw'], m['jas'])
    for i in range(5): x = -28+i*18; [rura('uchwyt', [(x, t*17, 76), (x, t*11, 86), (x, t*5, 91)], [3.4, 2.4, .7], m['g2'], 10) for t in (-1, 1)]
    for t in (-1, 1):
        for i in range(4):
            x = -11+i*16; szpon('zebro', x, t, [(0, 20, 84), (0, 34, 82), (0, 50, 68), (0, 63, 42), (0, 67, 16), (0, 62, 0)], [1.4, 3.2, 4.6, 4.2, 3.2, 4.6], m['g2']); rura('ow_z', [(x, t*36, 83.5), (x, t*45.5, 76.5), (x, t*52.6, 67)], [2.4, 3.8, 2.7], m['strona'], 10); elipsa('zeb_st', (x, t*63, 0), (7.5, 8.5, 6), m['stal'], 16, 6, 0)
    segmenty('gardlo', 29, 50, [(-54, -44, .98), (-66, -56, .94), (-77, -68, .88)], .74, (m['g2'], m['g1'], m['g3'])); loft('gardlo_wn', [YZ(-76, sklep(23, 40, .74)), YZ(-34, sklep(26, 45, .74))], m['ciem']); brama_pola('brama', -79, -1, 20, 34, m['sw2'], m['sw']); pas_skl('ow_warga', -79, -73, 26.4, 45, .3, .7, 0, 2.6, m['strona'], .74, 14)
    for t in (-1, 1): zbiornik(-45, t*13, 6.4, 44, 70, m['sw'], 1)
    zbiornik(26, -76, 10, 0, 30, m['sw'], 1); rura('przyb_r', [(26, -70, 6), (26, -60, 11), (26, -46, 12)], 4, m['stal'], 12)

def zebro_obr(n, x, w, h, r, mm, t0, t1, e=.8, k=16):      # obrecz jak szpon: gruba przy ziemi, cienka u gory
    pts = [(x, (w)*sg(math.cos(pi*q), e), h*abs(math.sin(pi*q))**e) for q in np.linspace(t0, t1, k)]; rura(n, pts, [r*(1-.62*abs(math.sin(pi*q))**2) for q in np.linspace(t0, t1, k)], mm, 10)
def E_magazyn():
    for n, s, x0, x1 in (('przod', 1, -88, -48), ('tyl', -1, 66, 28)):
        L = [YZ(x0+s*q, sklep(40*k, 63*k, .7)) for q, k in ((0, .62), (4, .82), (9, .94), (15, 1))]+[YZ(x1, sklep(40, 63, .7))]; loft(n, L, m['g1'], True)
        for q in (16, 27, 37): a, b = sorted((x0+s*q, x0+s*(q+2.4))); pas_skl(n+'_ob', a, b, 40, 63, 0, 1, -1, 2.6, m['jas'], .7, 28)
        a, b = sorted((x0+s*19.6, x0+s*21)); pas_skl(n+'_sw', a, b, 40, 63, 0, 1, -1, .9, m['sw'], .7, 28); a, b = sorted((x0+s*22, x0+s*26.4)); pas_skl('ow_'+n, a, b, 40, 63, .3, .7, 0, 1.8, m['strona'], .7, 14); brama_pola(n+'_br', x0+s*2, -s, 17, 31, m['sw2'], m['sw'])
    G('plyta', [(-52, -42), (32, -42), (32, 42), (-52, 42)], 0, 8, m['g3'], 1.4)
    for i in range(4):
        x = -38+i*18.6
        for t in (-1, 1): zbiornik(x, t*27, 7.6, 8, 50, m['sw_b'], i); elipsa('ow_zb', (x, t*27, 47), (4.6, 4.6, 5.4), m['strona'], 16, 6, 0)
        elipsa('jajo', (x, 0, 12), (7.6, 9, (18, 24, 16, 21)[i]), m['g2'] if i % 2 else m['stal']); elipsa('jajo_s', (x, 0, 12+(18, 24, 16, 21)[i]-1.2), (3.6, 4.4, 2.4), m['sw'])
    for x in (-29, -10, 9): zebro_obr('szpon', x, 46, 69, 4.6, m['g2'], 0, 1, .8, 25)
    P('rdzen', (-52, 0, 67), (32, 0, 67), 2.4, m['sw'], 12); [elipsa('wezel', (x, 0, 68), (4, 4.4, 4.4), m['jas'], 16, 8) for x in (-29, -10, 9)]

def E_fabryka():
    w, h, e = 47, 76, .74; X = [-32, -10, 12, 34, 56]
    loft('hala', [YZ(-32, sklep(w-2, h-2, e)), YZ(54, sklep(w-2, h-2, e))], m['ciem'])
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
    loft('czolo', [YZ(-32-q, sklep(w*k, h*k, e)) for q, k in ((0, .95), (4, .9), (8, .76))], m['g3'], True); loft('tyl', [YZ(54+q, sklep(w*k, h*k, e)) for q, k in ((0, .95), (4, .9), (7, .8))], m['g1'], True); brama_pola('wyjazd', 60, 1, 24, 38, m['sw2'], m['sw'])
    loft('sluza', [YZ(x, sklep(28*k, 46*k, .7)) for x, k in ((-82, .92), (-76, 1), (-30, 1))], m['g1'], True); [pas_skl('sl_ob', x, x+3, 28, 46, 0, 1, -1, 2.6, m['jas'], .7, 28) for x in (-75, -62, -50)]; pas_skl('sl_sw', -58, -56.6, 28, 46, 0, 1, -1, .9, m['sw'], .7, 28); pas_skl('ow_sl', -71, -63, 28, 46, .3, .7, 0, 1.9, m['strona'], .7, 14); brama_pola('brama', -82, -1, 20, 34, m['sw2'], m['sw'])
    for t in (-1, 1): zbiornik(-45, t*12, 6.2, 44, 68, m['sw_b'], 1)
    zbiornik(23, -78, 10, 0, 30, m['sw_b'], 1); rura('przyb_r', [(23, -72, 6), (23, -62, 11), (23, -46, 12)], 4, m['stal'], 12)
globals()[st+'_'+bud](); gotowe(SC, OUT, a[3] if len(a) > 3 else None)
