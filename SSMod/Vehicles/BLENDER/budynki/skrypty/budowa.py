"""budowa.py: etapy budowy z czesci modelu (Mietek 24.12.2026: budynek ma rosnac od fundamentu, bez rusztowania na pustym placu).
Kazdy etap zostawia wybrane czesci modelu i dokleja to, co widac tylko w budowie: plyte, wiazary, belki, puste zbiorniki, skrzynie. Wywoluje go etapy.etap dla B1, B2 i B3."""
import re, random; from scena import *
def _tf(bud):      # uklad modelu -> uklad sceny (to samo robi koniec skryptu danego budynku)
    return {'hangar': obrot(60), 'magazyn': obrot(60) @ M.Translation((-12, 0, 0)), 'szyby': M.Diagonal((.92, .92, .98, 1)) @ obrot(60), 'wieza_cisnien': obrot(-120), 'pieciokat': obrot(60) @ M.Translation((0, 5.2, 0)) @ obrot(180),
            'lab_ar': M.Scale(1.07, 4) @ obrot(60), 'lab_ru': M.Scale(1.07, 4) @ obrot(60), 'zaaw_ru': obrot(60) @ M.Scale(.93, 4)}.get(bud, M.Identity(4))
class Plac:
    def __init__(s, SC, bud): s.SC = SC; s.T = _tf(bud); s.r = random.Random(3); s.m = {}
    def zostaw(s, wz):      # zostaja tylko czesci, ktorych nazwa pasuje do wyrazenia
        w = re.compile(r'(?:%s)' % wz)
        for o in list(s.SC.objects):
            if o.type == 'MESH' and not w.fullmatch(re.sub(r'\.\d{3}$', '', o.name)): bpy.data.objects.remove(o)
        bpy.context.view_layer.update()
    def utnij(s, wz, z, los=0):      # pionowe czesci skrocone do wysokosci z (losowo nizej o los)
        w = re.compile(r'(?:%s)' % wz)
        for o in s.SC.objects:
            if o.type != 'MESH' or not w.fullmatch(re.sub(r'\.\d{3}$', '', o.name)): continue
            zz = z-s.r.uniform(0, los); mw = o.matrix_world; mi = mw.inverted()
            if o.data.users > 1: o.data = o.data.copy()
            for v in o.data.vertices:
                p = mw @ v.co
                if p.z > zz: p.z = zz; v.co = mi @ p
            o.data.update()
    def otworz(s, wz, prog=.9):      # usuwa gorne denko bryly (widac puste wnetrze)
        import bmesh; w = re.compile(r'(?:%s)' % wz)
        for o in s.SC.objects:
            if o.type != 'MESH' or not w.fullmatch(o.name): continue
            b = bmesh.new(); b.from_mesh(o.data); b.faces.ensure_lookup_table(); zm = max(v.co.z for v in b.verts); bmesh.ops.delete(b, geom=[f for f in b.faces if len(f.verts) > 8 and min(v.co.z for v in f.verts) > zm-.6], context='FACES'); b.to_mesh(o.data); b.free()
    def mat(s, n, k, z=.4, sk=.3, me=0.):
        if n not in s.m: s.m[n] = material('bud_'+n, C(*k), z, sk, None, me, .55, .3, .06)      # lekkie doswietlenie, wnetrze nie ginie w czerni
        return s.m[n]
    def kl(s, x0, x1, y0, y1, z0, z1, m, f=0, t=None): return klocek('bud', x0, x1, y0, y1, z0, z1, m, s.T @ t if t is not None else s.T, f)
    def pr(s, p, q, r, m, k=8): return pret('bud', s.T @ V(p), s.T @ V(q), r, m, k)
    def lam(s, pts, r, m, k=8): [s.pr(pts[i], pts[i+1], r, m, k) for i in range(len(pts)-1)]
    def rurka(s, x, y, r0, r1, z0, z1, m, k=32):      # pusty walec
        c = [(math.cos(2*math.pi*i/k), math.sin(2*math.pi*i/k)) for i in range(k)]; v = [(x+r*a, y+r*b, z) for r, z in ((r1, z0), (r1, z1), (r0, z1), (r0, z0)) for a, b in c]
        o = siatka('bud', v, [(j*k+i, j*k+(i+1) % k, (j+1) % 4*k+(i+1) % k, (j+1) % 4*k+i) for j in range(4) for i in range(k)], m, s.T); return o
    def dzwigar(s, p, q, h, m, r=.7, n=6):      # kratownica: dwa pasy i krzyzulce
        p, q = V(p), V(q); H_ = V((0, 0, h)); s.pr(p, q, r, m); s.pr(p+H_, q+H_, r, m)
        for i in range(n): a, b = p.lerp(q, i/n), p.lerp(q, (i+1)/n); s.pr(a+H_*(i % 2), b+H_*((i+1) % 2), r*.7, m, 6)
    def skrzynia(s, x, y, z, a, m, kat=None): s.kl(-a, a, -a*.8, a*.8, 0, a*1.5, m, .5, M.Translation((x, y, z)) @ obrot(s.r.uniform(-25, 25) if kat is None else kat))
    def stos(s, x, y, z, L, m, n=3, os_='x'):      # stos belek
        for j in range(n):
            for i in range(n-j): d = (i-(n-j-1)/2)*3; w = z+1.3+j*2.4; s.pr((x-L/2, y+d, w), (x+L/2, y+d, w), 1.25, m) if os_ == 'x' else s.pr((x+d, y-L/2, w), (x+d, y+L/2, w), 1.25, m)

def hangar(P, e):
    beton, stal, jas, drew = P.mat('beton', (122, 124, 122)), P.mat('stal', (118, 130, 140), .35, .2, .2), P.mat('jasna', (176, 186, 192), .3, .3, .2), P.mat('skrzynia', (140, 146, 146), .4)
    ciem, blach = P.mat('ciemna', (52, 56, 62)), P.mat('blacha', (92, 104, 112), .4, .2, .1); tur = P.mat('turkus', (56, 112, 116), .4); ZR = 72.
    if e == 'B1': P.zostaw(r'bok-?\d_(naroze|naroze_listwa|filar\d|stopa\d|rura30)|klatka_poz[01]|klatka_pion\d|bok-?1_(wneka|zal)[03].*'); P.utnij('klatka_pion.*', 34, 12)
    else: P.zostaw(r'bok-?\d_(?!blok[0-2456]|listwa[0-2456]|okno[13]).*|klatka_.*|kolnierz.*|podbicie|tyl|brama.*|szew(0|6|12|18)|siodlo1|oprawa?w?\d')
    P.kl(-56, 72, -29, 29, 0, 3, beton, .8); [P.kl(-54+i*21, -53.2+i*21, -28, 28, 3, 3.4, ciem) for i in range(7)]
    # wiazary: slupy z modelu, u gory luk dachu
    wi = [(-33, ZR-14), (-28, ZR-4), (-20, ZR-1), (-12, ZR+3), (0, ZR+5), (12, ZR+3), (20, ZR-1), (28, ZR-4), (33, ZR-14)]
    for x in (-46, -12, 12, 36, 62): P.lam([(x, y, z) for y, z in wi], 2., stal if e == 'B2' else jas, 8); [P.pr((x, s*33, 56), (x, s*33, ZR-13), 2., stal, 8) for s in (-1, 1)]
    for y, z in ((-20, ZR-1), (0, ZR+5), (20, ZR-1)): P.pr((-46, y, z), (62, y, z), 1., stal)
    # w srodku: zbiorniki i skrzynie na odczynniki, w B2 takze pomost
    for x, h in ((-30, 26), (-8, 32), (46, 28)): P.rurka(x, 5, 7.4, 9, 3, h if e == 'B2' else h*.62, tur if x == -8 else stal, 24); P.rurka(x, 5, 0, 7.4, 6, 7, ciem, 24)
    for x, y, a in ((20, -14, 5), (28, -8, 4), (-46, -10, 4.5), (-20, -18, 4)): P.skrzynia(x, y, 3, a, drew)
    P.stos(18, 16, 3, 26, jas)
    if e == 'B1':
        for s in (-1, 1): P.pr((-46, s*31, 30), (62, s*31, 30), 1.1, stal); [P.pr((x, s*32, 5), (x+22, s*32, 30), .7, jas) for x in (-10, 38)]
        P.dzwigar((-56, -20, 3), (-56, 20, 3), 9, stal)
    else:
        for s in (-1, 1): P.kl(-56, 72, *sorted((s*27, s*28.6)), 3, 56, blach)
        P.kl(-50, 68, 18, 27, 40, 41.5, stal); P.kl(38, 60, -20, 20, ZR-1, ZR+1.2, blach, .5); [P.kl(38+i*5, 39+i*5, -20, 20, ZR+1.2, ZR+1.9, jas) for i in range(5)]

def magazyn(P, e):
    beton, stal, jas, ciem = P.mat('beton', (116, 116, 124)), P.mat('stal', (120, 122, 136), .35, .2, .2), P.mat('jasna', (176, 186, 196), .3, .3, .2), P.mat('ciemna', (52, 52, 60)); drew = P.mat('skrzynia', (142, 150, 158), .4)
    ZE = [(-33, 3), (-27.6, 60), (-25, 71), (-19, 77), (19, 77), (25, 71), (27.6, 60), (33, 3)]; WE = [(-26, 3), (-21, 55), (-15, 66), (15, 66), (21, 55), (26, 3)]
    if e == 'B1': P.zostaw(r'podloga|krata_.*|szyna|rama\d_stopa|paka2|pole\d_ow_tyl')
    else: P.zostaw(r'podloga|krata_.*|szyna|prog|rama\d_(?!lampa|kreska|swiatlo).*|pole\d_(sciana|gzyms|klin|podluznica|zebro\d|kr.*|ow_.*)|wn_.*|nadproze|paka.*|tyl|tyl_(slup|brama)')
    P.kl(-64, 70, -30, 30, 0, 2, beton, .6)
    # szklany dach: na razie same podluznice i zebra, bez szyb
    for y, z in ((0, 75), (-17, 70), (17, 70)): P.pr((-54, y, z), (54, y, z), .9, stal)
    if e == 'B1':
        for x in (-54, 0, 54):      # szkielet kazdej ramy: dwa rzedy luków z poprzeczkami
            for q in (-9, 9): P.lam([(x+q, y, z) for y, z in ZE], 1.5, jas if q > 0 else stal); P.lam([(x+q, y, z) for y, z in WE], .9, stal, 6); [P.pr((x+q, *a), (x+q, *b), .6, stal, 6) for a, b in ((ZE[1], WE[1]), (ZE[2], WE[1]), (ZE[3], WE[2]), (ZE[4], WE[3]), (ZE[5], WE[4]), (ZE[6], WE[4]))]
            for y, z in ZE[1:-1]+[(-30.3, 32), (30.3, 32)]: P.pr((x-9, y, z), (x+9, y, z), .9, stal, 6)
            [P.pr((x-9, s*30.3, 32), (x+9, s*33, 3), .6, stal, 6) for s in (-1, 1)]
        for s in (-1, 1): P.pr((-54, s*28, 58), (54, s*28, 58), 1.1, stal); P.pr((-54, s*30.6, 30), (54, s*30.6, 30), .9, stal); P.kl(-45, 45, *sorted((s*26, s*28.5)), 2, 12, drew, .5)
        for i, (x, y, a_) in enumerate(((50, 10, 5), (52, -13, 4.2), (-20, 10, 5), (-26, -8, 4.5), (6, -14, 4))): P.skrzynia(x, y, 3, a_, drew)
        P.stos(-10, 0, 2, 34, jas)
    else:
        P.kl(-38, -16, -18, 6, 72, 73.2, stal); P.skrzynia(-28, 0, 3, 6, drew); P.stos(0, 0, 2, 30, jas)

def szyby(P, e):
    beton, stal, jas, drew, ciem = P.mat('beton', (108, 114, 120)), P.mat('stal', (118, 130, 144), .35, .2, .2), P.mat('jasna', (182, 192, 202), .3, .3, .2), P.mat('skrzynia', (142, 148, 150), .4), P.mat('ciemna', (50, 56, 64)); ziel = P.mat('zielen', (78, 118, 74), .5, .5)
    if e == 'B1': P.zostaw(r'cokol|zebro\d_(dach_j|filar-?1|stopa-?1|filar_w-?1)|s[03]_(panel|zeb).*|portal1|schod1_.*')
    else: P.zostaw(r'cokol|zebro\d_.*|s\d_(sciana|gzyms|gz_c|okno_d|okno_p|panel|zeb|listwa).*|s[0-3]_(kalenica)|s0_(szyba|tyl_szyba|obw.*|podzial|kr_.*)|s1_(kr_x\d|obw_b\d|podzial)|szczyt.*|szcz_(?!o|g-?1).*|przyp.*|portal.*|schod.*|drzwi.*')
    P.kl(-70, 70, -31, 31, 3, 4.6, beton); [P.kl(-68+i*22.5, -67.2+i*22.5, -30, 30, 4.6, 5, ciem) for i in range(7)]
    for z, y in ((42, 31), (66.5, 0), (42, -31), (60, 22), (60, -22)): P.pr((-68, y, z), (68, y, z), 1.1, stal)
    # hodowla: stoly z roslinami i dwa zbiorniki
    for x in (-50, -18, 18, 50):
        P.kl(x-11, x+11, 6, 16, 11, 12.6, jas, .3); [P.kl(x+q-1, x+q+1, 10, 12, 4, 11, ciem) for q in (-9, 9)]
        if e == 'B2': [P.skrzynia(x-8+i*5.3, 11, 12.6, 1.9, ziel, 0) for i in range(4)]
    for x in (-34, 34): P.rurka(x, -8, 5.6, 7, 4, 17 if e == 'B1' else 27, stal, 24); P.rurka(x, -8, 0, 5.6, 7, 8, ciem, 24)
    for x, y, a in ((-6, -16, 5), (4, -10, 4), (56, -18, 4.5), (-56, -16, 4.5)): P.skrzynia(x, y, 4.6, a, drew)
    P.stos(0, 22, 4.6, 28, jas)
    if e == 'B1':
        for s in (-1, 1): P.pr((-68, s*31, 21), (68, s*31, 21), 1., stal); [P.pr((x, s*31, 6), (x+30, s*31, 40), .7, jas) for x in (-34, 2)]

def wieza_cisnien(P, e):
    stal, jas, ciem, drew, blach = P.mat('stal', (128, 132, 142), .35, .2, .3), P.mat('jasna', (182, 190, 194), .3, .3, .2), P.mat('ciemna', (40, 42, 48)), P.mat('skrzynia', (142, 146, 146), .4), P.mat('blacha', (112, 116, 126), .35, .15, .25); W = lambda r, w, z: (r*math.cos(math.radians(w)), r*math.sin(math.radians(w)), z)
    dol = r'podest|noga.*'
    if e == 'B1': P.zostaw(dol); P.utnij(r'podest', 1.6)
    elif e == 'B2': P.zostaw(dol+r'|dno|obrecz_50.*|obrecz_tlo50|zebro\d+|wspornik\d+_50\.5|wspornik\d+_50'); P.utnij('zebro.*', 78, 14)
    else: P.zostaw(dol+r'|dno|obrecz_.*|obrecz_tlo.*|zebro.*|wspornik.*|dr_pion.*|dr_szczebel[0-3].*')
    # rama pod zbiornikiem: pierscien i belki na nogach
    P.rurka(0, 0, 24, 27, 46, 50, stal, 40); [P.pr(W(26, w, 48), W(26, w+180, 48), 1.3, stal) for w in (43, 86, 128)]
    for w0, w1 in ((-137, -94), (-94, -52), (50, 92), (92, 134)): P.pr(W(41, w0, 32), W(41, w1, 32), .9, jas); P.pr(W(41, w0, 5), W(41, w1, 31), .6, stal, 6)
    P.rurka(0, 0, 5, 7, 1.6, 14 if e == 'B1' else 45, blach, 20); P.kl(-9, 9, -9, 9, 1.6, 5, ciem, .8)      # pompa i pion zasilajacy
    if e == 'B1':
        for w in range(0, 360, 60): P.pr(W(25.5, w, 50), W(25.5, w, 50+(24, 12, 20, 8, 16, 26)[w//60]), 1., jas)
        P.skrzynia(24, 8, 1.6, 4.5, drew); P.skrzynia(-20, -20, 1.6, 4, drew); P.stos(2, -30, 1.6, 22, jas); P.rurka(-14, 26, 9, 11, 1.6, 8, stal, 28)
    else:
        z = 70 if e == 'B2' else 96; P.rurka(0, 0, 24.4, 26, 52, z, blach, 48); P.rurka(0, 0, 0, 24.4, 53, 54, ciem, 40); P.rurka(0, 0, 4, 5.6, 54, z-6, stal, 20)
        for q in range(4): P.pr(W(5, q*90+20, z-9), W(24.4, q*90+20, z-9), 1., jas)
        for q in (60, 75, 90):
            if q < z: P.rurka(0, 0, 23.4, 24.5, q, q+1.4, stal, 40)
        if e == 'B2': P.skrzynia(24, 8, 1.6, 4.5, drew); P.stos(2, -30, 1.6, 22, jas, 2)
        else: [P.lam([W(25, w, 96), W(23, w, 104), W(15, w, 108)], .9, jas) for w in range(0, 360, 45)]; P.rurka(0, 0, 13.5, 15.5, 107, 108.6, stal, 32)

def wieza_syberyt(P, e):      # ulepszenie: na starej dwupietrowej wiezy (w B1 to sprite z gry) rosnie trzecie pietro
    stal, jas, bl, ciem = P.mat('stal', (122, 134, 142), .35, .2, .2), P.mat('jasna', (178, 188, 192), .3, .3, .2), P.mat('blacha', (196, 204, 198), .45, .13), P.mat('ciemna', (34, 37, 40)); R, HW = 34.3, 24.5; W = lambda r, w, z: (r*math.cos(math.radians(w)), r*math.sin(math.radians(w)), z)
    if e == 'B1':
        P.zostaw(r'Maszt\d'); P.utnij('Maszt.*', 104, 16)
        for c in (-60, 60, 180):
            for w, h in ((-HW, 100), (HW, 90)): P.pr(W(R-1, c+w, 70), W(R-1, c+w, h-(c == 60)*12), 1.7, stal)
        for c in (0, 120, 240): [P.pr(W(R-.6, c+w, 71), W(R-.6, c+w, 71+h), .6, jas, 6) for w, h in ((-24, 14), (-8, 20), (8, 9), (24, 17))]
        return
    nizej = r'Skrzynia\d_(slup.*|(belka|wneka)[012]|(lamela|szpros|rama)[01]_.*)|Krata\d_(obrecz[012]|poziom[01]_.*|pion\d|plytka[012])|Rdzen|Skrzynia\d_korpus'
    if e == 'B2': P.zostaw(nizej+r'|Maszt[01]'); P.utnij(r'Krata\d_pion.*', 98, 22); P.utnij('Maszt.*', 128, 10)
    else: P.zostaw(nizej+r'|Skrzynia\d_nadproze|Skrzynia1_dach|Skrzynia[01]_(lamela|szpros|rama)2_.*|Krata\d_(poziom2_[12]|drut_gora)|Krata0_(korona.*|poziom2_.*)|Maszt\d'); P.utnij('Maszt.*', 142, 8)
    P.utnij(r'Skrzynia\d_wneka2', 76)
    if e == 'B2': P.utnij(r'Skrzynia\d_korpus', 72); P.utnij('Rdzen', 92)
    else: P.utnij(r'Skrzynia[02]_korpus', 72)
    for c in ((-60, 60, 180) if e == 'B2' else (-60, 180)):      # szkielet skrzyni trzeciego pietra nad dachem starej
        daszek('bud', 3.8, 5.2, 30.6, 14.2, 74.5, 2.6, bl, obrot(c)); [P.pr(W(8, c+w*1.6, 73), W(8, c+w*1.6, 104), 1., stal) for w in (-HW, HW)]
        for z in ((104,) if e == 'B2' else (90, 104)): P.lam([W(8, c-39, z), W(R-2, c-HW, z), W(R-2, c+HW, z), W(8, c+39, z)], 1., jas)
        P.pr(W(R-2, c-HW, 78), W(R-2, c+HW, 102), .7, jas, 6)

def pieciokat(P, e):      # ulepszenie: nowa obudowa rosnie wokol starej dobudowki rakietowej (sprite z gry w B1 i B2)
    stal, jas, ciem, drew = P.mat('stal', (104, 110, 120), .35, .2, .2), P.mat('jasna', (178, 170, 176), .3, .3), P.mat('ciemna', (44, 46, 52)), P.mat('skrzynia', (142, 144, 144), .4); ob = [(9.8, 32), (31, 0), (9.8, -32), (-11.7, -14.5), (-11.7, 14.5)]; w = [(x*.95, y*.95) for x, y in ob]
    sc = r'(slup2?|dol|prog|lacznik\d+|wneka\d+|polka\d+|nadproze\d+|przegroda\d+_\d|wspornik\d+)_\d'
    if e == 'B1': P.zostaw(r'naroze\d|stopa|dol_\d|prog_\d|slup2?_\d|wylot|wylot_kol|wylot_dziura'); P.utnij(r'naroze.*|slup.*', 52, 18); z = 40
    elif e == 'B2': P.zostaw(r'naroze\d|stopa|cylinder|szew(_j)?0|wylot.*|(slup2?|dol|prog|lacznik13|wneka13|polka13|nadproze13|przegroda13_\d|wspornik13)_\d|tyl|tyl_zebro\d|tyl_p|tyl_pz\d'); P.utnij('cylinder', 30); P.utnij(r'tyl(_.*)?', 26, 3); P.utnij(r'slup.*', 49); z = 48
    else: P.zostaw(r'naroze\d|stopa|cylinder|szew.*|wlaz.*|wylot.*|'+sc+r'|tyl.*|bryla|pas\d|dno|rynna.*|rakieta[01]_0|ow_pas0_0|nos_spod|ow_tyl'); z = 0
    if z:
        for i in range(5): P.pr((*w[i], z), (*w[(i+1) % 5], z), 1.1, stal); P.pr((*w[i], 3), (*w[(i+1) % 5], z-4 if e == 'B1' else 26), .6, jas, 6) if e == 'B1' and i in (0, 1, 2) else None
    else:
        [P.pr((x, y, 47), (x-1, y, 56), .9, jas) for x, y in ((-18, 13), (-28, 5), (-28, -5), (-18, -13))]; P.lam([(-12, 14, 56), (-19, 14, 56), (-29, 5.5, 56), (-29, -5.5, 56), (-19, -14, 56), (-12, -14, 56)], .9, jas); P.pr((-12, 0, 56), (-29, 0, 56), .8, jas)

def lab_ar(P, e):      # wysokosci po rozciagnieciu modelu (DH = 28)
    drew, ciem, rdza, zel, plot = P.mat('drewno', (118, 86, 52), .5), P.mat('ciemna', (58, 42, 28)), P.mat('rdza', (146, 100, 56), .5), P.mat('zelazo', (78, 70, 60), .45), P.mat('plotno', (190, 168, 122), .4); R_, ZK = 27.5, 1.62
    pod = lambda z: z+28*min(1, max(0, (z-4)/20)); Pk = lambda x, t, r=R_: (x, r*math.cos(t), pod(4+r*ZK*math.sin(t)))
    stale = r'deska.*|zebro.*|podest|palenisko|beczka.*|worek.*|kadz_z.*'
    if e == 'B1': P.zostaw(stale+r'|kadz[01]|obrecz')
    else: P.zostaw(stale+r'|kadz.*|kociol|obrecz|ow_obrecz|nit\d+|zar|krokiew.*|dach_l|dach_p|latka[13]|ow_dach[12]|szczyt.*|wejscie.*|nadproze.*|zaslona.*|rura_sc.*|dzban.*|zbiornik|zb_obrecz.*')
    if e != 'B1': P.zostaw(r'(?!zbiornik|zb_).*')
    X = [-55, -36, -17, 34, 55]
    for t in (.35, .8, 1.25, 1.89, 2.34, 2.79):      # laty miedzy zebrami, czesc jeszcze nie przybita
        a, b = (-55, 55) if e == 'B1' and t in (.8, 1.89, 2.34) else ((-55, 34) if e == 'B1' else (-36, 34)); P.lam([Pk(x, t) for x in np.linspace(a, b, 6)], 1., drew, 6)
    for x in (-45, -27, 0, 17, 45): P.lam([Pk(x, t, R_-.5) for t in np.linspace(0, math.pi if x != 0 or e == 'B2' else 1.3, 12)], .9, rdza if x in (0, 17) else drew, 6)
    if e == 'B1':
        [P.pr((x, s*26, 2), (x, s*26, 40), 1.5, drew) for x in (-46, 0, 17, 45) for s in (-1, 1)]; P.kl(36, 50, -14, -2, 3, 12, drew, .5); P.stos(-34, -4, 3, 28, drew); P.stos(44, 12, 3, 16, rdza, 2); P.kl(-50, -40, 4, 16, 3, 9, plot, 1.5)
        P.lam([(-28, -24, 3), (-28, -9, 52)], .8, drew, 6); P.lam([(-22, -24, 3), (-22, -9, 52)], .8, drew, 6); [P.pr((-28, -24+q*2.1, 3+q*7), (-22, -24+q*2.1, 3+q*7), .6, drew, 6) for q in range(1, 7)]
    else:
        P.stos(-27, 6, 3, 16, drew); P.kl(-33, -20, -18, -8, 3, 14, drew, .5)

def lab_ru(P, e):      # wysokosci po rozciagnieciu modelu (DH = 18)
    ciol, braz, stal, ciem, oliw = P.mat('oliwka', (74, 82, 56), .6), P.mat('braz', (108, 92, 60), .5), P.mat('stal', (146, 152, 128), .35, .3, .3), P.mat('ciemna', (40, 42, 32)), P.mat('oliwka_j', (94, 110, 74), .6)
    baza = r'cokol|zeberko\d+|oblew\d|wejscie_c|wejscie'
    if e == 'B1': P.zostaw(baza)
    else: P.zostaw(baza+r'|srodek|pas|reaktor\d|klatka\d_\d+|wziernik\d_.*|wz_rama.*|kolektor.*|zasil[0-2]|chlodnica\d|lamela.*|okno.*|latka[03]'); P.otworz(r'reaktor\d')
    if e == 'B1':
        P.kl(-50, 50, -24, 24, 14, 16, ciem); [P.kl(-49+i*14, -48+i*14, -24, 24, 16, 16.6, braz) for i in range(8)]
        for i, x in enumerate((-35, 0, 35)):      # reaktory: puste plaszcze roznej wysokosci na fundamentach
            P.rurka(x, 5, 13.6, 15.4, 16, (44, 30, 37)[i], (oliw, braz, oliw)[i], 32); P.rurka(x, 5, 0, 13.6, 17, 18, ciem, 32); P.rurka(x, 5, 15.2, 16.6, 16, 19, stal, 32); [P.pr((x+14.4*math.cos(w), 5+14.4*math.sin(w), 16), (x+14.4*math.cos(w), 5+14.4*math.sin(w), 53), .9, stal, 6) for w in np.arange(.4, 6.3, 1.257)]
        for y, z in ((-29.3, 42), (29.3, 42), (-20, 55), (20, 55)): P.pr((-51, y, z), (51, y, z), 1.1, braz)
        for x in (-51, -26, -9.5, 9.5, 26, 51): [P.pr((x, s*29.6, 12), (x, s*29.6, 36), 1.4, ciol) for s in (-1, 1)]
        P.stos(18, -17, 16, 24, stal); P.kl(-22, -13, -21, -13, 16, 24, braz, .8); P.kl(38, 46, -21, -14, 16, 23, ciol, .8)
    else:
        for x in (-35, 0, 35):
            P.rurka(x, 5, 0, 13.4, 58, 59, ciem, 32); P.rurka(x, 5, 3, 4.4, 59, 72, stal, 16); [P.pr((x+4*math.cos(w), 5+4*math.sin(w), 66), (x+13*math.cos(w), 5+13*math.sin(w), 64), .8, stal, 6) for w in (.5, 2.6, 4.7)]
        for s in (-1, 1): P.rurka(s*17.5, 20, 3.4, 5.4, 52, 58, ciol, 18)

def zaaw_ru(P, e):
    ciol, braz, stal, ciem = P.mat('oliwka', (74, 82, 56), .6), P.mat('braz', (104, 92, 58), .5), P.mat('stal', (146, 152, 134), .35, .3, .3), P.mat('ciemna', (46, 48, 38)); W = lambda r, w, z: (r*math.cos(math.radians(w)), r*math.sin(math.radians(w)), z)
    if e == 'B1': P.zostaw(r'stopa|zeberko\d+|szew\d|stopa_[bo]-?1|lacze.*|tunel[01]|lufa_[sp].*')
    else: P.zostaw(r'(?!kula|obrecz_k|glowica|kulka|kabel|kab_o|lufa$|lufa_[co]|ow_lufa|latka[024]|dysk-?1_[23]|szpon_z|ow_opaska).*'); P.zostaw(r'(?!szpon[13]$|szpon_p[13]).*')
    if e == 'B1':
        P.rurka(0, 0, 0, 30, 2, 5, ciem, 40); [P.kl(-28, 28, -.6, .6, 5, 5.8, braz, 0, obrot(a)) for a in (0, 60, 120)]
        P.rurka(0, 0, 18.4, 20.4, 33.6, 36, stal, 36); P.rurka(0, 0, 28.4, 29.6, 17, 18.6, braz, 36); P.rurka(0, 0, 7, 9, 5, 21, stal, 24); P.rurka(0, 0, 0, 7, 9, 10, ciem, 24)
        [P.pr(W(8, a, 19), W(19, a, 34), .9, stal, 6) for a in (45, 135, 225, 315)]; [P.pr((0, s*43, 14), (0, s*43, 24), 2.4, stal, 12) for s in (-1, 1)]
        P.kl(14, 22, -14, -7, 5, 12, braz, .8); P.stos(-14, 12, 5, 16, stal, 2)
    else: P.pr((0, 0, 34), (0, 0, 42), 2., stal); P.rurka(0, 0, 3, 5.4, 40, 42, stal, 20)
def zbuduj(SC, bud, et):
    globals()[bud](Plac(SC, bud), et); bpy.context.view_layer.update()
