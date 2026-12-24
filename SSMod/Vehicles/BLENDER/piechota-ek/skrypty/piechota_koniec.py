# Poprawki po zlozeniu ciala: kolory stref, plyty na nogach i rekach, helm.
SKOS = []
def przemaluj(o, warunek, mt):
    o.data.materials.append(mt); k = len(o.data.materials)-1
    for f in o.data.polygons:
        if warunek(f.center): f.material_index = k
ob_ = lambda n: bpy.data.objects.get(n)
def plyta(nm, S, z0, z1, mt, th, kat=70, off=.004, src='spodnie_'):      # wygieta plyta z przodu nogi
    s = 1 if S == 'L' else -1; T_ = bvh([ob_(src+S)] if src == 'spodnie_' else [ob_('but_cholewa_'+S), ob_('spodnie_'+S)]); R = []
    for i in range(7):
        z = z0+(z1-z0)*i/6; r = []
        for j in range(9): a = radians(-kat+2*kat*j/8); d = V((sin(a), -cos(a), 0)); h = T_.ray_cast(V((s*.092, 0, z))+d*.4, -d); r.append(h[0]+d*off if h[0] else V((s*.092, 0, z))+d*.08)
        R.append(r)
    vs, fs = grid(R); w0 = ob_('spodnie_'+S); vn = {g.index: g.name for g in w0.vertex_groups}; from mathutils.kdtree import KDTree; kd = KDTree(len(w0.data.vertices)); [kd.insert(v.co, v.index) for v in w0.data.vertices]; kd.balance()
    zm = V((s*.092, 0, (z0+z1)/2)); v = w0.data.vertices[kd.find(zm)[1]]; W_ = {vn[g.group]: g.weight for g in v.groups}; c = (R[1][0]-R[0][0]).cross(R[0][1]-R[0][0]); fs = fs if c.length < 1e-9 or (R[3][4]-V((s*.092, 0, R[3][4].z))).dot(c) > -9 else fs
    o = mk(nm+'_'+S, vs, fs, mt, rigid(W_), solid=th, offs=0, bevel=.003); return o
if KLASA in ('x-las', 'x-rak', 'u-las'):
    for S in 'LR':
        if KLASA != 'u-las': plyta('nakolannik', S, .575, .455, M_PANC, .020, 60, .012)
        if KLASA == 'x-rak': plyta('udo', S, .800, .600, M_PANC, .018, 140, .012); plyta('golen', S, .420, .170, M_PANC, .018, 150, .010, 'but')
        if KLASA == 'x-las': plyta('golen', S, .400, .200, M_PANC, .014, 60, .006, 'but')
        if KLASA == 'u-las': plyta('nakolannik', S, .580, .450, M_PANC, .020, 60, .008)
if KLASA in ('x-las', 'x-rak', 'x-lsn', 'u-ogn', 'u-lsn', 'x-ogn', 'u-las'):      # rekawice
    mr = {'u-las': M_PANC if KLASA == 'u-las' else None}.get(KLASA) or M_BUT
    for o in OBJ:
        if o.name.startswith(('dlon_', 'palec_', 'zacisk_', 'kciuk_')): o.data.materials.clear(); o.data.materials.append(mr)
if KLASA == 'x-rak':      # helm zaslaniajacy cala glowe
    HT = [(1.500, .062, .070, .0), (1.525, .078, .092, -.006), (1.560, .092, .112, -.010), (1.610, .104, .134, -.012), (1.665, .107, .134, -.008), (1.720, .098, .118, .000), (1.765, .074, .090, .004), (1.790, .040, .050, .006), (1.797, .012, .015, .006)]
    H_ = mk('czapka_helm', *grid([[V((a*sin(2*pi*j/28), c-b*cos(2*pi*j/28), z)) for j in range(28)] for z, a, b, c in HT], True, True), M_PANC, rigid({'Head': 1}), sub=1); HB = bvh([H_])
    def nah(nm, kat, z0, z1, mt, off, th):
        R = []
        for i in range(5):
            z = z0+(z1-z0)*i/4; r = []
            for j in range(15): a = radians(-kat+2*kat*j/14); d = V((sin(a), -cos(a), 0)); h = HB.ray_cast(V((0, -.004, z))+d*.5, -d); r.append(h[0]+d*off)
            R.append(r)
        mk(nm, *grid(R), mt, rigid({'Head': 1}), solid=th, offs=0, bevel=.002)
    nah('czapka_helm_wizjer', 62, 1.690, 1.645, M_SWIATLO, .003, .008); nah('czapka_helm_brew', 72, 1.715, 1.694, M_PANC2, .006, .016); nah('czapka_helm_kratka', 34, 1.605, 1.545, M_PANC2, .004, .014)
    box('czapka_helm_grzebien', (0, .010, 1.786), (.020, .100, .034), M_PANC2, rigid({'Head': 1}), bevel=.006)
    for s in (1, -1): disc('czapka_helm_ucho_%+d' % s, V((s*.104, .0, 1.645)), V((s, 0, 0)), .032, .018, M_PANC2, rigid({'Head': 1}))
if KLASA == 'x-rak':      # osobne materialy helmu: po nazwie czapka* pakowanie wie, ze helm ma zakrywac glowe z gry
    KOP = {}
    for o in OBJ:
        if o.name.startswith('czapka_'):
            m_ = o.data.materials[0]
            if m_ not in KOP: KOP[m_] = m_.copy(); KOP[m_].name = 'czapka_'+m_.name
            o.data.materials[0] = KOP[m_]
if KLASA == 'u-cyw' and not KOB:      # lewa polowa stroju w kolorze strony
    for n in ('tors', 'tunika_dol', 'kolnierz_stojka', 'miednica'): przemaluj(ob_(n), lambda c: c.x > 0, M_SIDE)
    for n in ('rekaw_L', 'spodnie_L'): przemaluj(ob_(n), lambda c: True, M_SIDE)
if KLASA == 'u-cyw' and KOB:      # koszula na ramiaczkach, lampasy
    o = ob_('tors'); przemaluj(o, lambda c: True, M_SIDE); przemaluj(o, lambda c: c.z > 1.385, M_SKIN); przemaluj(o, lambda c: c.z < 1.03, M_DOL)
    for S, s in (('L', 1), ('R', -1)):
        T_ = bvh([ob_('spodnie_'+S)]); R = []
        for i in range(26): z = .99-.89*i/25; R.append([T_.ray_cast(V((s*.5, y, z)), V((-s, 0, 0)))[0]+V((s*.004, 0, 0)) for y in (-.011, 0, .011)])
        w0 = ob_('spodnie_'+S); mk('lampas_'+S, *grid(R), M_SIDE, lambda p, S=S: (lambda k, h: {'Hip': h, 'UpperLeg.'+S: (1-h)*(1-k), 'LowerLeg.'+S: k})(1-ss(.44, .56, p.z), ss(.86, 1., p.z)*.8), solid=.004, offs=0)
if KLASA == 'x-cyw':      # garnitur i suknia sa w calosci w kolorze strony
    for o in OBJ:
        for i, m_ in enumerate(o.data.materials):
            if m_ in (M_GORA, M_DOL): o.data.materials[i] = M_SIDE
    if KOB: [(przemaluj(ob_('spodnie_'+S), lambda c: True, M_SKIN), przemaluj(ob_('but_cholewa_'+S), lambda c: c.z > .085, M_SKIN)) for S in 'LR']; przemaluj(ob_('tors'), lambda c: c.z > 1.470, M_SKIN); TK['ow_side'] = (None, .5)
    else: TK['ow_side'] = (None, .7)
if KLASA == 'r-cyw' and KOB: [przemaluj(ob_('spodnie_'+S), lambda c: True, M_SKIN) for S in 'LR']
if BRON == 'teczka':      # prawa dlon zawsze zacisnieta na raczce teczki
    for o in list(OBJ):
        if o.name.startswith('palec_R'): OBJ.remove(o); bpy.data.objects.remove(o, do_unlink=True)
        elif o.name.startswith('zacisk_R'): [(o.driver_remove(at), setattr(o, at, False)) for at in ('hide_render', 'hide_viewport')]; o.name = o.name.replace('zacisk_', 'chwyt_')
for o in OBJ:      # nowe czesci po sylwetce tez ida za szkieletem
    if not any(m.type == 'ARMATURE' for m in o.modifiers): o.parent = AO; m_ = o.modifiers.new('Armature', 'ARMATURE'); m_.object = AO
