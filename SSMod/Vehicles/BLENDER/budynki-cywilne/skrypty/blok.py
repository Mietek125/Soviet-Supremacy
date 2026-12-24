"""blok.py: moskiewski blok z wielkiej plyty, lekko futurystyczny, wielkosci calego laboratorium RU (obrys jak budynek 77: dwa skrzydla i lacznik z wejsciem na +x)."""
from bryly import *
def buduj():
    pl, pl2, sz = mat('plyta', (158, 154, 140), .3, .09), mat('plyta2', (136, 134, 124), .3, .09), mat('szczelina', (72, 70, 66), .2, .2); coko, asf = mat('cokol', (92, 92, 88), .35, .2), mat('plac', (104, 104, 98), .35, .15)
    okn, cie, ram = mat('okno', (246, 196, 112), .15, .2, None, 0, .4, 0, .7), mat('szyba', (62, 88, 110), .35, .1, None, .2, .22, .05, .16), mat('rama', (178, 182, 176), .15, .3); balk = [mat('balkon%d' % i, k, .25, .3) for i, k in enumerate(((78, 122, 138), (170, 104, 72), (150, 154, 148)))]
    szk, stal, ciem, dach = mat('szklo_lacznika', (78, 128, 150), .3, .08, None, .2, .2, .05, .3), mat('stal', (128, 136, 140), .25, .2, None, .4, .4), mat('ciemny', (34, 36, 38), .2, .2), mat('papa', (78, 80, 80), .4, .12); ogn, strona, ene = mat('ogniwo', (30, 42, 78), .3, .3, None, .3, .25, .05, .1), mat('ow_side', (200, 40, 40), .1, .3), mat('energia', (84, 196, 206), .06, .2, None, 0, .4, 0, .8)
    ziel, mz, mc, mn = mat('zielen', (62, 98, 48), .5, .4), mat('mozaika_z', (216, 172, 74), .25, .8), mat('mozaika_c', (166, 62, 44), .25, .8), mat('mozaika_n', (52, 86, 118), .25, .8); wn = mat('wnetrze', (206, 160, 96), .3, .2, None, 0, .6, 0, .4); r = random.Random(4); q = Paczka()
    HP, Z0, X = 15.2, 9, 60
    B('plac', -66, 66, -76, 76, 0, 2, asf, .8)
    def skrzydlo(yc, n, s):      # s = zwrot elewacji zewnetrznej; dlugie elewacje w y, szczyty w x
        W = 21.5; ZT = Z0+n*HP; k = 'A' if s > 0 else 'B'; B('cokol', -X-1.2, X+1.2, yc-W-1.2, yc+W+1.2, 0, Z0, coko, .6); [q.sc('cokol_o', ciem, 'y', yc+t*(W+1.2), t, x-3, x+3, -1, .5, 3.4, 6.6) for t in (-1, 1) for x in (-50, -30, -10, 10, 30, 50)]
        for f in range(n):
            z = Z0+f*HP; F = '_%d%s' % (f, k); B('kond'+F, -X, X, yc-W, yc+W, z, z+HP, pl if f % 2 else pl2); q.b('spoina'+F, sz, -X-.35, X+.35, yc-W-.35, yc+W+.35, z-.45, z+.45)
            for t in (-1, 1):      # dlugie elewacje: 6 pol po 20, na przemian okna i loggie
                p = yc+t*W; S = lambda nn, m, a, b, d0, d1, c, d: q.sc(nn+F, m, 'y', p, t, a, b, d0, d1, z+c, z+d); zewn = t == s
                for i in range(6):
                    x = -50+i*20; S('spoina', sz, x-10.4, x-9.6, -1, .4, 0, HP)
                    if not zewn and abs(x) < 30: continue      # tu dochodzi lacznik
                    sw = lambda: okn if r.random() < .42 else cie
                    if i in (1, 4):      # loggie z kolorowa plyta, czesc oszklona
                        S('loggia', ciem, x-8.6, x+8.6, -.5, .5, 1, 13.6); S('okno', sw(), x-7, x-1, .4, 1, 2.4, 11.6); S('okno', sw(), x+1.4, x+7, .4, 1, 4.6, 11.6); S('balkon_p', pl, x-9, x+9, 0, 6.6, -.4, 1.2); bm = balk[(f+i) % 3 if zewn else 2]; S('balkon', bm, x-9, x+9, 5.6, 6.8, 1, 6.8); [S('balkon', bm, a, a+1, 0, 6.6, 1, 6.8) for a in (x-9, x+8)]
                        S('balkon_r', ram, x-9.2, x+9.2, 5.4, 7, 6.6, 7.5)
                        if r.random() < .45: S('oszkl', cie if r.random() < .6 else okn, x-8.6, x+8.6, .6, 6, 7.4, 13); [S('oszkl_r', ram, a, a+.8, 5.6, 6.5, 7.4, 13) for a in np.linspace(x-9, x+8.2, 5)]; S('oszkl_r', ram, x-9, x+9, 0, 6.7, 13, 14)
                    else:
                        for a in ((-7.6, -1.4), (1.8, 7.6)):
                            S('okno', sw(), x+a[0], x+a[1], .1, .8, 4.2, 11.6); S('okno_r', ram, x+a[0]-.8, x+a[1]+.8, 0, 1.4, 3.2, 4.2); S('okno_r', ram, x+a[0]-.6, x+a[1]+.6, 0, 1.1, 11.6, 12.3); S('okno_r', ram, x+sum(a)/2-.35, x+sum(a)/2+.35, .3, 1.3, 4.2, 11.6)
                        if r.random() < .22: S('klima', ram, x-2, x+2, 0, 3, .6, 3.4)
            for t in (-1, 1):      # szczyty: pion okien, reszta gladka pod mozaike
                S = lambda nn, m, a, b, d0, d1, c, d: q.sc(nn+F, m, 'x', t*X, t, yc+a, yc+b, d0, d1, z+c, z+d); S('spoina', sz, -.4, .4, -1, .4, 0, HP)
                if t < 0:
                    for c in (-11, 11): S('okno', okn if r.random() < .42 else cie, c-4, c+4, .1, .8, 4.2, 11.6); S('okno_r', ram, c-5, c+5, 0, 1.4, 3.2, 4.2); S('okno_r', ram, c-.4, c+.4, .3, 1.3, 4.2, 11.6)
        # dach: attyka, kolor strony na naroznikach, nadbudowka, baterie, wywietrzniki
        B('dach'+k, -X+1, X-1, yc-W+1, yc+W-1, ZT, ZT+1, dach); [q.b('attyka'+k, pl2, *a, ZT, ZT+5) for a in ((-X-1, X+1, yc-W-1, yc-W+1.6), (-X-1, X+1, yc+W-1.6, yc+W+1), (-X-1, -X+1.6, yc-W, yc+W), (X-1.6, X+1, yc-W, yc+W))]
        for t in (-1, 1): [q.sc('ow_att'+k, strona, 'x', t*X, t, yc+u*(W+1.6)-u*9, yc+u*(W+1.6), -2, 1.6, ZT+1.6, ZT+5.6) for u in (-1, 1)]; [q.sc('ow_att'+k, strona, 'y', yc+u*W, u, *sorted((t*(X-9), t*(X+1.6))), -2, 1.6, ZT+1.6, ZT+5.6) for u in (-1, 1)]; [q.sc('pion_sw'+k, ene, 'x', t*X, t, yc+u*(W-1.6)-.6, yc+u*(W-1.6)+.6, 0, .9, Z0+4, ZT-3) for u in (-1, 1)]
        return ZT, W
    ZA, W = skrzydlo(46, 7, 1); ZB, _ = skrzydlo(-46, 5, -1)
    # mozaika na szczycie wyzszego skrzydla (+x): slonce i rakieta
    def moz(n, m, pts, d): loft(n, [[(X+dd, 46+y, z) for y, z in pts] for dd in (-.5, d)], m)
    zc = Z0+HP*3.6; moz('moz_tlo', mn, [(-17, Z0+20), (17, Z0+20), (17, ZA-8), (-17, ZA-8)], .8); moz('moz_ram', ram, [(-18, Z0+18.6), (18, Z0+18.6), (18, Z0+20), (-18, Z0+20)], 1.4); moz('moz_ram', ram, [(-18, ZA-8), (18, ZA-8), (18, ZA-6.6), (-18, ZA-6.6)], 1.4)
    for i in range(9): a, b = pi*(i+.12)/9, pi*(i+.62)/9; moz('moz_pr', mz if i % 2 else mc, [(9*math.cos(a), Z0+20+9*math.sin(a)), (16.5*math.cos(a), Z0+20+24*math.sin(a)), (16.5*math.cos(b), Z0+20+24*math.sin(b)), (9*math.cos(b), Z0+20+9*math.sin(b))], 1.1)
    moz('moz_sl', mz, [(8*math.cos(a), Z0+20+8*math.sin(a)) for a in np.linspace(0, pi, 12)], 1.3)
    zr = ZA-14; moz('moz_rak', ram, [(-3.4, zr-26), (3.4, zr-26), (3.8, zr-12), (2.4, zr-4), (0, zr), (-2.4, zr-4), (-3.8, zr-12)], 1.5); moz('moz_rak', mc, [(-3.4, zr-26), (-8, zr-31), (-3.6, zr-17)], 1.4); moz('moz_rak', mc, [(3.4, zr-26), (8, zr-31), (3.6, zr-17)], 1.4); moz('moz_rak', mz, [(-2.4, zr-27), (2.4, zr-27), (0, zr-36)], 1.4); moz('moz_okno', mn, [(1.7*math.cos(a), zr-11+1.7*math.sin(a)) for a in np.linspace(0, 2*pi, 11)[:-1]], 1.9)
    for y, z in ((-12, -10), (11, -7), (-10, -26), (12, -22), (13, -36)): moz('moz_gw', mz, [((1.7 if j % 2 == 0 else .7)*math.sin(pi*j/4)+y, zr+z+(1.7 if j % 2 == 0 else .7)*math.cos(pi*j/4)) for j in range(8)], 1.3)
    # lacznik: oszklona klatka schodowa z winda, wejscie
    YL, XL, ZL = 26, 30, Z0+HP*4.5; B('lacz_c', -XL, XL-7, -YL, YL, 0, ZL, pl2); G('lacz_szk', [(XL-8, -19)]+[(XL-8+15*math.sin(a), -19*math.cos(a)) for a in np.linspace(.35, pi-.35, 9)]+[(XL-8, 19)], Z0+18, ZL-3, szk)
    ob = lambda w, d: [(XL-8, -19-d)]+[(XL-8+(15+d)*math.sin(a), -(19+d)*math.cos(a)) for a in np.linspace(.3, pi-.3, 13)]+[(XL-8, 19+d)]
    [G('lacz_p', ob(0, .9), z, z+1.4, ram) for z in np.arange(Z0+18, ZL-4, HP/2)]; G('lacz_g', ob(0, 2), ZL-3, ZL+2, pl); G('ow_lacz', ob(0, 2.7), ZL-1.6, ZL+.8, strona); [P('lacz_s', (XL-8+15.4*math.sin(a), -19.4*math.cos(a), Z0+18), (XL-8+15.4*math.sin(a), -19.4*math.cos(a), ZL-3), .7, ram, 6) for a in np.linspace(.35, pi-.35, 9)]
    B('lacz_d', -XL+1, XL-7, -YL+1, YL-1, ZL, ZL+1.4, dach); [q.sc('lacz_ok', okn if r.random() < .6 else cie, 'x', -XL, -1, y-4, y+4, .1, .9, Z0+f*HP+4, Z0+f*HP+12) for f in range(4) for y in (-14, 0, 14)]; [q.sc('lacz_or', ram, 'x', -XL, -1, y-5, y+5, 0, 1.5, Z0+f*HP+3, Z0+f*HP+4) for f in range(4) for y in (-14, 0, 14)]
    P('winda', (0, 0, ZL), (0, 0, ZA+13), 9, szk, 24); [walec('winda_o', 0, 0, 9.9, z, z+1.6, ram, 24) for z in np.arange(ZL+1, ZA+12, 9)]; walec('winda_d', 0, 0, 11, ZA+13, ZA+16, stal, 24, 8); walec('ow_winda', 0, 0, 11.2, ZA+10.6, ZA+13, strona, 24); walec('winda_s', 0, 0, 9.6, ZL, ZL+1, ene, 24)      # szklany szyb windy nad dachem lacznika
    B('pomost', -6, 6, 6, 27, ZA-10, ZA-2, szk, .4); [q.b('pomost_r', ram, -6.8, 6.8, y, y+1.2, ZA-10.8, ZA-1) for y in (9, 15, 21)]; B('pomost_d', -7, 7, 6, 27, ZA-2, ZA-.4, stal, .3); P('pomost2', (0, -8, ZB+4), (0, -27, ZB+4), 4.6, szk, 14); [P('pomost2_o', (0, -y, ZB+4), (0, -y-1.4, ZB+4), 5.4, ram, 14) for y in (11, 17, 23)]
    XW = XL-6; B('wej_b', XW-2, XW+15, -13, 13, 0, 24, pl, .6); q.sc('wej_c', ciem, 'x', XW+15, 1, -9, 9, -6, .3, 5, 23); q.sc('wej_w', wn, 'x', XW+15, 1, -7.6, 7.6, 0, .7, 5, 21.6); [q.sc('wej_dr', szk, 'x', XW+15, 1, *sorted((t*4.6, t*8.4)), .5, 2, 5, 21.6) for t in (-1, 1)]; [q.sc('wej_r', ram, 'x', XW+15, 1, *sorted((t*8.6, t*10)), 0, 2.6, 4, 23) for t in (-1, 1)]; q.sc('wej_r', ram, 'x', XW+15, 1, -10, 10, 0, 2.6, 21.6, 23.2)
    B('wej_da', XW+4, XW+27, -15, 15, 25, 27.6, stal, .6); B('ow_wej', XW+25.4, XW+27.8, -15.4, 15.4, 24.6, 28, strona, .3); B('wej_sw', XW+16, XW+24, -9, 9, 24.4, 25.1, ene); [P('wej_sl', (XW+24, t*13, 2), (XW+24, t*13, 25), 1.2, ram, 10) for t in (-1, 1)]; [B('wej_st', XW+15, XW+23-j*3.4, -11, 11, 2+j*1, 3+j*1, coko) for j in range(3)]
    # dachy
    def baterie(x0, nx, y0, ny, z):
        for i in range(nx):
            for j in range(ny): x, y = x0+i*13, y0+j*15; loft('bat_r', [[(x, y, z+3), (x+11.6, y, z+3), (x+11.6, y, z+4), (x, y, z+4)], [(x, y+10, z+10), (x+11.6, y+10, z+10), (x+11.6, y+10, z+11), (x, y+10, z+11)]], ram); loft('bat', [[(x+.9, y+.7, z+4), (x+10.7, y+.7, z+4), (x+10.7, y+.7, z+5), (x+.9, y+.7, z+5)], [(x+.9, y+9.4, z+9.8), (x+10.7, y+9.4, z+9.8), (x+10.7, y+9.4, z+10.9), (x+.9, y+9.4, z+10.9)]], ogn); P('bat_n', (x+5.8, y+9, z), (x+5.8, y+9, z+10), .8, stal, 6); q.b('bat_l', ram, x+5.5, x+6.1, y+4.6, y+5.2, z+7.4, z+8.6)
    baterie(-55, 3, 28, 2, ZA+1); B('masz', 6, 28, 36, 56, ZA, ZA+15, pl, .6); B('masz_d', 5, 29, 35, 57, ZA+15, ZA+17, dach, .4); q.sc('masz_o', cie, 'y', 36, -1, 10, 24, 0, .7, ZA+7, ZA+12); q.sc('masz_o', ciem, 'x', 28, 1, 42, 49, 0, .7, ZA+1, ZA+12); talerz('talerz', (17, 46, ZA+27), 11, (.55, -.6, .7), ram, stal); P('talerz_n', (17, 46, ZA+16), (17, 46, ZA+27), 1.4, stal); antena('antena', 48, 56, ZA, ZA+34, stal, ((.55, 7), (.72, 5), (.88, 3.4))); [walec('wyw', 40+i*8, 33, 2.4, ZA, ZA+7, stal, 12) or walec('wyw_k', 40+i*8, 33, 3.6, ZA+8, ZA+10, stal, 12, 1) for i in range(2)]
    B('ogrod', -54, -8, -64, -30, ZB+1, ZB+3, coko, .4); B('ogrod_z', -52.6, -9.4, -62.6, -31.4, ZB+2, ZB+4, ziel); q.b('ogrod_s', ram, -34, -31, -62.6, -31.4, ZB+3, ZB+4.3)
    for i in range(12): x, y, a = r.uniform(-50, -12), r.uniform(-60, -34), r.uniform(2.6, 4.6); obrotowa('krzak', x, y, [(a*math.cos(t)+.05, ZB+4+a*.8+a*math.sin(t)) for t in np.linspace(-1.2, 1.5, 7)], ziel, 10)
    baterie(4, 4, -62, 1, ZB+1); B('masz2', 14, 32, -44, -30, ZB, ZB+11, pl2, .6); walec('zb_wody', 46, -37, 7, ZB+2, ZB+15, stal, 22); walec('zb_wody_d', 46, -37, 7.4, ZB+15, ZB+18, ram, 22, 1); [walec('zb_ob', 46, -37, 7.6, ZB+z, ZB+z+1.2, ram, 22) for z in (4, 11)]; antena('antena', -56, -30, ZB, ZB+20, stal)
    # otoczenie: lawki, drzewka, rura cieplownicza
    for x, y in ((-46, 0), (-60, 12), (-58, -14), (58, 20), (58, -20)): P('pien', (x, y, 2), (x, y, 10), 1.1, mat('pien', (92, 68, 46), .3, .3) if 'pien' not in bpy.data.materials else bpy.data.materials['pien'], 7); [obrotowa('korona', x, y, [(a*math.cos(t)+.05, z+a*.9*math.sin(t)) for t in np.linspace(-1.4, 1.5, 7)], ziel, 11) for a, z in ((6, 13), (4.2, 19))]
    rura('cieplo', [(-X, 60, 4), (-X-5, 60, 4), (-X-5, 60, 12), (-X-5, -60, 12), (-X-5, -60, 4), (-X, -60, 4)], 1.9, ram, 10); [q.b('cieplo_p', coko, -X-7, -X-3, y, y+2, 2, 10) for y in (-40, -14, 14, 40)]
    q.koniec()
