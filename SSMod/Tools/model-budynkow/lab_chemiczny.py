"""Projekt rozbudowy chemicznej laboratorium: blender.exe -b --factory-startup --python lab_chemiczny.py -- <ar|ru> <katalog> [zapisz.blend]
Uklad jak laboratoria z gry w kierunku 1: dlugosc 116 wzdluz x, glebokosc ok. 62, przod -y."""
import sys, os, random, bmesh; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scena import *
a = sys.argv[sys.argv.index('--')+1:]; NAC, OUT = a[0], a[1]; os.makedirs(OUT, exist_ok=True); SC = czysto(); random.seed(7); Tr = M.Translation
def mat(n, k, z=.3, sk=.25, me=0, sw=0, wy=.35, rysy=None, sz=.55, drobne=.55, nalot=None):      # drobne = sila drobnego ziarna, nalot = (kolor, prog) plamy rdzy/patyny
    m = material(n, C(*k), z, sk, rysy, me, sz, wy, sw); t = m.node_tree; N, L = t.nodes, t.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord')
    def szum(sc, a0, a1, o0, o1, dt=3):
        q = N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = sc; q.inputs['Detail'].default_value = dt; L.new(tc.outputs['Object'], q.inputs['Vector']); r = N.new('ShaderNodeMapRange'); [setattr(r.inputs[i], 'default_value', v) for i, v in ((1, a0), (2, a1), (3, o0), (4, o1))]; L.new(q.outputs[0], r.inputs[0]); return r.outputs[0]
    def mnoz(gdzie):
        if not gdzie.is_linked: return
        zr = gdzie.links[0].from_socket
        if nalot:
            x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; w = N.new('ShaderNodeVectorMath'); w.operation = 'MULTIPLY'; L.new(zr, w.inputs[0]); w.inputs[1].default_value = [c/max(d, .01) for c, d in zip(C(*nalot[0])[:3], C(*k)[:3])]; L.new(szum(.16, nalot[1], nalot[1]+.08, 0, .85, 5), x.inputs[0]); L.new(zr, x.inputs[6]); L.new(w.outputs[0], x.inputs[7]); zr = x.outputs[2]
        v = N.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; L.new(zr, v.inputs[0]); L.new(szum(1.3, .35, .65, 1-drobne, 1+drobne*.6), v.inputs['Scale']); L.new(v.outputs[0], gdzie)
    mnoz(b.inputs['Base Color']); mnoz(b.inputs['Emission Color']); return m
strona = material('ow_side', C(30, 60, 220), .1, .4)
def gladko(o):
    for p in o.data.polygons: p.use_smooth = True
    return o
def tocz(n, prof, m, t=None, k=28, kat=360):      # bryla obrotowa z profilu [(r, z)]
    w = kat < 360; q = k+1 if w else k; v = [(r*math.cos(math.radians(kat)*i/k), r*math.sin(math.radians(kat)*i/k), z) for r, z in prof for i in range(q)]
    f = [(j*q+i, j*q+(i+1) % q, (j+1)*q+(i+1) % q, (j+1)*q+i) for j in range(len(prof)-1) for i in range(k)]
    if not w and ('obrecz' in n or 'kolnierz' in n): f += [((len(prof)-1)*q+i, (len(prof)-1)*q+(i+1) % q, (i+1) % q, i) for i in range(k)]      # obrecz: pusty srodek
    elif not w: f += [tuple(range(q))[::-1], tuple(range((len(prof)-1)*q, len(prof)*q))]
    return gladko(siatka(n, v, f, m, t))
def rura(n, pts, r, m, k=10):      # rura po lamanej, zakrety wygladzone
    p = [V(x) for x in pts]
    for _ in range(2): p = [p[0]]+[q for i in range(len(p)-1) for q in (p[i].lerp(p[i+1], .25), p[i].lerp(p[i+1], .75))]+[p[-1]]
    v, f, up = [], [], None
    for i, x in enumerate(p):
        d = (p[min(i+1, len(p)-1)]-p[max(i-1, 0)]).normalized(); up = (V((0, 0, 1)) if abs(d.z) < .9 else V((1, 0, 0))) if up is None else up; s = d.cross(up).normalized(); up = s.cross(d)
        v += [x+(s*math.cos(2*math.pi*j/k)+up*math.sin(2*math.pi*j/k))*r for j in range(k)]
    for i in range(len(p)-1): f += [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for j in range(k)]
    return gladko(siatka(n, v, f+[tuple(range(k))[::-1], tuple(range((len(p)-1)*k, len(p)*k))], m))
def kula(r, h0=0, h1=1, n=10): return [(max(.01, r*math.cos(t)), r*math.sin(t)) for t in np.linspace(math.asin(h0), math.asin(h1), n)]
def owal(L, W_, r, k=8):      # prostokat z zaokraglonymi rogami
    o = []
    for cx, cy, s in ((L-r, W_-r, 0), (-L+r, W_-r, 90), (-L+r, -W_+r, 180), (L-r, -W_+r, 270)): o += [(cx+r*math.cos(math.radians(s+90*i/k)), cy+r*math.sin(math.radians(s+90*i/k))) for i in range(k+1)]
    return o
def warstwy(n, L, m):      # bryla z kolejnych obrysow [(z, dlugosc, glebokosc, promien rogu, przesuniecie y)]
    k = 36; v = [(x, y+dy, z) for z, l, w, r, dy in L for x, y in owal(l, w, r)]
    return gladko(siatka(n, v, [tuple(range(k))[::-1], tuple(range((len(L)-1)*k, len(L)*k))]+[(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(L)-1) for i in range(k)], m))

def arabska():
    deski = mat('deski', (96, 70, 44), .5, .2); rdza = mat('rdza', (150, 104, 58), .55, .3, 0, .05); blach = mat('blacha', (158, 142, 106), .6, .3, 0, .04, .5, None, .5, .8, ((140, 86, 44), .55)); zelazo = mat('zelazo', (72, 66, 58), .45, .4); skora = mat('skora', (128, 104, 70), .5, .25, 0, .04, .6, (9, 2.2, .45)); miedz = mat('miedz', (196, 116, 58), .5, .2, .2, .06, .5, None, .42, .5, ((96, 128, 96), .56)); glina = mat('glina', (160, 112, 72), .35, .2, 0, .05); cegla = mat('cegla', (120, 78, 54), .5, .5); ciem = mat('ciemny', (20, 16, 12), .2); ziel = mat('ciecz', (112, 176, 58), .4, .5, 0, .35, .1, None, .3, .3); zolc = mat('ciecz2', (226, 190, 52), .25, .5, 0, .45, .1); zar = mat('zar', (255, 120, 30), .3, .5, 0, 1.2); kosc = mat('plotno', (206, 184, 138), .35, .25, 0, .06, .5, (8, 2, .3))
    for i in range(14): x = -56+i*8.1; klocek('deska%d' % i, x, x+7.7, -29-random.random()*4, 28+random.random()*4, 0, 2.4+random.random()*.8, deski, None, .3)
    for i, (x, y) in enumerate(((-63, -8), (-64, 2), (57, -14), (58, -5))): klocek('deska_w%d' % i, x, x+9, y, y+7, 0, 1.6, deski, None, .3)
    # namiot na cala dlugosc: zebra, blacha falista, skory; w srodku wyrwa, przez ktora wystaje kociol
    n = 40; R_ = 27.5; ZK = 1.62; Pk = lambda x, t, r=R_: (x, r*math.cos(t), 4+r*ZK*math.sin(t))
    def zebro(x, r, m, g=1.3): rura('zebro%d_%d' % (x, r*10), [Pk(x, t, r) for t in np.linspace(-.12, math.pi+.12, 12)], g, m)
    def powloka(nazwa, x0, x1, t0, t1, m, dr=0, kr=2.7, amp=.55, zwis=0):
        X = np.arange(x0, x1+.01, kr/4); T = np.linspace(t0, t1, n); v = [Pk(x, t, R_+dr+amp*math.sin(2*math.pi*x/kr)-zwis*math.sin((x-x0)/(x1-x0)*math.pi)) for x in X for t in T]
        return gladko(siatka(nazwa, v, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(X)-1) for j in range(n-1)], m))
    powloka('dach_l', -55, -36, 0, math.pi, blach); powloka('dach_l2', -36.5, -17, 0, math.pi, rdza, .5); powloka('dach_p', 34, 55, 0, math.pi, rdza, .3)
    # srodek dachu zamkniety; okragly otwor tylko na kopule kotla, obwiedziony blaszanym kolnierzem
    dach = powloka('sr_dach', -17, 34, 0, math.pi, skora, 0, 9, .8, 0); bm = bmesh.new(); bm.from_mesh(dach.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 25 and math.hypot(v.co.x-7, v.co.y-1) < 19.6], context='VERTS'); bm.to_mesh(dach.data); bm.free()
    tocz('kolnierz', [(19.3, 30), (21.4, 30), (21.4, 47), (20.6, 48.4), (19.3, 48.4)], zelazo, Tr((7, 1, 0)), 36); tocz('kolnierz_w', [(21.5, 43), (22.3, 43), (22.3, 45), (21.5, 45)], rdza, Tr((7, 1, 0)), 36); [klocek('kol_lap%d' % i, 20.8, 25.5, -1.5, 1.5, 0, 1.4, rdza, Tr((7, 1, 47.5)) @ obrot(i*45) @ M.Rotation(math.radians(8+22*abs(math.sin(math.radians(i*45)))), 4, 'Y'), .3) for i in range(8)]
    powloka('latka1', -50, -40, .5, 1.05, rdza, 1); powloka('latka2', -33, -21, 2.0, 2.6, blach, 1.2); powloka('latka3', 39, 50, 1.9, 2.5, blach, 1.1); powloka('latka4', 6, 20, 2.55, 3.0, rdza, 1.6); powloka('latka6', -16, -8, 1.75, 2.45, blach, 1.4); powloka('latka7', 26, 33, 1.0, 1.7, rdza, 1.4); powloka('latka8', 24, 33, 2.1, 2.7, blach, 1.4); powloka('latka5', -8, 8, .25, .7, blach, 1.6)
    powloka('ow_dach1', -46, -40, 1.0, 2.1, strona, 1.4, 2.7, .2); powloka('ow_dach2', 42, 48, 1.0, 1.85, strona, 1.4, 2.7, .2)
    for x in (-55.5, -36, -17, 34, 55.5): zebro(x, R_+1.9, zelazo, 1.7)
    zebro(-52.5, R_+1.6, rdza, 1); zebro(52.5, R_+1.6, rdza, 1)
    for t in (.6, 2.54): rura('krokiew%d' % (t*10), [Pk(-17, t, R_+1.4), Pk(8, t, R_+1.4), Pk(34, t, R_+1.4)], 1.2, zelazo)
    luk_ = [(R_*math.cos(t), R_*ZK*math.sin(t)) for t in np.linspace(0, math.pi, 20)]; ob = lambda x: M(((0, 0, 1, x), (1, 0, 0, 0), (0, 1, 0, 4), (0, 0, 0, 1)))
    for i, x in enumerate((-54.6, 53.6)): graniasto('szczyt%d' % i, luk_, 0, 1, skora, ob(x))
    for s, x in ((-1, -55.2), (1, 54.7)):
        graniasto('wejscie%d' % s, [(x_*.52, y*.62) for x_, y in luk_], 0, .6, ciem, ob(x)); [graniasto('zaslona%d_%d' % (s, q), [(q*15, 0), (q*6, 0), (q*2, 25), (q*13, 23)][::q], 0, 1.4, kosc, ob(x+s*.9)) for q in (-1, 1)]; rura('nadproze%d' % s, [(x+s*1.4, -16, 28), (x+s*2, 0, 31), (x+s*1.4, 16, 28)], 1.4, deski)
        tocz('dzban%d' % s, [(2.6, 0), (4.2, 5), (3.6, 9), (2, 11), (2.8, 12.5)], glina, Tr((x+s*4, 17, 1)), 14)
    # wnetrze pod wyrwa: podest, palenisko, kociol, dwie kadzie po bokach
    klocek('podest', -16, 33, -21, 21, 3, 15, deski); t = Tr((7, 1, 13)); tocz('palenisko', [(17, 0), (17.5, 5), (15.5, 11), (14, 12)], cegla, t, 14); t = Tr((7, 1, 24)); klocek('zar', 0, 14, -17, -15.5, 16, 20, zar)
    tocz('kociol', [(13, 9), (16.8, 14), (18.6, 21), (17.6, 28), (13.4, 34), (8, 37.5), (6, 40), (5.4, 44), (8, 47), (8.6, 50.5), (6, 54), (.5, 56)], miedz, t); tocz('ow_obrecz', [(18.3, 23), (19.1, 23), (18.8, 27), (17.8, 27)], strona, t); tocz('obrecz', [(16.8, 13.4), (17.8, 14), (18.6, 17), (17.8, 17)], zelazo, t)
    for i in range(12): w = obrot(i*30); pret('nit%d' % i, *[(t @ w @ V(p)) for p in ((17.4, 0, 19.5), (19.2, 0, 19.5))], .8, zelazo, 6)
    for i, (x, y, r, c) in enumerate(((-11, -9, 5.6, ziel), (-11, 6, 5.6, zolc), (28.5, -11, 5, ziel), (29, 12, 5, ziel))): u = Tr((x, y, 15)); tocz('kadz%d' % i, [(r*.8, 0), (r, 9), (r*1.05, 18), (r*1.2, 20), (r*.9, 20), (r*.86, 17)], glina, u, 20); tocz('kadz_c%d' % i, [(r*.9, 17.5), (r*.9, 18.6)], c, u, 20)
    # druga kolumna i chlodnica na prawym dachu, polaczone labedzia szyja
    b = Tr((44, -1, 40)); tocz('chlodnica', [(9, 0), (10.6, 6), (11, 12), (10.4, 18), (9, 23)], deski, b, 20); [tocz('b_obrecz%d' % z, [(r, z), (r+.7, z), (r+.7, z+2), (r, z+2)], zelazo, b, 20) for z, r in ((8, 10.7), (18, 10.2))]; tocz('b_woda', [(8.2, 22.4), (8.2, 23.2)], mat('woda', (96, 128, 124), .3, .3, 0, .12), b, 20)
    rura('szyja', [(7, 1, 78), (8, 1, 87), (22, 0, 87), (36, -1, 82), (44, -1, 74), (44, -1, 58)], 2.7, miedz); rura('wezownica', [(44+6.4*math.cos(q), -1+6.4*math.sin(q), 62+q*.4) for q in np.linspace(0, 4*math.pi, 30)], 1.1, miedz, 8)
    rura('odplyw', [(44, -11, 48), (44, -20, 46), (43, -28, 36), (42, -31.5, 20), (41, -31.5, 11)], 1.5, miedz, 8)
    # lewy dach: zbiornik lezacy, komin, liny
    k = M(((0, 0, 1, -51), (1, 0, 0, 9), (0, 1, 0, 47), (0, 0, 0, 1))); tocz('zbiornik', [(1, 0), (5.6, 1.5), (6.4, 4), (6.4, 25), (5.6, 27.5), (1, 29)], zelazo, k, 18); [tocz('zb_obrecz%d' % z, [(6.5, z), (7.1, z), (7.1, z+2), (6.5, z+2)], rdza, k, 18) for z in (6, 21)]; rura('zb_rura', [(-22, 9, 47), (-16, 8, 48), (-12, 6, 42), (-6, 4, 38)], 1.5, miedz)
    tocz('komin', [(3.8, 0), (3.8, 42), (4.8, 42.5), (4.8, 45), (3.2, 45)], zelazo, Tr((-14, 15, 32)), 14); tocz('komin_g', [(6.2, 0), (.5, 5)], rdza, Tr((-14, 15, 80)), 14); tocz('wywietrznik', [(3, 0), (3, 7), (5, 8), (4.6, 11), (.5, 13)], rdza, Tr((-28, -8, 45)), 14)
    # przy scianach: kadzie, beczki, worki, rury, drabina
    for i, (x, r, h, c) in enumerate(((41, 5.6, 10, ziel), (28, 5, 9, zolc), (-24, 5.6, 10, ziel))): u = Tr((x, -31, 1)); tocz('kadz_z%d' % i, [(r*.75, 0), (r, h*.4), (r*1.05, h*.8), (r*1.12, h+1), (r*.85, h+1), (r*.8, h-2)], glina, u, 20); tocz('kadz_zc%d' % i, [(r*.86, h-1.4), (r*.86, h-.3)], c, u, 20)
    for i, (x, y) in enumerate(((-46, -31), (-37, -32), (14, -31), (-44, 31), (-34, 32), (12, 32), (24, 31), (45, 31))): u = Tr((x, y, 1)); tocz('beczka%d' % i, [(4.2, 0), (4.8, 6), (4.4, 13)], (rdza, zelazo, blach, deski)[i % 4], u, 14); tocz('beczka_r%d' % i, [(5, 6), (5, 7.6)], zelazo, u, 14)
    for i, (x, y) in enumerate(((-6, -31), (2, -32), (-2, -30), (-20, 31), (-12, 32), (34, 31.5))): gladko(siatka('worek%d' % i, *(lambda p: ([(x+5*a*c_, y+3.4*a*s_, 1+(7 if i == 2 else 0)+3.4+3.4*z_) for a, z_ in p for c_, s_ in [(math.cos(q*math.pi/6), math.sin(q*math.pi/6)) for q in range(12)]], [(r*12+q, r*12+(q+1) % 12, r*12+12+(q+1) % 12, r*12+12+q) for r in range(len(p)-1) for q in range(12)]))([(math.cos(t), math.sin(t)) for t in np.linspace(-1.5, 1.5, 7)]), kosc))
    rura('rura_sc', [(-14, -29, 20), (-14, -31, 14), (6, -32, 12), (24, -31.5, 14), (26, -29, 20)], 1.7, zelazo); rura('rura_sc2', [(-54, 29, 20), (-20, 31, 18), (30, 31, 19), (54, 29, 20)], 1.7, miedz)
    for i in range(14): x = random.choice((-1, 1))*random.uniform(20, 53); q = random.uniform(.9, 2.2); p = V(Pk(x, q, R_+1)); rura('drut%d' % i, [p, p+V((random.uniform(-4, 4), random.uniform(-3, 3), 5)), p+V((random.uniform(-7, 7), random.uniform(-4, 4), 7))], .4, rdza, 5)

def rosyjska():
    oliw = mat('oliwka', (82, 100, 66), .7, .22, 0, .03, .9, None, .55, .8, ((104, 84, 54), .54)); ciol = mat('oliwka_c', (70, 76, 52), .7, .25, 0, .03, .9, None, .6, .8, ((92, 74, 48), .56)); braz = mat('braz', (92, 78, 54), .55, .3, 0, .03, .5); zeb = mat('zebra', (58, 52, 38), .4, .3); szklo = mat('szklo', (200, 204, 118), .5, .16, .1, .10, .2, None, .22, .3, ((112, 176, 62), .5)); stal = mat('stal', (150, 158, 128), .3, .3, .3, .05, .2, None, .35); ciem = mat('ciemny', (16, 18, 12), .2); ziel = mat('ciecz', (130, 220, 60), .3, .3, 0, .55, .1); okno = mat('okno', (222, 230, 190), .25, .3, 0, .25)
    # kadlub: cokol z zebrami, odlewany srodek, wciety pas i gora
    warstwy('cokol', [(0, 57, 30.5, 14, 0), (3, 58, 31.5, 15, 0), (12, 56.5, 30, 14, 0), (15, 53, 27, 13, 0)], ciol)
    for i, (x, y) in enumerate(owal(57.6, 31, 15, 3)[:0]+[(x, s*30.6) for x in range(-42, 43, 6) for s in (-1, 1)]): klocek('zeberko%d' % i, x-1.1, x+1.1, y-1.4, y+1.4, 1, 12.5, zeb, None, .5)
    warstwy('srodek', [(13, 53, 27, 13, 0), (17, 55.5, 29, 14, 0), (28, 55, 28.5, 14, 0), (34, 51, 25, 13, 0), (36, 47, 22, 12, 0)], oliw); warstwy('pas', [(14.6, 56.4, 29.8, 14, 0), (16.6, 56.4, 29.8, 14, 0)], braz)
    # trzy reaktory: stalowy plaszcz, wziernik z ciecza, szklana kopula w klatce
    for i, x in enumerate((-35, 0, 35)):
        t = Tr((x, 5, 0)); tocz('reaktor%d' % i, [(17, 26), (17.4, 30), (15.6, 33), (15.6, 42), (17, 43.5), (17, 46.5), (15, 47.5)], braz if i != 1 else oliw, t, 32); d = tocz('kopula%d' % i, [(r, 47+z*1.05) for r, z in kula(14.4, 0, .97)], szklo, t, 32)
        for w in range(0, 360, 45): rura('klatka%d_%d' % (i, w), [t @ obrot(w) @ V((15.2*math.cos(q), 0, 47+15.2*1.05*math.sin(q))) for q in np.linspace(0, 1.45, 7)], .75, ciol, 6)
        tocz('korek%d' % i, [(4.6, 60.5), (4.6, 63), (3, 64.5), (3, 66), (.5, 66.4)], stal, t, 16)
        for w in (-115, -90, -65): klocek('wziernik%d_%d' % (i, w), 15, 16.3, -2.2, 2.2, 34.5, 41.5, ziel, t @ obrot(w), .4)
        [klocek('wz_rama%d_%d' % (i, w), 15, 16.8, -.6, .6, 33.5, 42.5, ciol, t @ obrot(w), .3) for w in (-127, -102, -78, -53)]
    # pasy w kolorze strony miedzy reaktorami, przez grzbiet
    for i, x in enumerate((-17.5, 17.5)):
        pr = [(-30.2, 17), (-29.4, 28), (-25.6, 35), (-20, 37.4), (20, 37.4), (25.6, 35), (29.4, 28), (30.2, 17)]; siatka('ow_pas%d' % i, [(x+s*2.2, y, z) for y, z in pr for s in (-1, 1)], [(j*2, j*2+1, j*2+3, j*2+2) for j in range(7)], strona, None); pret('spinka%d' % i, (x-3, -29.6, 28), (x+3, -29.6, 28), 1.2, stal)
    # zebra oblewajace kadlub, nity i latki pancerza
    for i, x in enumerate((-51, -26, -9.5, 9.5, 26, 51)):
        w = 0 if abs(x) < 50 else 2; pr = [(-30, 17), (-29.2, 28), (-25.4, 34.6), (-20, 37), (20, 37), (25.4, 34.6), (29.2, 28), (30, 17)]; rura('oblew%d' % i, [(x, y*(1-w*.05), q-w*1.2) for y, q in pr], 1.5, ciol, 8)
    for i, (x, y0, y1) in enumerate(((-44, -20, -13), (43, -21, -13), (22, -22, -16), (-22, 16, 23), (44, 17, 24))): klocek('latka%d' % i, x-4, x+4, y0, y1, 34, 37.4, braz, None, .8)
    # przod: kolektor z zaworami i rury do reaktorow
    for z, r in ((21, 2.2), (26, 1.7)): rura('kolektor%d' % z, [(-50, -22, z), (-47, -31.5, z), (0, -31.8, z), (47, -31.5, z), (50, -22, z)], r, stal if z == 21 else braz)
    for i, x in enumerate((-35, 0, 35)):
        rura('zasil%d' % i, [(x-7, -31.5, 21), (x-7, -33, 30), (x-7, -26, 38), (x-6, -10, 39)], 1.8, stal); rura('zasil_b%d' % i, [(x+7, -31, 26), (x+7, -31, 33), (x+7, -24, 39), (x+6, -10, 40)], 1.5, braz)
        k = Tr((x, -34.5, 23)) @ M.Rotation(math.pi/2, 4, 'X'); luk('zawor%d' % i, 3.1, 4.3, 0, 359.9, 0, 1.2, mat('zawor%d' % i, (168, 54, 34), .3, .4, 0, .12), 20).matrix_world = k; [klocek('zaw_r%d_%d' % (i, q), -3.4, 3.4, -.45, .45, .2, 1, stal, k @ obrot(q*90)) for q in (0, 1)]; pret('zaw_o%d' % i, (x, -30, 23), (x, -34.5, 23), 1, stal)
    # tyl: chlodnice i dwa wyciagi; konce: jasny pas okien
    for i, x in enumerate((-35, 0, 35)):
        klocek('chlodnica%d' % i, x-12, x+12, 26, 31, 17, 33, ciem, None, .8); [klocek('lamela%d_%d' % (i, q), x-11.4+q*2.9, x-10+q*2.9, 27, 32, 17.6, 32.4, braz) for q in range(8)]
    for s, h in ((-1, 60), (1, 68)): t = Tr((s*17.5, 20, 34)); tocz('wyciag%d' % s, [(5.4, 0), (4.4, 6), (4, h-40), (5, h-39), (5, h-34), (3.4, h-34), (3.2, h-38)], ciol, t, 18); tocz('wyciag_o%d' % s, [(4.9, 10), (4.9, 12)], stal, t, 18); tocz('wyciag_d%d' % s, [(3.3, h-37), (3.3, h-36.6)], ciem, t, 18)
    for s in (-1, 1):
        for q in range(5): t = Tr((s*(55.2-13.5), 0, 0)); y = -14+q*7; klocek('okno%d_%d' % (s, q), 11.5, 14.6, y-2.9, y+2.9, 23.5, 27.5, okno, Tr((s*55.2, 0, 0)) @ M.Scale(s, 4, (1, 0, 0)) @ Tr((-14.2, 0, 0)), .3)
    klocek('wejscie', -58.8, -50, -7, 7, 1, 15.5, zeb, None, 1.5); klocek('wejscie_c', -59.3, -50, -5, 5, 1, 13, ciem, None, .5)

arabska() if NAC == 'ar' else rosyjska()
bpy.context.view_layer.update()
# sciany wyzsze, zeby bryla miala wysokosc laboratoriow z gry: miedzy Z0 a Z1 model jest rozciagniety, wyzej tylko przesuniety o DH; rzeczy stojace na ziemi zostaja, zawory i okna ida w calosci
DH, Z0, Z1 = (28, 4, 24) if NAC == 'ar' else (18, 14, 30); pod = lambda z: DH*min(1, max(0, (z-Z0)/(Z1-Z0)))
for o in SC.objects:
    if o.type != 'MESH': continue
    mw, mi = o.matrix_world.copy(), o.matrix_world.inverted(); q = [mw @ v.co for v in o.data.vertices]; g0, g1 = min(p.z for p in q), max(p.z for p in q)
    if g1 < 20 and g0 < 3: continue
    calosc = o.name.startswith(('zawor', 'zaw_', 'okno', 'rura_sc'))
    for v, p in zip(o.data.vertices, q): v.co = mi @ (p+V((0, 0, pod((g0+g1)/2 if calosc else p.z))))
    o.data.update()
bpy.context.view_layer.update()
for o in SC.objects:
    if o.type == 'MESH': o.matrix_world = M.Scale(1.07, 4) @ obrot(60) @ o.matrix_world      # rozmiar jak laboratoria z gry
gotowe(SC, OUT, a[2] if len(a) > 2 else None)
