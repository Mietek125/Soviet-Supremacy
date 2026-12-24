"""etapy_c.py: etapy budowy (B1, B2), pracy i uszkodzen budynkow cywilnych. Uszkodzenia liczy ../../budynki/skrypty/etapy.py, dziury trafiane promieniem w model.
Budowa rosnie od fundamentu, bez rusztowania: dom = zrab i wiezba, blok = stropy i slupy kolejnych kondygnacji z zurawiem, ratusz = mury bez dachu."""
from bryly import *
import re, budynki, budowa, etapy
ET = budynki.ETL; PRACA = {'okno': (255, 206, 120, 1.25), 'wnetrze': (255, 190, 110, .8), 'energia': (110, 240, 245, 1.9), 'szklo_lacznika': (110, 180, 200, .6)}
naz = lambda o: re.sub(r'\.\d{3}$', '', o.name)
def W_(): return [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.name != 'Wypelnienie']
def zakres(o): z = [(o.matrix_world @ v.co).z for v in o.data.vertices]; return min(z), max(z)
def zostaw(wz): [bpy.data.objects.remove(o) for o in W_() if not re.fullmatch('(?:%s)' % wz, naz(o))]
def usun(wz): [bpy.data.objects.remove(o) for o in W_() if re.fullmatch('(?:%s)' % wz, naz(o))]
def utnij(wz, zz, los=0):
    for o in W_():
        if not re.fullmatch('(?:%s)' % wz, naz(o)): continue
        h = zz-R.uniform(0, los); a, b_ = zakres(o)
        if a >= h: bpy.data.objects.remove(o); continue
        if b_ <= h: continue
        b = bmesh.new(); b.from_mesh(o.data); mi = o.matrix_world.inverted(); g = bmesh.ops.bisect_plane(b, geom=b.verts[:]+b.edges[:]+b.faces[:], plane_co=mi @ V((0, 0, h)), plane_no=(mi.to_3x3() @ V((0, 0, 1))).normalized(), clear_outer=True); b.to_mesh(o.data); b.free(); o.data.update()
def ciemne_okna():
    for n in ('okno', 'energia', 'wnetrze'):
        m = bpy.data.materials.get(n)
        if m:
            p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = 0; [m.node_tree.links.remove(l) for l in list(p.inputs['Base Color'].links)]; p.inputs['Base Color'].default_value = C(40, 48, 54)
def stos(x, y, z, L, m, n=3, r=1.5, os_='x'):
    for j in range(n):
        for i in range(n-j): d = (i-(n-j-1)/2)*r*2.05; w = z+r+j*r*1.8; P('bud', (x-L/2, y+d, w), (x+L/2, y+d, w), r, m) if os_ == 'x' else P('bud', (x+d, y-L/2, w), (x+d, y+L/2, w), r, m)
def dom(et):
    bal, des, rdz, kam = [bpy.data.materials[n] for n in ('bale', 'deski_j', 'czolo_bala', 'kamien')]; X0, X1, Y, ZS, ZK, YE, ZE = -50, 42, 34, 55, 96, 41, 52
    if et == 'B1':
        zostaw(r'fundament|fund_zebra|bal[012](_cz)?|zb_st|ganek_pod|komin'); utnij('komin', 34); utnij('bal2.*', 24)
        for x in (X0+3, -20, 12, X1-3): [P('bud', (x, t*(Y-5), 9), (x, t*(Y-5), 46 if (x+t) % 2 else 38), 1.8, bal, 10) for t in (-1, 1)]
        B('komin_dol', -28, -17, -14, -4, 9, 34, bpy.data.materials['cegla'], .5); stos(8, 8, 10, 40, rdz, 3, 2.4); stos(-6, -Y-13, 0, 46, bal, 4, 2.6); B('bud', 22, 34, -22, -12, 10, 17, des, .5)
    else:
        usun(r'sciany|dach.*|rynna|kalenica|ow_.*|konik|ogniwo.*|swietlik.*|nasada.*|talerz.*|antena|komin_g|okno_._?szkl|okno__szkl|strych_szkl|.*okiennica.*|zbiornik|zb_[os].*|zb_r|lampa_g|lawka.*|drewno|skrz.*|kabel|drzwi_[ws].*|ganek_(dach|r|w|kal|sz)|slon.*|komin_f')
        utnij('komin', 88); stos(-20, -Y-13, 0, 40, des, 3, 1.8)
        for x in np.linspace(X0-6, X1+6, 9): [P('bud', (x, 0, ZK-3), (x, t*YE, ZE-1), 1.7, des, 8) for t in (-1, 1)]; P('bud', (x, -19, ZK-22), (x, 19, ZK-22), 1.2, bal, 8)
        for y, z in ((0, ZK-3), (21, ZK-24), (-21, ZK-24), (YE-3, ZE), (-YE+3, ZE)): P('bud', (X0-8, y, z), (X1+8, y, z), 1.5, bal, 8)
        for j in range(5):      # poczatek deskowania jednej polaci
            u = .96-j*.1; loft('bud', [[(x, YE*v, ZK-(ZK-ZE)*v+d) for v, d in ((u, 0), (u-.085, 0), (u-.085, 1.6), (u, 1.6))] for x in (X0-7, X1-8-j*9)], des)
    B('bud', X0+3, X1-3, -Y+3, Y-3, 8, 10, des)
def blok(et):
    pl, sz, ram, stal, ce = [bpy.data.materials[n] for n in ('plyta', 'plyta2', 'rama', 'stal', 'cokol')]; zol = mat('zuraw', (206, 158, 48), .3, .3); rdza = mat('zbrojenie', (134, 84, 56), .3, .4); HP, Z0, X = 15.2, 9, 60; ciemne_okna(); r = random.Random(2)
    pelne, szkielet = ({'A': 0, 'B': 0}, {'A': 1, 'B': 1}) if et == 'B1' else ({'A': 4, 'B': 2}, {'A': 6, 'B': 4})
    zost = r'plac|cokol(_o)?|'+'|'.join(r'\w+_%d%s' % (f, k) for k in 'AB' for f in range(pelne[k]))
    if et == 'B2': zost += r'|lacz_c|lacz_szk|lacz_p|lacz_s|lacz_ok|lacz_or|wej_b|wej_c|wej_st|moz_(tlo|ram|sl|pr)'
    zostaw(zost); usun(r'(oszkl|oszkl_r|klima|balkon_r)_\d[AB]')
    if et == 'B2': utnij(r'lacz_.*', Z0+HP*2.6); utnij('moz_.*', Z0+HP*4)
    for k, yc in (('A', 46), ('B', -46)):
        for f in range(pelne[k], szkielet[k]+1):
            z = Z0+f*HP; B('bud', -X, X, yc-21.5, yc+21.5, z-1.4, z+1.4, pl, .3)
            top = f == szkielet[k]
            for x in np.linspace(-X+3, X-3, 7):
                for y in (-18.5, 0, 18.5):
                    if top: [P('bud', (x+a, yc+y+b, z), (x+a, yc+y+b, z+r.uniform(4, 9)), .5, rdza, 5) for a, b in ((-1.2, -1.2), (1.2, 1.2), (1.2, -1.2))]
                    else: B('bud', x-2, x+2, yc+y-2, yc+y+2, z, z+HP, sz)
            if not top and f == pelne[k]: [B('bud', a, a+19, yc+t*21-1, yc+t*21+1, z+1.4, z+HP-1.4, pl, .3) for a, t in ((-59, 1), (-19, 1), (20, -1), (-39, -1))]      # pierwsze plyty scian
        B('bud', 8, 24, yc-6, yc+8, Z0, Z0+szkielet[k]*HP+7, sz, .4)      # trzon windy
    if et == 'B1':
        B('bud', -24, 18, -22, 22, 2, 7, ce, .4); [B('bud', 34, 52, -15, 5, 2+i*2.6, 4+i*2.6, pl, .2) for i in range(4)]; stos(40, 16, 2, 26, rdza, 3, 1.2)
    ZT = 84 if et == 'B1' else 132      # zuraw wiezowy w miejscu windy
    for a, b in ((-3, -3), (3, -3), (3, 3), (-3, 3)): P('bud', (a, b, 2), (a, b, ZT), .8, zol, 6)
    for i, z in enumerate(np.arange(6, ZT-6, 7)): [P('bud', (*p, z), (*q, z+7), .5, zol, 5) for p, q in ((((-3, -3), (3, -3)), ((3, 3), (-3, 3)))[i % 2:i % 2+1][0], (((3, -3), (3, 3)), ((-3, 3), (-3, -3)))[i % 2])]
    B('bud', -5, 5, -5, 5, ZT, ZT+7, zol, .8); B('bud', 5, 7, -3, 3, ZT+2, ZT+6, bpy.data.materials['szyba']); P('bud', (0, 0, ZT+7), (0, 0, ZT+17), 1, zol, 6)
    for y in (-2, 2): P('bud', (-26, y, ZT+8), (62, y, ZT+8), .7, zol, 6)
    P('bud', (-4, 0, ZT+12), (60, 0, ZT+11), .7, zol, 6); [P('bud', (x, (-2, 2)[i % 2], ZT+8), (x+6, 0, ZT+11.6), .45, zol, 5) for i, x in enumerate(range(2, 56, 6))]; P('bud', (0, 0, ZT+17), (46, 0, ZT+11.5), .4, stal, 5); P('bud', (0, 0, ZT+17), (-24, 0, ZT+8), .4, stal, 5); B('bud', -28, -19, -4, 4, ZT+2, ZT+9, ce, .5)
    P('bud', (44, 0, ZT+8), (44, 0, ZT-26), .35, stal, 5); B('bud', 35, 53, -1, 1, ZT-38, ZT-26, pl, .2)
def opis(SC, bud):
    bpy.context.view_layer.update(); ob = OB.inverted(); p = [ob @ (o.matrix_world @ v.co) for o in W_() for v in o.data.vertices]; xs = sorted(q.x for q in p); ys = sorted(q.y for q in p); h = {'dom': 96, 'blok': 118}.get(bud) or max(q.z for q in p)*.8; X, Y = {'dom': (50, 38), 'blok': (60, 68)}.get(bud, (60, 45)); dg = bpy.context.evaluated_depsgraph_get(); sk = {'blok': 1.15}.get(bud, .9)
    def cios(u, v, R_): t = SC.ray_cast(dg, OB @ V((u*X, v*Y, 400)), V((0, 0, -1))); return (u*X+DX, v*Y, max(t[1].z if t[0] else h*.5, h*.3), R_*sk)
    o = dict(nr={'dom': 31, 'blok': 32, 'ratusz': 33}[bud], h=h, ob=60, tnij=None, flek=2, arg=[], et=ET, swiatlo={k: v for k, v in PRACA.items() if k in bpy.data.materials}, skos=(h*.92, .42, .16) if bud == 'dom' else (h*.93, -.34, .2) if bud == 'blok' else (h*.95, .4, -.2))
    o['M2'] = [cios(-.35, -.4, 12), cios(.55, .45, 11)]; o['M3'] = [cios(-.4, -.3, 20), cios(.42, .35, 18), cios(.05, -.7, 14), cios(-.75, .6, 15), cios(.8, -.55, 14)]; return o
def wlacz(SC, bud):
    et = os.environ['ETAP']; os.environ['BUD'] = bud; budynki.B[bud] = opis(SC, bud)
    if 'DZIURY' in os.environ: import json; json.dump({k: budynki.B[bud][k] for k in ('M2', 'M3', 'h')}, open(os.environ['DZIURY']+'/'+bud+'.json', 'w')); os._exit(0)
    budowa.zbuduj = lambda SC, b, e: (globals()[b](e), bpy.context.view_layer.update()); st = etapy.etap
    def etap(SC, root, e, op):
        if e in ('M2', 'M3'):      # po trafieniach czesc swiatel gasnie
            for n, k in (('okno', .5), ('wnetrze', .5), ('energia', .5)):
                m = bpy.data.materials.get(n)
                if m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value *= k if e == 'M2' else .05
        st(SC, root, e, op)
    etapy.etap = etap
