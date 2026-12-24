"""czesci.py: wspolne elementy wybranego stylu E (szklo i obrecze jak szpony, fioletowy rdzen, blekitne zbiorniki). Uklad i wymiary: obce.py."""
from obce import *
czysto()
m = materialy(swiatlo=(196, 120, 255), jasny=(98, 122, 176)); m['sw_b'] = material('swiatlo_b', C(110, 240, 235), .06, .2, None, 0, .5, 0, 1.5); m['syb'] = material('syberyt', C(96, 255, 120), .25, .2, None, 0, .4, .1, 1.1); m['zol'] = material('ciecz_zolta', C(255, 196, 70), .1, .2, None, 0, .4, 0, 1.1); m['ziel'] = material('zielen', C(58, 150, 92), .5, .5, None, 0, .6, .3, .3)
def segmenty(n, w, h, X, e, m1, t0=0, t1=1, wz=3.2, sw=True):      # zachodzace na siebie luski; miedzy nimi swieci szczelina
    for i, (x0, x1, s) in enumerate(X):
        pas_skl(n+'%d' % i, x0, x1, w*s, h*s, t0, t1, -3, wz*.2, m1[i % len(m1)], e, 26, True, w*s+wz, h*s+wz); pas_skl(n+'_kr%d' % i, x1-1.6, x1+.4, w*s+wz, h*s+wz, t0, t1, -1.4, .8, m['jas'], e, 26)
        if sw: pas_skl(n+'_sw%d' % i, x1, x1+2.2, w*s-.6, h*s-.6, t0, t1, -2, 0, m['sw'], e, 26)
def szpon(n, x, t, pts, r, mm): rura(n, [(x+dx, t*y, z) for dx, y, z in pts], r, mm, 10)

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

def zebro_obr(n, x, w, h, r, mm, t0, t1, e=.8, k=16):      # obrecz jak szpon: gruba przy ziemi, cienka u gory
    pts = [(x, (w)*sg(math.cos(pi*q), e), h*abs(math.sin(pi*q))**e) for q in np.linspace(t0, t1, k)]; rura(n, pts, [r*(1-.62*abs(math.sin(pi*q))**2) for q in np.linspace(t0, t1, k)], mm, 10)
W_ = lambda k: (math.cos(math.radians(k)), math.sin(math.radians(k)))
def torus(n, cx, cy, z, R_, r, mm, a0=0, a1=360, sp=1., k=36): rura(n, [(cx+R_*math.cos(q), cy+R_*math.sin(q), z) for q in np.radians(np.linspace(a0, a1, max(6, int(k*(a1-a0)/360))+1))], r, mm, 10)
def pierscien(n, cx, cy, r0, r1, z0, z1, mm, k=36):      # plaski pierscien
    c = [(math.cos(2*pi*i/k), math.sin(2*pi*i/k)) for i in range(k)]; v = [(cx+r*a, cy+r*b, z) for r, z in ((r1, z0), (r1, z1), (r0, z1), (r0, z0)) for a, b in c]; return obj(n, v, [(j*k+i, j*k+(i+1) % k, (j+1) % 4*k+(i+1) % k, (j+1) % 4*k+i) for j in range(4) for i in range(k)], mm, False, .4)
def kopula(n, cx, cy, z, r, h, mm, k=28): return elipsa(n, (cx, cy, z), (r, r, h), mm, k, 12, 0)
def szpon_r(cx, cy, kat, pts, r, mm=None, bark=None, n='szpon'):      # szpon ustawiony promieniscie; pts = (odleglosc, wysokosc); bark = (od, do) numery punktow z kolorem strony
    c, s = W_(kat); g = gladko([(p, z) for p, z in pts], 4); rr = np.interp(np.linspace(0, len(r)-1, len(g)), range(len(r)), r); q = [(cx+c*p, cy+s*p, z) for p, z in g]; rura(n, q, list(rr), mm or m['g2'], 10)
    if bark: a, b = int(bark[0]*4), int(bark[1]*4); k = q[a:b+1]; rura('ow_'+n, k, [w+(1.1 if 0 < i < len(k)-1 else .1) for i, w in enumerate(rr[a:b+1])], m['strona'], 10)
def gladko(p, k):      # wygladzenie lamanej (Catmull-Rom)
    p = [np.array(q, float) for q in p]; e = [2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o = []
    for i in range(1, len(e)-2):
        for j in range(k): t = j/k; o.append(.5*(2*e[i]+(e[i+1]-e[i-1])*t+(2*e[i-1]-5*e[i]+4*e[i+1]-e[i+2])*t*t+(3*e[i]-e[i-1]-3*e[i+1]+e[i+2])*t**3))
    return [tuple(q) for q in o+[p[-1]]]
def wezyk(n, pts, r, mm): return rura(n, gladko(pts, 5), r, mm, 10)
def krysztal(x, y, z, h, r, pochyl=(0, 0), mm=None):
    a = [[(x+pochyl[0]*q*h+r*k*math.cos(pi*i/3+.4), y+pochyl[1]*q*h+r*k*math.sin(pi*i/3+.4), z+h*q) for i in range(6)] for q, k in ((0, .6), (.35, 1), (.75, .8), (1, .06))]; return loft('krysztal', a, mm or m['syb'])
def barki(x, w, h, e=.74, r=3.7, za=((.22, .34), (.66, .78)), dy=6.4, dz=5.6):      # kolor strony na obreczach
    for a, b in za: rura('ow_z', [(x, (w+dy)*sg(math.cos(pi*q), e), (h+dz)*abs(math.sin(pi*q))**e) for q in np.linspace(a, b, 6)], [r*.65, r*.92, r, r, r*.92, r*.6], m['strona'], 10)
def szklany_dach(a, b, w, h, e=.74, szklo=None, dol=True, wneka=True):      # przeslo hali: granatowe boki, szyby na polaciach, granatowa kalenica
    if wneka: loft('hala', [YZ(a-2, sklep(w-2, h-2, e)), YZ(b+2, sklep(w-2, h-2, e))], m['ciem'])
    s = szklo or m['szk']
    for t0, t1, mm in ((0, .17, m['g1']), (.17, .20, m['jas']), (.205, .40, s), (.60, .795, s), (.80, .83, m['jas']), (.83, 1, m['g1']), (.40, .60, m['g2'])): pas_skl('pole', a, b, w, h, t0, t1, -2, 0 if mm != s else -.6, mm, e, 8)
    for t0, t1 in ((.215, .30), (.61, .67)): pas_skl('odbl', a+2, a+2+(b-a)*.35, w, h, t0, t1, -1, 0, m['szj'], e, 4)
    for q in (.27, .335, .665, .73): pas_skl('szpros', a, b, w, h, q-.004, q+.004, -1, .4, m['jas'], e, 1)
def czolo(x, s, w, h, e=.74, dl=8, mm=None): loft('czolo', [YZ(x+s*dl*q, sklep(w*k, h*k, e)) for q, k in ((0, .95), (.5, .9), (1, .78))], mm or m['g1'], True)
def lacznik(x0=20, x1=44, w=13, h=24):      # tunel dobudowki do fabryki (fabryka jest po stronie +x)
    loft('tunel', [YZ(x0, sklep(w, h, .7)), YZ(x1-2, sklep(w, h, .7))], m['g1'], True); [pas_skl('tunel_o', x, x+3, w, h, 0, 1, -1, 2, m['jas'], .7, 20) for x in (x1-12, x1-3)]; pas_skl('tunel_s', x1-7.6, x1-6.4, w, h, 0, 1, -1, .8, m['sw'], .7, 20)
def podstawa(r, h=5, mm=None, sw=True, cx=0, cy=0):
    walec('podstawa', cx, cy, r, 0, h, mm or m['g3'], 40, r-2.4); pierscien('podst_o', cx, cy, r-5, r-2.8, h-.4, h+1, m['jas'])
    if sw: pierscien('podst_s', cx, cy, r-7.4, r-6.2, h-.4, h+.6, m['sw'])
m['mrok'] = material('wejscie_mrok', C(14, 10, 26), .1, .3, None, 0, .8, 0, .3); m['prog'] = material('wejscie_prog', C(150, 160, 196), .25, .3)
def wejscie(x, w=11, h=25, gl=9, z0=2.4, rampa=9):      # wejscie dla ludzi po stronie +x (heksy ENTRANCES): otwarta wneka, rozsuniete skrzydla, swiatlo w srodku i rampa
    e = .72; loft('wej_glab', [YZ(x-3, sklep(w-.5, h-.5, e)), YZ(x+1.4, sklep(w-.5, h-.5, e))], m['mrok']); pas_skl('wej_tunel', x-3, x+gl, w, h, 0, 1, -.6, 3, m['g2'], e, 22); pas_skl('wej_rama', x+gl-2.4, x+gl+1, w, h, 0, 1, -.4, 4.4, m['prog'], e, 22); pas_skl('wej_s', x+gl+.6, x+gl+1.8, w, h, .02, .98, -.2, 1.5, m['sw'], e, 22)
    B('wej_podl', x-1, x+gl+1, -w, w, 0, z0, m['prog']); [B('wej_sw', x+1.4, x+2.6, t*w*.62-1, t*w*.62+1, z0+3, h*.62, m['sw2'], .3) for t in (-1, 1)]; elipsa('wej_lampa', (x+3, 0, h*.86), (2, w*.34, 1.8), m['sw'], 14, 8)
    for t in (-1, 1): loft('wej_skrz', [[(x+gl+1.4+a, t*(w+b), z) for a, b in ((-1, 4), (1.4, 4), (1.4, 8.4-q), (-1, 8.4-q))] for z, q in ((0, 0), (h*.55, .6), (h*.86, 3.4))], m['stal'], False, .5)
    loft('wej_rampa', [[(x+gl+1, -w*.86, 0), (x+gl+1, w*.86, 0), (x+gl+1, w*.86, z0), (x+gl+1, -w*.86, z0)], [(x+gl+rampa, -w*1.05, 0), (x+gl+rampa, w*1.05, 0), (x+gl+rampa, w*1.05, .5), (x+gl+rampa, -w*1.05, .5)]], m['prog']); [P('wej_rs', (x+gl+1.4, t*w*.8, z0+.5), (x+gl+rampa-.6, t*w*.98, 1), .7, m['sw'], 6) for t in (-1, 1)]
def wyjazd(xw, xf, w, h, W, H, e):      # duzy otwarty wyjazd dla pojazdow po stronie +x (kierunek budynku, jak w innych nacjach): xw = tylna sciana hali, xf = czolo, w i h = otwor, W i H = przekroj budynku
    n = 28; q = [math.pi*i/n for i in range(n+1)]; pt = lambda w_, h_, e_, t: (w_*sg(math.cos(t), e_), h_*abs(math.sin(t))**e_); eo = .66
    loft('czolo_r', [[(xf-9, *pt(W*.97, H*.97, e, t)), (xf-4, *pt(W*.95, H*.95, e, t)), (xf, *pt(W*.88, H*.89, e, t)), (xf+1, *pt(w+2, h+2, eo, t)), (xf-9, *pt(w+2, h+2, eo, t))] for t in q], m['g1'])      # sciana z otworem
    pas_skl('wyj_tunel', xw, xf, w+2, h+2, 0, 1, -.5, 1.5, m['g3'], eo, 26); [pas_skl('wyj_zebro', x, x+2.4, w+2, h+2, 0, 1, -2.6, 0, m['jas'], eo, 26) for x in np.linspace(xw+6, xf-12, 3)]; [pas_skl('wyj_lampy', x+3.4, x+5, w+2, h+2, .16, .84, -1.6, 0, m['sw'], eo, 20) for x in np.linspace(xw+6, xf-12, 3)]
    loft('wyj_tyl', [YZ(xw-2, sklep(w+2, h+2, eo)), YZ(xw+1, sklep(w+2, h+2, eo))], m['g2']); [B('wyj_panel', xw+1, xw+2.4, y-3, y+3, 9, h*.62, m['sw_b' if y else 'sw'], .4) for y in (-w*.5, 0, w*.5)]
    B('wyj_podl', xw, xf+3, -w, w, 0, 2.6, m['prog']); [B('wyj_pasy', xw+3, xf+2.6, t*w*.46-1, t*w*.46+1, 2.4, 3.1, m['sw']) for t in (-1, 1)]
    for t in (-1, 1):      # ramiona montazowe przy scianach
        P('wyj_ramie', (xw+12, t*(w-3), 3), (xw+12, t*(w-4), h*.5), 1.8, m['stal'], 8); P('wyj_ramie', (xw+12, t*(w-4), h*.5), (xw+19, t*w*.5, h*.6), 1.4, m['jas'], 8); elipsa('wyj_glow', (xw+19, t*w*.5, h*.58), (2, 2, 2.4), m['sw_b'], 10, 6)
    pas_skl('wyj_rama', xf-2, xf+3.6, w, h, 0, 1, 0, 5.4, m['stal'], eo, 28); pas_skl('ow_wyj', xf-1, xf+4.6, w, h, .34, .66, 1, 6.2, m['strona'], eo, 14); [pas_skl('wyj_s', xf+3, xf+4.4, w, h, a, b, .6, 2.2, m['sw'], eo, 14) for a, b in ((.02, .33), (.67, .98))]
    loft('wyj_zw', [[(xf-7, y, h*.91), (xf-3, y, h*.91), (xf-3, y, h*1.0 if abs(y) < w*.5 else h*.95), (xf-7, y, h*1.0 if abs(y) < w*.5 else h*.95)] for y in np.linspace(-w*.74, w*.74, 9)], m['jas']); B('wyj_zs', xf-3.4, xf-2.4, -w*.7, w*.7, h*.91, h*.91+1.4, m['zol'])      # podniesiona brama
    loft('wyj_rampa', [[(xf+3, -w, 0), (xf+3, w, 0), (xf+3, w, 2.6), (xf+3, -w, 2.6)], [(xf+15, -w*1.04, 0), (xf+15, w*1.04, 0), (xf+15, w*1.04, .5), (xf+15, -w*1.04, .5)]], m['prog']); [P('wyj_rs', (xf+3.4, t*w*.46, 2.9), (xf+14, t*w*.47, 1), .8, m['sw'], 6) for t in (-1, 1)]
    for t in (-1, 1): walec('wyj_slup', xf+7, t*(w+7), 3, 0, 9, m['stal'], 14, 2.2); elipsa('wyj_swl', (xf+7, t*(w+7), 10), (2.4, 2.4, 2.8), m['zol'], 12, 8)
def tylna_sciana(x, w, h, e, z=24, r=9):      # zamkniety tyl z iluminatorem
    loft('nos', [YZ(x-q, sklep(w*k, h*k, e)) for q, k in ((0, .96), (3, .88), (5, .7))], m['g3'], True); elipsa('okulus', (x-5, 0, z), (2.4, r, r), m['szj'], 20, 12); rura('nos_o', [(x-5.6, (r+1)*math.cos(a), z+(r+1)*math.sin(a)) for a in np.linspace(0, 2*pi, 25)], 1.6, m['jas'], 8); [elipsa('nos_s', (x-4, t*w*.52, 9), (1.8, 3, 2), m['sw'], 12, 6) for t in (-1, 1)]
