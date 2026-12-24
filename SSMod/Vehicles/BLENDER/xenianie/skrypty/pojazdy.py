"""pojazdy.py -- <katalog> <pojazd> <typ> [plik.blend]: 5 podwozi Xenian. pojazd: lw mh morph ht heavyt; typ: pod, comb/solar/siber (silnik), man/comp (sterowanie), nazwa kola, calosc.
Punkty zaczepienia i wymiary wziete z oryginalow (punkty_oryg.py). DUZY=1 = zblizenia, SIL i STER wybieraja silnik i sterowanie."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from styl import *; from opisy import *
Zm = 9.      # ziemia
def fotel(x, z, w=5): kl('Kab_dno', x-6, x+7, -w, w, z-9, z-7.6, m['cie']); kl('Kab_fotel', x-6, x-3.4, -w*.7, w*.7, z-8, z+2.4, m['gum'], .8)
def cokol(x, z0, z1, r=8.5):      # podstawa broni: ramiona broni schodza do punktu zaczepienia, wiec waska
    os_z('Cokol', [(r+1.4, z0-2), (r+1, z0+1), (r-1, (z0+z1)/2), (r-1.6, z1-1), (r-2.4, z1), (0, z1)], m['g3'], x); os_z('Cokol_ob', [(r-1.2, z1-2.2), (r, z1-2), (r, z1-.8), (r-2, z1-.4)], m['jas'], x)
def blotnik(n, x, y0, y1, r, a0, a1, z, mat, gr=1.6, fio=True):      # luk nad kolem
    A = np.radians(np.linspace(a0, a1, 11)); pr = [(x+(r+gr)*math.cos(q), z+(r+gr)*math.sin(q)) for q in A]+[(x+r*math.cos(q), z+r*math.sin(q)) for q in A[::-1]]; k = len(pr)
    sek = [[(p, y, h) for p, h in pr] for y in sorted((y0, y1))]; bryla(n, sek, mat, .3, True)
    if fio: y = max(y0, y1, key=abs); rura(n+'_s', [(x+(r+gr)*math.cos(q), y, z+(r+gr)*math.sin(q)) for q in A[2:9]], .55, m['fio'])
def lampy(x, y, z):
    for s in (-1, 1): os_x('Lampa%d' % s, [(0, -2.4), (1.6, -2), (2, 0), (1.7, .7), (0, .7)], m['jas'], x, s*y, z, 12); os_x('Lampa_s%d' % s, [(1.4, .7), (0, 1.)], m['cyj'], x, s*y, z, 12)
# ================= lekki trojkolowiec =================
def lw_pod():
    S = [kad(-27, 3, 7, 4, 15, 19, 23, 25), kad(-20, 6, 11.5, 7, 13, 18, 24, 27.4), kad(-6, 7, 12, 8, 12, 17, 23, 26), kad(8, 5, 9, 6, 12.6, 16.5, 21.5, 24), kad(19, 2.6, 5, 3, 15, 18, 21, 22.6), kad(24, 1.4, 2.6, 1.6, 17, 19, 20.6, 21.4)]
    bryla('Kadlub', S, m['g1'], .8, True)
    for i, j in ((2, 3), (4, 5)): pass
    for s, (a, b) in ((-1, (2, 3)), (1, (5, 4))): plyta('ow_bok%d' % s, S[2:5], a, b, .12, .8, m['str'], .7); plyta('Pas%d' % s, S[1:5], (1 if s < 0 else 6), (2 if s < 0 else 5), .1, .6, m['g2'], .8)
    kl('Kab_otw', -1.5, 10, -5, 5, 22, 24.6, m['cie'], .3); fotel(4, 24, 4.4)
    rura('Kab_rama', [(-1, -6, 25), (4, -6.6, 25.4), (10, -5, 24), (12, 0, 23.6), (10, 5, 24), (4, 6.6, 25.4), (-1, 6, 25)], .9, m['jas'])
    for s in (-1, 1):
        rura('Widelec%d' % s, [(17, s*3, 20), (24, s*5, 23.5), (31, s*4.7, 25), (33.5, s*4.6, 21), (32, s*4.6, Zm+9.6)], [1.6, 1.8, 1.5, 1.4, 1.5][0], m['stal']); rura('Wahacz%d' % s, [(-12, s*9, 17), (-14, s*13, 19), (-15.5, s*18, Zm+12)], 1.9, m['stal'])
        rura('Zebro%d' % s, [(-24, s*5, 25), (-20, s*13, 29.6), (-14, s*17, 30), (-6, s*17, 27), (2, s*13.5, 21), (6, s*10, 17)], 1.4, m['g2']); os_x('Zbiornik%d' % s, [(0, -6), (2, -5.6), (2.7, -4), (2.7, 4), (2, 5.6), (0, 6)], m['braz'], -4, s*12.2, 16, 14); os_x('Zb_ob%d' % s, [(2.6, -1), (3.1, -.8), (3.1, .8), (2.6, 1)], m['str'], -4, s*12.2, 16, 14)
        blotnik('Blotnik%d' % s, -15.5, s*17.6, s*26, 14.6, 40, 150, Zm+12, m['g1'])
    blotnik('Blotnik_p', 32, -3.4, 3.4, 11.6, 50, 150, Zm+9.6, m['g2'], 1.4, False); lampy(25.4, 3.6, 26.4); cokol(-16, 26.5, 31.2, 7)
# ================= sredni poduszkowiec =================
def obrys_p(l0, l1, w, n=36, ex=.42):      # zaokraglony prostokat
    o = []; cx = (l0+l1)/2; a = (l1-l0)/2
    for i in range(n): t = 2*math.pi*i/n; c, s = math.cos(t), math.sin(t); o.append((cx+a*math.copysign(abs(c)**ex, c), w*math.copysign(abs(s)**ex, s)*(1-.16*max(0, c))))
    return o
def mh_pod():
    P = obrys_p(-42, 43, 31); W = lambda k, z: [(.5+(x-.5)*k, y*k, z) for x, y in P]
    bryla('Fartuch', [W(.93, Zm), W(1.0, Zm+2), W(1.03, Zm+5), W(1.0, Zm+8), W(.95, Zm+9.4)], m['gum'], 0, True)
    D = [0]; [D.append(D[-1]+math.dist(P[i], P[(i+1) % 36])) for i in range(36)]; Q = P+P[:1]
    for i in range(40): s = D[-1]*i/40; j = max(k for k in range(36) if D[k] <= s); f = (s-D[j])/(D[j+1]-D[j]); p = [Q[j][k]+(Q[j+1][k]-Q[j][k])*f for k in (0, 1)]; rura('Fald%d' % i, [(.5+(p[0]-.5)*k, p[1]*k, z) for k, z in ((.955, Zm+.6), (1.025, Zm+2.4), (1.055, Zm+5), (1.02, Zm+8.2))], .8, m['cie'], ostry=1)
    bryla('Rant', [W(.99, Zm+8.6), W(1.01, Zm+9.4), W(1.01, Zm+10.8), W(.97, Zm+11.6)], m['stal'], 0, True); bryla('Poklad', [W(.96, Zm+10), W(.95, Zm+12.4), W(.9, Zm+13.4)], m['g3'], 0, True)
    S = [kad(-30, 12, 13, 9, 20, 24, 29, 31), kad(-18, 12, 14, 10, 20, 24, 29.6, 32), kad(2, 12, 15, 10, 20, 24, 29, 31.6), kad(16, 11, 15, 9, 20, 23, 26.6, 28.6), kad(32, 9, 12, 7, 20, 21.6, 23.4, 24.6), kad(38, 7, 9, 5, 20, 20.8, 21.6, 22.2)]
    bryla('Kadlub', S, m['g1'], .8, True)
    for s, (a, b) in ((-1, (2, 3)), (1, (5, 4))): plyta('ow_maska%d' % s, S[3:5], a, b, .1, .9, m['str'], .7); plyta('Bok%d' % s, S[1:4], (1 if s < 0 else 6), (2 if s < 0 else 5), .1, .8, m['g2'], .8)
    plyta('Maska', S[3:6], 3, 4, .3, .7, m['g2'], .9); belka('Maska_s', (17, 0, 29.6), (32, 0, 25.6), 1.1, .6, m['fio'])
    kl('Kab_otw', -3, 9.6, -6, 6, 28, 31.9, m['cie'], .3); fotel(2.6, 31.6, 5.2); rura('Kab_rama', [(-3, -7, 32.4), (3, -7.6, 32.6), (9.6, -6, 31.4), (11.6, 0, 30.6), (9.6, 6, 31.4), (3, 7.6, 32.6), (-3, 7, 32.4)], .9, m['jas'])
    for s in (-1, 1):
        x, y = 1, s*22.; torus('Kanal%d' % s, 8.3, 1.5, 0, m['jas'], M.Translation((x, y, 24.4)), 28); os_z('Kanal_w%d' % s, [(8.2, 21), (8.2, 25)], m['cie'], x, y); os_z('Kanal_d%d' % s, [(0, 21.4), (8.2, 21.4)], m['cie'], x, y); kl('Kanal_z%d' % s, x-8.6, x+8.6, y-.5, y+.5, 25, 25.8, m['stal'], 0); torus('Kanal_f%d' % s, 9.9, .5, 0, m['fio'], M.Translation((x, y, 23.4)), 28)
        x, y, z = -31., s*18., 33.; os_x('Tunel%d' % s, [(9.2, -5), (10.6, -4.4), (11, 0), (10.4, 5), (9.4, 5.6), (9.2, 5), (9.2, -5)], m['g2'], x, y, z, 26); os_x('Tunel_ob%d' % s, [(10.9, 1), (11.6, 1.2), (11.6, 3), (10.8, 3.2)], m['str'], x, y, z, 26); belka('Tunel_n%d' % s, (x+3, y, 21), (x+2, y, 24), 7, 5, m['stal']); belka('Tunel_k%d' % s, (x+4, y-9, z), (x+4, y+9, z), 1.2, 1, m['stal'], 0); belka('Ster%d' % s, (x-7.5, y, z-8.6), (x-7.5, y, z+8.6), 5, .9, m['g1'], 0)
    lampy(35, 6.6, 25.4); cokol(-13, 31, 37, 8)
# ================= lekki morphling =================
def morph_pod():
    S = [kad(-33, 6, 8, 6, 20, 23, 27, 28.6), kad(-26, 9, 12, 8, 17, 22, 28.6, 31), kad(-8, 10, 13, 8.6, 16, 21, 28, 31), kad(9, 9, 12, 7, 16, 20, 25, 27.6), kad(24, 6, 9, 5, 17.4, 20, 22.6, 24), kad(33, 3, 5, 3, 19, 20, 21, 21.6)]
    bryla('Kadlub', S, m['g1'], .9, True)
    for s, (a, b) in ((-1, (2, 3)), (1, (5, 4))): plyta('ow_bok%d' % s, S[3:5], a, b, .1, .85, m['str'], .7); plyta('Pas%d' % s, S[1:4], (1 if s < 0 else 6), (2 if s < 0 else 5), .1, .7, m['g2'], .8)
    kl('Kab_otw', -2.6, 9, -5.4, 5.4, 26, 31.2, m['cie'], .3); fotel(3, 30, 4.8); rura('Kab_rama', [(-2.6, -6.6, 31.6), (3, -7, 31.4), (9, -5.4, 29), (10.6, 0, 28), (9, 5.4, 29), (3, 7, 31.4), (-2.6, 6.6, 31.6)], .9, m['jas']); plyta('Maska', S[3:6], 3, 4, .34, .66, m['g2'], .9); belka('Maska_s', (12, 0, 28), (25, 0, 24.8), 1.1, .6, m['fio'])
    for s in (-1, 1):
        for x in (19, -19): os_y('Piasta%d%d' % (s, x), [(0, -4), (3.4, -4), (3.4, 5), (2.2, 6), (0, 6)], m['stal'], x, s*15.6, Zm+10); belka('Wahacz%d%d' % (s, x), (x*.62, s*8, 21), (x, s*15, Zm+10), 5, 3.2, m['stal']); rura('Szpon%d%d' % (s, x), [(x*.5, s*9, 26.6), (x*.72, s*15, 30.4), (x, s*20.4, 31), (x*1.24, s*24, 27.6)], 2., m['g2'], ostry=.4)
    lampy(30, 3.4, 23.2); cokol(-14, 30, 36, 7.6); kl('Tyl', -36, -32, -7, 7, 20.6, 26, m['stal'])
# ================= sredni polgasienicowy =================
def ht_pod():
    S = [kad(-40, 9, 12, 9, 18, 22, 27.4, 29.6), kad(-32, 11, 14, 10, 15, 21, 28.6, 31), kad(-10, 11, 14.6, 10, 14, 20.6, 28.6, 31.4), kad(5, 11, 15, 10, 14, 20, 27.6, 30.4), kad(20, 10, 14, 8, 15, 19.6, 24.4, 26.8), kad(37, 8, 11, 6, 16.6, 18.6, 20.8, 22), kad(41, 7, 9, 5, 17.4, 18.4, 19.6, 20.2)]
    bryla('Kadlub', S, m['g1'], .8, True)
    for s, (a, b) in ((-1, (2, 3)), (1, (5, 4))): plyta('ow_maska%d' % s, S[4:6], a, b, .1, .92, m['str'], .7); plyta('Bok%d' % s, S[1:5], (1 if s < 0 else 6), (2 if s < 0 else 5), .15, .8, m['g2'], .8); plyta('Ramie%d' % s, S[1:3], a, b, .1, .85, m['g2'], .8)
    plyta('Maska', S[4:7], 3, 4, .32, .68, m['g2'], .9); belka('Maska_s', (21, 0, 27.8), (36, 0, 23.2), 1.1, .6, m['fio'])
    kl('Kab_otw', -.6, 12, -6.2, 6.2, 26, 31.2, m['cie'], .3); fotel(5, 30.8, 5.4); rura('Kab_rama', [(-.6, -7.4, 31.8), (6, -7.8, 31.4), (12, -6.2, 29.6), (14, 0, 28.8), (12, 6.2, 29.6), (6, 7.8, 31.4), (-.6, 7.4, 31.8)], .9, m['jas'])
    kl('Zderzak', 40, 43.6, -12.5, 12.5, 15.6, 19, m['jas'], .8); kl('Os_p', 21, 25, -17, 17, Zm+8.6, Zm+12, m['cie'])
    for s in (-1, 1):
        blotnik('Blotnik%d' % s, 23, s*14.4, s*26.6, 13.2, 28, 158, Zm+10.6, m['g1']); bok('Os_t%d' % s, [(-25, 13), (-13, 13), (-15, 24), (-23, 24)], s*12, s*17, m['stal'])
        bok('Pokrywa%d' % s, [(-39, 28.6), (-36, 31), (-5, 31), (1, 27), (0, 25.6), (-6, 29.2), (-36, 29.2), (-38.6, 27.2)], s*13, s*27.6, m['g1'], .4); belka('Pokr_s%d' % s, (-35, s*27.8, 30.2), (-6, s*27.8, 30.2), .6, .9, m['fio'], 0); bok('ow_pokr%d' % s, [(-28, 30.8), (-28, 31.7), (-14, 31.7), (-14, 30.8)], s*17, s*25, m['str'], .2)
    lampy(38.6, 7, 23); cokol(-12, 31, 37, 8.4)
# ================= ciezki gasienicowy =================
def heavyt_pod():
    S = [kad(-60, 12, 16, 12, 16, 22, 30, 32.4), kad(-48, 14, 18, 13, 14, 22, 32, 35), kad(-18, 14, 18, 13, 13, 21, 32, 35.4), kad(0, 14, 18, 12, 13, 21, 30.6, 33.6), kad(20, 13, 17, 10, 14, 20, 26.6, 28.8), kad(42, 11, 14, 8, 16, 19, 21.8, 23), kad(48, 9, 12, 7, 17, 18.6, 20, 20.6)]
    bryla('Kadlub', S, m['g1'], .9, True)
    for s, (a, b) in ((-1, (2, 3)), (1, (5, 4))):
        plyta('ow_maska%d' % s, S[4:6], a, b, .1, .9, m['str'], .8); plyta('Ramie%d' % s, S[1:4], a, b, .1, .85, m['g2'], .9)
        bok('Blotnik%d' % s, [(-64, 27), (-60, 32.6), (0, 32.6), (20, 30.4), (38, 26), (49, 19), (47.4, 17.6), (37, 24.2), (19.4, 28.6), (0, 30.8), (-59, 30.8), (-62.6, 26)], s*16.6, s*34, m['g1'], .5)
        for x in (-46, -22): z0 = 33; kl('Szew%d%d' % (s, x), x, x+1.2, s*17.4, s*33.6, z0-1.2, z0+.1, m['cie'], 0)
        bok('ow_bl%d' % s, [(-40, 32.4), (-40, 33.4), (-27, 33.4), (-27, 32.4)], s*20, s*31, m['str'], .2); belka('Bl_s%d' % s, (-58, s*34.2, 31.7), (0, s*34.2, 31.7), .6, 1, m['fio'], 0); belka('Bl_s2%d' % s, (2, s*34.2, 31.4), (20, s*34.2, 29.4), .6, 1, m['fio'], 0)
        kl('Hak%d' % s, 46, 52, s*9-1.6, s*9+1.6, 16, 20.4, m['jas'], .6); os_x('Skrzynia%d' % s, [(0, -8), (2.2, -7.4), (2.8, -6), (2.8, 6), (2.2, 7.4), (0, 8)], m['braz'], -9, s*25.4, 34.4, 14)
    plyta('Maska', S[4:7], 3, 4, .3, .7, m['g2'], 1.); belka('Maska_s', (21, 0, 30), (41, 0, 24.4), 1.2, .6, m['fio'])
    kl('Kab_otw', 2, 15.6, -6.8, 6.8, 26, 34, m['cie'], .3); fotel(8, 33, 5.8); rura('Kab_rama', [(1.6, -8, 34.8), (8, -8.4, 34), (15.6, -6.8, 31.6), (17.6, 0, 30.6), (15.6, 6.8, 31.6), (8, 8.4, 34), (1.6, 8, 34.8)], 1., m['jas'])
    bok('Taran', [(44, 13), (50, 14.6), (51.4, 17.4), (48, 20.6), (44, 20)], -15, 15, m['stal'], .8); lampy(46.6, 9.4, 23.4); cokol(-22, 35, 43.6, 10.6)
# ================= silniki =================
def silnik(p, t):
    x, z, w = SILNIK[p]      # tyl kadluba: srodek x, wysokosc dachu, polszerokosc
    if t == 'solar':
        for s in (-1, 1):
            grupa(lambda: (kl('E_panel', -11, 11, -.8, 13, 0, 1.2, m['stal'], .3), [kl('E_ogn%d%d' % (i, j), -10+i*5.1, -5.6+i*5.1, .2+j*6.2, 5.8+j*6.2, 1, 1.7, m['szk'], .2) for i in range(4) for j in (0, 1)]), M.Translation((x, s*w*.5, z+4)) @ M.Rotation(s*math.radians(24), 4, 'X') @ M.Diagonal((1, s, 1, 1)))
        belka('E_maszt', (x, 0, z-3), (x, 0, z+5), 6, w*1.2, m['stal']); return
    if p == 'heavyt':      # jak w rosyjskim ciezkim: blok na rufie, stojace tlumiki i rura miedzy nimi
        bok('E_blok', [(-68, 17), (-70, 26), (-66, 34), (-52, 37), (-46, 34.6), (-46, 17)], -14, 14, m['g3'], 1.2); [kl('E_zebro%d' % i, -65+i*3.6, -63.2+i*3.6, -10.5, 10.5, 34, 37.8, m['lufa'], .3) for i in range(5)]
        for s in (-1, 1):
            if t == 'comb': os_z('E_tlumik%d' % s, [(0, 24), (3, 24.4), (4.2, 26), (4.2, 38), (3.4, 40), (2.2, 41), (2.2, 47), (2.7, 47.4), (2.7, 48.6), (1.7, 48.8), (1.5, 45), (0, 45)], m['stal'], -67, s*18.4); os_z('E_tl_ob%d' % s, [(4.1, 30), (4.9, 30.2), (4.9, 32), (4.1, 32.2)], m['str'], -67, s*18.4)
            else: os_z('E_kap%d' % s, [(4.4, 24), (4.6, 26), (3.4, 27), (0, 27)], m['stal'], -67, s*18.4); os_z('E_syb%d' % s, [(3.4, 26.6), (3.6, 32), (3, 38), (1.6, 40.6), (0, 41.4)], m['syb'], -67, s*18.4); [torus('E_p%d%d' % (s, k), 3.9, .8, 0, m['jas'], M.Translation((-67, s*18.4, h)), 20, 8) for k, h in enumerate((30, 35.4))]
        rura('E_rura', [(-67, -17, 26), (-73, -10, 25), (-74, 0, 25), (-73, 10, 25), (-67, 17, 26)], 2., m['lufa']); return
    bok('E_blok', [(x-9, z-8), (x-10, z-3), (x-7, z+2), (x+4, z+3), (x+7, z-1), (x+7, z-8)], -w, w, m['g3'], 1.)
    if t == 'comb':
        for i in range(3):
            for s in (-1, 1): belka('E_cyl%d%d' % (i, s), (x-5+i*4, s*w*.2, z+1.6), (x-5+i*4, s*w*.95, z+4.6), 2.8, 2.6, m['stal'], .5)
        for s in (-1, 1): rura('E_wydech%d' % s, [(x+3, s*w, z+2), (x-2, s*(w+2.4), z+1), (x-8, s*(w+2.2), z-1), (x-13, s*(w+1), z+1.4)], 1.7, m['braz'])
    else:
        for i in range(3): elipsoida('E_syb%d' % i, (x-5+i*4.6, 0, z+2.8), (2.1, w*.55, 3.2), m['syb'])
        for i in range(4): rura('E_zeb%d' % i, [(x-7.4+i*4.6, -w*.9, z+1), (x-7.4+i*4.6, -w*.5, z+5.6), (x-7.4+i*4.6, w*.5, z+5.6), (x-7.4+i*4.6, w*.9, z+1)], .9, m['jas'])
# ================= sterowanie =================
def sterowanie(p, t):
    x, z, w = KABINA[p]
    if t == 'man':      # odkryta kabina: owiewka i drazki
        bryla('C_owiewka', [[(x+7.4, y, z-1.6), (x+4.8+abs(y)*-.12, y*.92, z+4.6), (x+4.2+abs(y)*-.12, y*.92, z+4.6), (x+6.4, y, z-1.6)] for y in (-w, -w*.5, 0, w*.5, w)], m['szk'], 0); rura('C_owr', [(x+4.6-abs(y)*.12, y*.92, z+4.8) for y in (-w, -w*.5, 0, w*.5, w)], .6, m['jas'])
        for s in (-1, 1): pret('C_drazek%d' % s, (x+3, s*1.8, z-5), (x+2, s*2.2, z-.6), .5, m['jas'])
    else:      # zamknieta oslona z czujnikiem
        elipsoida('C_oslona', (x+.6, 0, z-1.6), (7.6, w+1, 6.2), m['g2']); rura('C_pas', [(x+.6, -w-.8, z-.6), (x+.6, -w*.55, z+3.8), (x+.6, 0, z+5.), (x+.6, w*.55, z+3.8), (x+.6, w+.8, z-.6)], .8, m['jas']); elipsoida('C_oko', (x+5.6, 0, z+1), (2.8, 3.2, 2.4), m['cyj']); pret('C_antena', (x-4, -2.4, z+2), (x-5.4, -2.8, z+11), .4, m['jas'], 6); kula('C_ant_k', (x-5.4, -2.8, z+11.4), .9, m['fio'])
# ================= kola (wlasny uklad: ziemia z=0) =================
def kolo(r, sz, faza, n=14, strona=False):      # faza 0..1 = przesuniecie o jeden klocek bieznika
    h = sz/2; os_y('Opona', [(r*.62, -h), (r*.86, -h), (r-1, -h*.8), (r-.7, 0), (r-1, h*.8), (r*.86, h), (r*.62, h)], m['gum'], 0, 0, r, 30); d = 2*math.pi/n
    for i in range(n):
        for s in (-1, 1): klocek('Klocek%d%d' % (i, s), -1.1, 1.1, *sorted((s*.2, s*h*.98)), r-1.5, r, m['str'] if strona and i % 2 else m['gum'], M.Translation((0, 0, r)) @ M.Rotation(d*(i+faza*1.+(.25 if s > 0 else -.25)), 4, 'Y'), .3)
    os_y('Felga', [(0, -h*.62), (r*.3, -h*.7), (r*.42, -h*.5), (r*.6, -h*.95), (r*.68, -h*1.0), (r*.68, h*1.0), (r*.6, h*.95), (r*.42, h*.5), (r*.3, h*.7), (0, h*.62)], m['g2'], 0, 0, r, 26)
    for s in (-1, 1):
        os_y('Kapsel%d' % s, [(0, -.5), (r*.13, -.4), (r*.13, .4), (0, .5)], m['fio'], 0, s*h*.74, r, 14)
        for k in range(5): t = 2*math.pi*k/5+d*faza; belka('Szpr%d%d' % (s, k), (r*.24*math.sin(t), s*h*.72, r+r*.24*math.cos(t)), (r*.62*math.sin(t), s*h*.86, r+r*.62*math.cos(t)), 1.2, 1.7, m['jas'], .2)
def tasma(pts, sz, faza, skok0, mat, gr=2.6):      # ogniwa po zamknietej lamanej (x, z)
    P2 = [V(p) for p in pts]; dl = [(P2[(i+1) % len(P2)]-P2[i]).length for i in range(len(P2))]; L = sum(dl); N = round(L/skok0); sk = L/N
    for i in range(N):
        s = (i+faza)*sk % L; j = 0
        while s > dl[j] and j < len(dl)-1: s -= dl[j]; j += 1
        t = (P2[(j+1) % len(P2)]-P2[j]).normalized(); q = P2[j]+t*s; klocek('Ogniwo%02d' % i, -sk*.42, sk*.42, -sz/2, sz/2, -gr*.6, gr*.4, mat, M.Translation((q.x, 0, q.y)) @ M.Rotation(-math.atan2(t.y, t.x), 4, 'Y'), .5)
        if mat is m['gum']: klocek('Zab%02d' % i, -sk*.16, sk*.16, -sz*.46, sz*.46, -gr*.6-.6, -gr*.5, m['lufa'], M.Translation((q.x, 0, q.y)) @ M.Rotation(-math.atan2(t.y, t.x), 4, 'Y'), 0)
def gladz(pts, n=2):
    P2 = [V(p) for p in pts]
    for _ in range(n): P2 = [r for i in range(len(P2)) for r in (P2[i]*.78+P2[(i+1) % len(P2)]*.22, P2[i]*.22+P2[(i+1) % len(P2)]*.78)]
    return P2
def rolka(n, x, z, r, sz, faza=0, mat=None): os_y(n, [(0, -sz/2), (r*.5, -sz/2), (r*.6, -sz*.4), (r, -sz*.46), (r, sz*.46), (r*.6, sz*.4), (r*.5, sz/2), (0, sz/2)], mat or m['g2'], x, 0, z, 20); [os_y(n+'_k%d' % s, [(0, -.3), (r*.2, -.3), (r*.2, .3), (0, .3)], m['fio'], x, s*sz*.5, z, 12) for s in (-1, 1)]
def gas_ht(faza):      # tylna gasienica polciezarowki, trojkatna z uniesionym napedem
    tasma(gladz([(-17, 1.6), (13, 1.6), (20, 6), (17, 11), (0, 18.6), (-10, 18.6), (-22, 10), (-22, 5)]), 11.5, faza, 4.4, m['gum']); rolka('Naped', -5, 14.4, 3.2, 10)
    for i, x in enumerate((-15, -5, 5, 14)): rolka('Kolo%d' % i, x, 6.2, 3.5, 10)
    kl('Srodek', -17, 14, -3.6, 3.6, 4, 13, m['cie'])
def gas_heavy(faza):
    tasma(gladz([(-46, 1.8), (32, 1.8), (42, 5), (45, 9.6), (40, 13.6), (14, 18), (-6, 19.4), (-42, 19.4), (-54, 17), (-57, 11), (-52, 5)]), 13.5, faza, 5., m['gum'], 3.)
    for i in range(5): rolka('Kolo%d' % i, -36+i*14.8, 8.8, 6.6, 12)
    rolka('Naped', -49, 11.6, 4.8, 12, 0, m['stal']); rolka('Napinacz', 38.6, 8.6, 4.2, 12, 0, m['stal']); kl('Srodek', -48, 30, -4.4, 4.4, 4, 14, m['cie'])
def morf(t, obr, faza):      # t = 0 kolo, 1 gasienica; obr = obrot kola w stopniach
    R = 10.; rr = 3.4; T = [(-15, 5.2), (15, 5.2), (0, 14.4)]; Kc = [(R*.52*math.cos(math.radians(a)), R+R*.52*math.sin(math.radians(a))) for a in (210, 330, 90)]; c0 = V((0, R)); c = [V(a).lerp(V(b), t) for a, b in zip(Kc, T)]
    n = 72; th = [2*math.pi*i/n for i in range(n)]; cz = V((0, R*(1-t)+8*t)); h = lambda q: (1-t)*R+t*max((k-cz).dot(V((math.cos(q), math.sin(q)))) + 5.2 for k in map(V, T)); pts = []
    for q in th: a = h(q); b = (h(q+1e-3)-h(q-1e-3))/2e-3; b = max(-30, min(30, b)); pts.append(cz+V((a*math.cos(q)-b*math.sin(q), a*math.sin(q)+b*math.cos(q))))
    P2 = [pts[0]]; [P2.append(p) for p in pts[1:] if (p-P2[-1]).length > .3]; ob = M.Translation((0, 0, R)) @ M.Rotation(math.radians(obr), 4, 'Y') @ M.Translation((0, 0, -R))
    def b():
        tasma(P2, 10.5, faza, 4.3, m['gum'], 2.2); [rolka('Rolka%d' % i, k.x, k.y, rr, 10, 0, m['stal']) for i, k in enumerate(c)]; P3 = [cz+(p-cz)*.8 for p in P2]; bryla('Srodek', [[(p.x, y, p.y) for p in P3] for y in (-3.4, 3.4)], m['g3'], 0)
        [belka('Ramie%d%d' % (i, s), (cz.x, s*3.8, cz.y), (k.x, s*3.8, k.y), 1.4, 3, m['g2'], .2) for i, k in enumerate(c) for s in (-1, 1)]
    grupa(b, ob) if obr else b()
def wirnik(r, n, faza, poziomy):      # poziomy = wentylator unoszacy (os Z), inaczej smiglo pchajace (os X); srodek w (0,0,0)
    d = 360/n
    for i in range(n):
        o = klocek('Lopata%d' % i, -1.5, 1.5, 1.4, r, -.35, .35, m['jas'], M.Rotation(math.radians(d*(i+faza)), 4, 'Z') @ M.Rotation(math.radians(28), 4, 'Y'), 0)
        if not poziomy: bpy.context.view_layer.update(); o.matrix_world = M.Rotation(math.pi/2, 4, 'Y') @ o.matrix_world
    (os_z if poziomy else os_x)('Piasta', [(0, -2), (1.8, -1.6), (2.2, 0), (1.4, 1.8), (0, 2.4)], m['str'], 0, 0, 0, 14)
def rem():      # obracany talerz zdalnego sterowania (36 klatek, wspolny dla wszystkich podwozi)
    os_z('R_st', [(4, -1), (3.6, 1.6), (2, 3), (1, 3.4), (1, 6), (0, 6)], m['g2']); grupa(lambda: os_x('R_talerz', [(0, -.6), (2, -.2), (4.4, 1.6), (4.6, 2), (2, .5), (0, .2)], m['jas'], 0, 0, 0, 18), M.Translation((0, 0, 7.4)) @ M.Rotation(math.radians(-25), 4, 'Y')); pret('R_igla', (0, 0, 7.4), (4, 0, 9.2), .5, m['str']); kula('R_k', (4.4, 0, 9.4), 1, m['cyj'])
KOLA_F = {'x-rem': lambda i: rem(), 'x-small': lambda i: kolo(9.6, 6, i), 'x-big': lambda i: kolo(12, 7.6, i, 16), 'x-med': lambda i: kolo(10.8, 8.4, i, 15), 'x-fan': lambda i: wirnik(7.6, 6, i, True), 'x-prop': lambda i: wirnik(8.8, 5, i, False), 'x-halftrack': lambda i: gas_ht(-i), 'x-heavytrack': lambda i: gas_heavy(-i)}
def kolo_n(n, blok=0):
    if n == 'x-morph': return morf(1, 0, -blok/3) if blok < 3 else morf(.62, 0, 0) if blok == 3 else morf(.28, 0, 0) if blok == 4 else morf(0, 20*(blok-5), 0)
    KOLA_F[n](blok/3)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; OUT, POJ, TYP = os.path.abspath(a[0]), a[1], a[2]; os.makedirs(OUT, exist_ok=True); SC = czysto(); DUZY = bool(os.environ.get('DUZY')); m = materialy(DUZY); BL = int(os.environ.get('BLOK', 0)); kolo_t = TYP.startswith('x-'); zakryte = []
    pod = globals()[POJ+'_pod'] if not kolo_t else None
    if TYP == 'calosc':
        pod(); silnik(POJ, os.environ.get('SIL', 'comb')); sterowanie(POJ, os.environ.get('STER', 'man'))
        for n, x, y, z in KOLA[POJ]: grupa(lambda: kolo_n(n, BL), M.Translation((x, y, z)))
    elif TYP == 'pod': pod()
    elif kolo_t: kolo_n(TYP, BL)
    else:
        silnik(POJ, TYP) if TYP in ('comb', 'solar', 'siber') else sterowanie(POJ, TYP); n0 = set(SC.objects); pod(); zakryte = [o for o in SC.objects if o not in n0]
    rzut = []
    if TYP == 'pod':      # do samego cienia: kola i silnik (cien rysuje tylko kadlub)
        n0 = set(SC.objects); silnik(POJ, 'comb')
        for n, x, y, z in KOLA[POJ]: grupa(lambda: kolo_n(n, 0), M.Translation((x, y, z)))
        rzut = [o for o in SC.objects if o not in n0]
    if TYP == 'calosc' and os.environ.get('BRON'): import bronie; bronie.m = m; grupa(lambda: bronie.BRONIE[os.environ['BRON']][0](), M.Translation(PKT_BRON[POJ]))
    import render; render.start(SC, OUT, POJ+'_'+TYP if not kolo_t else TYP, a[3] if len(a) > 3 else None, DUZY or TYP == 'calosc', [(i, 0 if i < 36 else 1) for i in range(36 if (TYP in ('x-small', 'x-big', 'x-med', 'x-rem') or (TYP == 'x-morph' and BL > 4)) else 72)], BL, zakryte, rzut, 26, 146 if POJ == 'heavyt' else 104)
