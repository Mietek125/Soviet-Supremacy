"""etapy_e.py: etapy budowy i uszkodzenia budynkow obcych, wspolne reguly dla wszystkich modeli z budynki_e.py.
Uszkodzenia (M2, M3) liczy ../../budynki/skrypty/etapy.py; dziury sa dobierane z modelu promieniem z gory. Budowa (B1-B3) rosnie od fundamentu: plyta, pnie szponow, sciany, na koncu szklo i swiatlo. Bez rusztowania."""
import czesci; from czesci import *
import re, budynki, budowa, etapy
from mathutils.geometry import convex_hull_2d
DUZE, SREDNIE, DOB = budynki.ETL, budynki.ET, ('B1', 'B2', 'M1', 'M2', 'M3')      # klatki: z praca, bez pracy, dobudowki i mosty
ETAPY = {**{k: DUZE for k in 'baza magazyn warsztat fabryka zbrojownia koszary lab_podstawowe lab_broni lab_syberytowe lab_biologiczne lab_opto lab_chemiczne lab_komputerowe fort'.split()},
         **{k: DOB for k in 'rozb_gasienice rozb_dziala rozb_rakiety rozb_radio rozb_radar rozb_syberyt rozb_szyjaca rozb_poduszkowce most_podstawowy most_ulepszony'.split()},
         **{k: SREDNIE for k in 'el_ropna el_sloneczna el_syberytowa szyb_naftowy kopalnia_syberytu umocnienie bunkier wiezyczka_auto wiezyczka_zdalna'.split()}}
PUSTE = ('most_podstawowy', 'most_ulepszony', 'szyb_naftowy', 'kopalnia_syberytu', 'umocnienie', 'wiezyczka_auto', 'wiezyczka_zdalna', 'el_sloneczna', 'el_ropna', 'rozb_radar')      # bez wnetrza: przez dziury nie widac stropow
SWIATLA = ('swiatlo', 'swiatlo_slabe', 'swiatlo_b', 'syberyt', 'ciecz_zolta')
PRACA = {'swiatlo': (214, 150, 255, 2.1), 'swiatlo_slabe': (190, 120, 255, 1.5), 'swiatlo_b': (150, 255, 245, 2.), 'syberyt': (130, 255, 150, 1.8), 'ciecz_zolta': (255, 214, 110, 1.7), 'szklo': (104, 112, 236, .62), 'szklo_jasne': (190, 200, 255, .7)}
naz = lambda o: re.sub(r'\.\d{3}$', '', o.name)
FUND = re.compile(r'plyta|pl_s|podstawa|podst_.*|stopa|wej_podl|wej_rampa|wyj_podl|wyj_pasy|wyj_rampa|dno|dno_s|talerz|tal_s'); SZKIELET = re.compile(r'szpon|dzwig|ow_z|ow_szpon|slup|luk|klatka|pas|ow_pas|rama|wal|fartuch|fart_g|filar|szprycha')
def bryly(SC): return [o for o in SC.objects if o.type == 'MESH' and o.name != 'Wypelnienie']
def zakres(o): z = [(o.matrix_world @ v.co).z for v in o.data.vertices]; return min(z), max(z)
def swiec(k):
    for n in SWIATLA: q = bpy.data.materials.get(n); q and setattr(q.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', q.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value*k)
def utnij(o, zz):      # obcina bryle na wysokosci zz i zostawia ja otwarta od gory
    if o.data.users > 1: o.data = o.data.copy()
    b = bmesh.new(); b.from_mesh(o.data); mi = o.matrix_world.inverted(); bmesh.ops.bisect_plane(b, geom=b.verts[:]+b.edges[:]+b.faces[:], plane_co=mi @ V((0, 0, zz)), plane_no=(mi.to_3x3() @ V((0, 0, 1))).normalized(), clear_outer=True); b.to_mesh(o.data); b.free(); o.data.update()
def zbuduj(SC, bud, et):
    r = random.Random(sum(map(ord, bud))); W = bryly(SC); h = max(zakres(o)[1] for o in W); ob = OB.inverted(); s = SC.view_layers[0]; dol = [V((q.x, q.y)) for o in W for v in o.data.vertices for q in (ob @ (o.matrix_world @ v.co),) if q.z < 9]; hu = [dol[i] for i in convex_hull_2d(dol)]; sr = V((sum(f(c.x for c in hu) for f in (min, max))/2, sum(f(c.y for c in hu) for f in (min, max))/2)); m = czesci.m; swiec(.18)
    z_szk, z_sc = {'B1': (.40, .17), 'B2': (2, .52), 'B3': (2, 2)}[et]; ma_plyte = any(re.fullmatch('plyta|podstawa|dno|talerz', naz(o)) for o in W)
    for o in W:
        a, b = zakres(o); n = naz(o); mat = o.data.materials[0].name if o.data.materials else ''
        if n.startswith('gl_') or n in ('ow_gl', 'igla', 'nic', 'nic_d'): bpy.data.objects.remove(o); continue
        if FUND.fullmatch(n): continue
        szk = bool(SZKIELET.fullmatch(n)); sw = mat.startswith(SWIATLA); szyba = mat.startswith('szklo')
        if et == 'B3':
            if szyba and a > h*.45 or sw and a > h*.62: bpy.data.objects.remove(o)
            continue
        if n in ('hala', 'wnetrze') or szyba and a > 7 or sw and a > h*(.3 if et == 'B2' else .06) or not szk and a > h*(z_sc-.02) or szk and a > h*z_szk: bpy.data.objects.remove(o); continue
        zz = h*(z_szk*r.uniform(.72, 1.12) if szk else z_sc)
        if b > zz: utnij(o, zz)
        if not o.data.vertices: bpy.data.objects.remove(o)
    if et == 'B3' or bud in ('umocnienie',): return
    if not ma_plyte and not bud.startswith('most'): G('bud', [tuple(sr+(c-sr)*.9) for c in hu], 0, 2.6, m['g3'], .6)
    if bud in PUSTE and bud not in ('el_ropna', 'rozb_radar'): return
    # wnetrze: nosny rdzen, gniazda aparatury i pojemniki na placu
    xs = [c.x for c in hu]; ys = [c.y for c in hu]; X0, X1, Y0, Y1 = min(xs), max(xs), min(ys), max(ys); L, S_ = X1-X0, Y1-Y0; dl, sz = (L, S_) if L >= S_ else (S_, L); os_ = (lambda u, v: (sr.x+u, sr.y+v)) if L >= S_ else (lambda u, v: (sr.x+v, sr.y+u)); k = 3 if dl > 90 else 2; z0 = 3
    for i in range(k):
        u = (i-(k-1)/2)*dl*.27; x, y = os_(u, 0); H_ = h*(.2 if et == 'B1' else .42)*(1.1 if i % 2 else .9); rr = min(sz*.16, 9); pierscien('bud', x, y, rr-1.8, rr, z0, H_, m['stal'], 22); walec('bud', x, y, rr-1.8, z0, H_*.5, m['ciem'], 22); [torus('bud', x, y, z, rr, .9, m['jas']) for z in (H_*.55, H_)]
        for t in (-1, 1): x2, y2 = os_(u+dl*.1, t*sz*.2); P('bud', (x2, y2, z0), (x2, y2, H_*1.25), 1.3, m['jas'], 8)
    for t in (-1, 1):
        a, b = os_(-dl*.36, t*sz*.2), os_(dl*.36, t*sz*.2); z = h*(.25 if et == 'B1' else .5); P('bud', (*a, z), (*b, z), 1.2, m['jas'], 8); [P('bud', (*os_(q*dl, t*sz*.2), z0), (*os_(q*dl, t*sz*.2), z), 1.1, m['stal'], 8) for q in (-.36, -.12, .12, .36)]
    for i in range(5 if et == 'B1' else 3):      # pojemniki z czesciami
        x, y = os_(r.uniform(-.4, .4)*dl, r.choice((-1, 1))*sz*r.uniform(.26, .36)); a = r.uniform(3.4, 5); o = klocek('bud', -a, a, -a*.75, a*.75, 0, a*1.4, m['sreb'] if i % 2 else m['jas'], OB @ M.Translation((x, y, z0)) @ obrot(r.uniform(-40, 40)), .9)
    if et == 'B1':
        for j in range(3): x, y = os_(dl*.05, sz*.06+j*3.2); q = os_(dl*.36, sz*.06+j*3.2); P('bud', (x, y, z0+1.5), (*q, z0+1.5), 1.5, m['g2'], 10)
def opis(SC, bud):      # wpis jak w budynki.B, z dziurami trafionymi w powierzchnie modelu
    bpy.context.view_layer.update(); W = bryly(SC); ob = OB.inverted(); p = [ob @ (o.matrix_world @ v.co) for o in W for v in o.data.vertices]; h = max(q.z for q in p); xs = [q.x for q in p]; ys = [q.y for q in p]; X, Y = (max(xs)-min(xs))/2, (max(ys)-min(ys))/2; cx, cy = (max(xs)+min(xs))/2, (max(ys)+min(ys))/2; dg = bpy.context.evaluated_depsgraph_get(); r = random.Random(sum(map(ord, bud))+3); sk = min(1., max(.42, (X*Y*h)**(1/3)/58))
    def cios(u, v, R_):
        x, y = cx+u*X, cy+v*Y; t = SC.ray_cast(dg, OB @ V((x, y, 400)), V((0, 0, -1)))
        if not t[0] or t[1].z < h*.25: q = min((q for q in p if q.z > h*.35), key=lambda q: (q.x-x)**2+(q.y-y)**2); return (q.x, q.y, q.z, R_*sk)
        return (x, y, t[1].z, R_*sk)
    s = r.choice((-1, 1)); o = dict(nr=sum(map(ord, bud)) % 90+1, h=h, ob=60, tnij=None, flek=1, arg=[], et=ETAPY[bud], swiatlo={k: v for k, v in PRACA.items() if k in bpy.data.materials}, skos=(h*.86, .30*h/X*s, .10*h/Y*r.choice((-1, 1))))
    o['M2'] = [cios(-.42*s, -.3, 11), cios(.5*s, .34, 10)]; o['M3'] = [cios(-.4*s, -.1, 19), cios(.42*s, .2, 16), cios(.02, -.55, 13), cios(-.78*s, .4, 13), cios(.8*s, -.35, 13)]
    if bud == 'rozb_radar': o['M2'] = [(-22, 26, 52, 5), (4, -42, 26, 5)]; o['M3'] = [(-20, 24, 50, 13), (6, 20, 40, 9), (4, -42, 26, 8), (-22, -34, 26, 9)]      # cienka czasza
    if bud.startswith(('most', 'umoc')) or h < 30: o['skos'] = (h*1.05, .22*h/X*s, 0)
    return o
def wlacz(SC, bud):      # wywolac przed gotowe(), gdy jest ustawiony ETAP
    et = os.environ['ETAP']; os.environ['BUD'] = bud
    for o in bryly(SC):      # obracana glowica wiezyczki ma osobne pliki
        if (naz(o).startswith('gl_') or naz(o) == 'ow_gl') == ('GLOW' not in os.environ): bpy.data.objects.remove(o)
        elif 'GLOW' in os.environ: o.matrix_world = M.Rotation(math.radians(-10*int(os.environ['GLOW'])), 4, 'Z') @ o.matrix_world      # GLOW = 0-5: glowica co 10 stopni miedzy kierunkami budynku
    budynki.B[bud] = opis(SC, bud)
    if 'DZIURY' in os.environ: import json; json.dump({k: budynki.B[bud][k] for k in ('M2', 'M3')}, open(os.environ['DZIURY']+'/'+bud+'.json', 'w')); os._exit(0)      # tylko miejsca dziur dla dodaj_do_moda.py
    budowa.zbuduj = zbuduj; st = etapy.etap
    def etap(SC, root, e, op):
        if e in ('M2', 'M3'): swiec(.55 if e == 'M2' else .12)
        st(SC, root, e, op)
        if bud in PUSTE: [bpy.data.objects.remove(o) for o in list(SC.objects) if naz(o) in ('bez_belka', 'bez_strop')]
    etapy.etap = etap
