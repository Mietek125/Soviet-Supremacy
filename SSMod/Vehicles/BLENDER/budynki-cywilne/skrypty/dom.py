"""dom.py: zwykly dom mieszkalny, lekko futurystyczna rosyjska chalupa wielkosci skladu RU (obrys jak budynek 65)."""
from bryly import *
def buduj():
    bal, bal2, rdz = mat('bale', (134, 92, 54), .35, .12, (26, 1.3, .3)), mat('bale2', (116, 78, 46), .35, .12, (26, 1.3, .3)), mat('czolo_bala', (178, 134, 84), .25, .5)
    des, desj = mat('deski', (120, 86, 54), .3, .15), mat('deski_j', (152, 116, 74), .3, .15); rzez = mat('rzezba', (172, 178, 166), .3, .25); nieb = mat('okiennice', (62, 108, 142), .2, .3)
    bl, blj = mat('blacha', (70, 90, 76), .5, .07, None, .2, .45), mat('blacha_j', (96, 116, 98), .35, .2, None, .2, .45); cegla, kam = mat('cegla', (140, 74, 56), .35, .5), mat('kamien', (112, 110, 104), .4, .22)
    szkl, szy = mat('okno', (246, 190, 104), .15, .2, None, 0, .4, 0, .75), mat('szyba', (92, 130, 154), .3, .1, None, .2, .22, .05, .2); ogn, ram = mat('ogniwo', (30, 42, 78), .3, .3, None, .3, .25, .05, .1), mat('rama', (160, 172, 180), .15, .2, None, .3, .4)
    stal, ciem, strona = mat('stal', (128, 136, 140), .25, .2, None, .4, .4), mat('ciemny', (30, 24, 20), .2, .2), mat('ow_side', (200, 40, 40), .1, .3); wn = mat('wnetrze', (196, 134, 72), .3, .2, None, 0, .6, 0, .28); ene = mat('energia', (96, 226, 232), .06, .2, None, 0, .4, 0, 1.2)
    X0, X1, Y, ZF, ZS, ZK = -50, 42, 34, 9, 55, 96; q = Paczka()
    # podmurowka z zebrami jak w laboratoriach RU
    B('fundament', X0-5, X1+5, -Y-4, Y+4, 0, ZF, kam, 1.2)
    for x in np.arange(X0-2, X1+3, 6.2): [q.sc('fund_zebra', stal, 'y', t*(Y+4), t, x, x+2, -1, 1.1, 1, ZF-1.4) for t in (-1, 1)]
    B('sciany', X0+1, X1-1, -Y+1, Y-1, ZF, ZS, ciem)
    n = 8; h = (ZS-ZF)/n
    for i in range(n):      # zrab z bali: sciany na przemian, konce wystaja w naroznikach
        z = ZF+h*(i+.5); r = h*.54
        for t in (-1, 1):
            m_ = bal if (i+t) % 3 else bal2; P('bal%d' % i, (X0-5, t*Y, z), (X1+5, t*Y, z), r, m_, 12); [P('bal%d_cz' % i, (x, t*Y, z), (x+(.4 if x > 0 else -.4), t*Y, z), r*.8, rdz, 12) for x in (X0-5, X1+5)]
            x = X1 if t > 0 else X0; zz = z+h*.5 if i < n-1 else z; P('bal%d' % i, (x, -Y-5, zz), (x, Y+5, zz), r, bal2 if (i+t) % 3 else bal, 12); [P('bal%d_cz' % i, (x, s*(Y+5), zz), (x, s*(Y+5.4), zz), r*.8, rdz, 12) for s in (-1, 1)]
    def okno(n, os_, p, zn, u, z0, w, hh, okien=True):      # okno z rzezbiona rama (nalicznik) i okiennicami
        S = lambda nn, m, a, b, d0, d1, c, d: q.sc(n+nn, m, os_, p, zn, u+a, u+b, d0, d1, z0+c, z0+d)
        S('szkl', szkl, -w, w, 0, 3.4, 0, hh); S('rama', rzez, -w-2.4, -w, 0, 5, -2, hh+2); S('rama', rzez, w, w+2.4, 0, 5, -2, hh+2); S('rama', rzez, -w-4, w+4, 0, 6, -3.6, -1); S('rama', rzez, -w-4.4, w+4.4, 0, 6, hh, hh+2.6); S('rama', rzez, -w*.72, w*.72, 0, 5.4, hh+2.6, hh+4.8); S('rama', rzez, -w*.3, w*.3, 0, 5.4, hh+4.8, hh+6.8)
        S('szpr', rzez, -.5, .5, 3, 4.2, 0, hh); S('szpr', rzez, -w, w, 3, 4.2, hh*.6, hh*.6+1)
        if okien:
            for t in (-1, 1): a, b = sorted((t*(w+2.8), t*(w+8))); S('okiennica', nieb, a, b, 2, 4.4, -1.4, hh+1); [S('okiennica_l', rzez, a+1.2, b-1.2, 4.2, 4.8, c, c+1) for c in (3, 7.5, 12)]
    for t in (-1, 1): [okno('okno_', 'y', t*Y, t, u, 23, 5.8, 17) for u in (-34, -4, 26)]
    okno('okno_t', 'x', X0, -1, 14, 23, 5.4, 17); okno('okno_t', 'x', X0, -1, -14, 23, 5.4, 17); [okno('okno_p', 'x', X1, 1, t*24, 24, 4, 15, False) for t in (-1, 1)]
    # szczyty z pionowych desek i okienka strychu
    YE, ZE = Y+7, ZS-3; sp = (ZK-ZE)/YE; zd = lambda y: ZK-abs(y)*sp
    for x, s in ((X0, -1), (X1, 1)):
        for j in range(11): y0 = -Y+j*6; y1 = y0+5.6; a, b, c = zd(y0)-3, zd(y1)-3, zd((y0+y1)/2)-3; loft('szczyt', [[(xx, y0, ZS-1), (xx, y1, ZS-1), (xx, y1, b), (xx, (y0+y1)/2, max(c, a, b) if y0 < 0 < y1 else c), (xx, y0, a)] for xx in (x-1, x+2.2+(j % 2)*.5) ] if s > 0 else [[(xx, y0, ZS-1), (xx, y1, ZS-1), (xx, y1, b), (xx, (y0+y1)/2, max(c, a, b) if y0 < 0 < y1 else c), (xx, y0, a)] for xx in (x+1, x-2.2-(j % 2)*.5)], des if j % 3 else desj)
        q.sc('szczyt_gz', rzez, 'x', x, s, -Y-3, Y+3, 0, 4.4, ZS-1.6, ZS+1.4); okno('strych_', 'x', x+s*1.6, s, 0, 63, 4.4, 11, False)
    # dach z blachy na rabek
    XA, XB = X0-9, X1+9
    for t in (-1, 1):
        pol = lambda x0, x1, u0, u1, d0, d1: [[(x, t*YE*u, ZK-(ZK-ZE)*u+d) for u, d in ((u0, d0), (u1, d0), (u1, d1), (u0, d1))] for x in (x0, x1)]
        loft('dach', pol(XA, XB, 0, 1, -2, .8), bl)
        for x in np.arange(XA+1, XB, 6.55): loft('dach_rabek', pol(x-.5, x+.5, .02, 1.005, .6, 2.1), blj)
        [loft('dach_deska', pol(x, x+s*2.4, -.0, 1.05, -5, 2.6), rzez) for x, s in ((XA, -1), (XB, 1))]; loft('rynna', pol(XA-1, XB+1, 1, 1.04, -1.6, 1), stal)
        [loft('dach_zab', pol(x+s*.2, x+s*2, (j+.2)/9, (j+.75)/9, -7.4, -4.6), rzez) for x, s in ((XA, -1), (XB, 1)) for j in range(1, 9)]      # koronkowe zakonczenie wiatrownicy
        if t > 0: ogniwa = [(x, u) for x in (-46, -28, -10) for u in (.16, .53)]      # baterie sloneczne na jednej polaci
        else: ogniwa = [(x, .2) for x in (18,)]
        for x, u in ogniwa:
            loft('ogniwo_r', pol(x, x+16.6, u, u+.34, 2.2, 4), ram); loft('ogniwo', pol(x+1, x+15.6, u+.018, u+.322, 3.6, 4.4), ogn)
            [loft('ogniwo_l', pol(x+c, x+c+.5, u+.018, u+.322, 4, 4.65), ram) for c in (4.6, 8.2, 11.8)]; loft('ogniwo_l', pol(x+1, x+15.6, u+.163, u+.177, 4, 4.65), ram)
        x0, x1 = ((14, 34) if t > 0 else (-34, -8)); loft('swietlik_r', pol(x0-2, x1+2, .3, .74, 1, 4.6), stal); loft('swietlik', pol(x0, x1, .34, .7, 3, 5.2), szy); [loft('swietlik_s', pol(x, x+.8, .34, .7, 4, 5.8), stal) for x in np.linspace(x0, x1-.8, 4)]
    P('kalenica', (XA-2, 0, ZK+1), (XB+2, 0, ZK+1), 2.6, blj, 10); [P('ow_kal', (a, 0, ZK+1), (a+13, 0, ZK+1), 4, strona, 14) for a in (XA+5, -10, XB-18)]
    loft('konik', [[(XB+2+x, y, ZK+z) for x, z in ((-3, -4), (3, -5), (4, 2), (8, 6), (10, 5), (10.5, 8), (6.5, 12), (2, 11), (-1, 5))] for y in (-1.4, 1.4)], rzez, False, .4)      # drewniany konik na kalenicy
    # komin z cegly z metalowa nasada
    B('komin', -28, -17, -14, -4, 64, 104, cegla, .5); [q.b('komin_f', kam, -28.4, -16.6, -14.4, -3.6, z, z+.7) for z in (92, 96, 100)]; B('komin_g', -29.4, -15.6, -15.4, -2.6, 102, 105, kam, .5); walec('nasada', -22.5, -9, 4, 105, 109, stal, 18); walec('nasada_k', -22.5, -9, 6, 110.4, 113, stal, 18, 1.2); [P('nasada_n', (-22.5+3.4*c, -9+3.4*s, 108), (-22.5+3.4*c, -9+3.4*s, 111), .5, stal, 6) for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    talerz('talerz', (32, 14, 86), 9, (.5, .8, .75), ram, stal); P('talerz_n', (32, 12, 74), (32, 14, 86), .9, stal); antena('antena', -46, 0, ZK, 120, stal)
    # ganek z otwartymi drzwiami
    XG = X1+20; B('ganek_pod', X1, XG, -14, 14, 0, 9.4, des, .5); [q.b('ganek_d', desj, X1+3+j*3.4, X1+5.8+j*3.4, -14, 14, 9.2, 10) for j in range(5)]
    for j in range(3): B('schod', XG+j*3.6, XG+3.6+j*3.6, -9, 9, 0, 7-j*2.4, kam if j % 2 else desj, .4)
    for t in (-1, 1):
        for x in (X1+4, XG-2): P('ganek_s', (x, t*12, 9), (x, t*12, 38), 1.5, rzez, 8); walec('ganek_k', x, t*12, 2.4, 33, 36, nieb, 10); walec('ganek_k', x, t*12, 2.6, 9.6, 13, nieb, 10)
        P('ganek_p', (X1+3, t*12, 20), (XG-2, t*12, 20), 1, desj, 6); [P('ganek_t', (x, t*12, 10), (x, t*12, 20), .7, rzez, 6) for x in np.linspace(X1+6, XG-5, 4)]
        loft('ganek_dach', [[(x, t*17*u, 52-16*u+d) for u, d in ((0, -1), (1, -1), (1, 1), (0, 1))] for x in (X1-1, XG+3)], bl); [loft('ganek_r', [[(x+a, t*17*u, 52-16*u+d) for u, d in ((0, .8), (1, .8), (1, 1.9), (0, 1.9))] for a in (0, .8)], blj) for x in np.linspace(X1+3, XG+1, 5)]; loft('ganek_w', [[(x, t*17.6*u, 52.4-16*u+d) for u, d in ((0, -3.6), (1, -3), (1, 1.6), (0, 1.6))] for x in (XG+2.6, XG+4.4)], rzez)
    P('ganek_kal', (X1, 0, 52.6), (XG+4, 0, 52.6), 1.7, blj, 8); P('ow_gan', (XG-3, 0, 52.8), (XG+3, 0, 52.8), 2.8, strona, 12); loft('ganek_sz', [[(x, -14, 38), (x, 14, 38), (x, 0, 50)] for x in (XG-1, XG+.6)], nieb); walec('slonce', 0, 0, .1, 0, .1, rzez, 6)
    for a in np.linspace(.35, pi-.35, 7): P('slonko', (XG+1, 0, 39.5), (XG+1, 9.5*math.cos(a), 39.5+6.6*math.sin(a)), .5, rzez, 5)
    q.sc('drzwi_o', ciem, 'x', X1, 1, -6.4, 6.4, 0, 4, 10, 36); q.sc('drzwi_w', wn, 'x', X1, 1, -4.6, 4.6, 3.6, 4.3, 11, 34); q.sc('drzwi_r', rzez, 'x', X1, 1, -9, -6.2, 0, 5.4, 9.6, 38); q.sc('drzwi_r', rzez, 'x', X1, 1, 6.2, 9, 0, 5.4, 9.6, 38); q.sc('drzwi_r', rzez, 'x', X1, 1, -10, 10, 0, 6, 36, 39); q.b('drzwi_s', nieb, X1+5, X1+15, 7, 8.6, 10, 35); q.b('drzwi_s2', rzez, X1+7, X1+13, 6.7, 7.2, 14, 21); q.b('drzwi_s2', rzez, X1+7, X1+13, 6.7, 7.2, 24, 31)
    q.b('lampa_g', ene, XG-6, XG-1, -1.2, 1.2, 36, 37.4)
    # pompa ciepla i zbiornik z tylu, drewno i lawka pod oknami
    P('zbiornik', (X0-14, -24, 17), (X0-14, 14, 17), 9, stal, 22); [P('zb_obr', (X0-14, y, 17), (X0-14, y+2, 17), 9.7, ram, 22) for y in (-20, -6, 8)]; P('zb_sw', (X0-14, -1.6, 17), (X0-14, 1.6, 17), 9.4, ene, 22); [B('zb_st', X0-21, X0-7, y, y+4, 0, 10, kam) for y in (-20, 7)]; rura('zb_r', [(X0-14, 10, 25), (X0-14, 10, 33), (X0-9, 10, 37), (X0, 10, 37)], 1.7, ram); rura('zb_r', [(X0-14, -14, 25), (X0-14, -14, 30), (X0-9, -14, 32.5), (X0, -14, 32.5)], 1.7, cegla)
    for j in range(4):
        for i in range(9-j): P('drewno', (-22+i*4.4+j*2.2, -Y-12, 2.4+j*3.8), (-22+i*4.4+j*2.2, -Y-4.6, 2.4+j*3.8), 2.1, rdz if (i*j) % 3 else desj, 9)
    B('lawka', -16, 8, Y+7, Y+12, 8, 9.6, desj, .3); [B('lawka_n', x, x+2, Y+8, Y+11, 0, 8, des) for x in (-14, 4)]
    B('skrz_el', 36, 44, Y+4, Y+9, 12, 26, ram, .6); B('skrz_sw', 38, 42, Y+8.8, Y+9.6, 20, 22, ene); rura('kabel', [(40, Y+6, 26), (40, Y+6, 38), (40, Y+3, 43)], .8, ciem, 6)
    q.koniec()
