# Tors i dodatki klas EK / RWR. Wczytywane z postac.py; pancerz plytowy i skorupa z milicja_tors.py.
import textwrap
_t = open(os.path.join(HERE, 'milicja_tors.py'), encoding='utf8').read(); exec(_t[:_t.index("if NAC == 'r':")]); _wc = lambda a, b=None: textwrap.dedent(_t[_t.index(a)+len(a):_t.index(b) if b else None])
PLYTY = _wc("# czarny podkoszulek, bezowy pancerz plytowy, paski boczne\n    ")
_t2 = _t[_t.index('    # czarny podkoszulek'):]; PLYTY = textwrap.dedent(_t2)
def kolnierz(mt, h=1.506, r=.068): mk('kolnierz_stojka', *grid([[V((q*sin(2*pi*j/24), .010-q*1.05*cos(2*pi*j/24), z)) for j in range(24)] for q, z in ((r+.006, 1.462), (r+.004, h), (r-.004, h+.002))], True), mt, w_torso, sub=1, solid=.007, offs=0)
def pas(z, w, mt, th=.009, off=.004, kl=True, nm='pas'):
    ribbon(nm, round_belt(z), w, th, mt, off, w_torso, closed=True)
    if kl: p, n = fr(0, z, off=off+th); box(nm+'_klamra', p, (w*1.1, .010, w), M_MET, rigid(w_torso(p)), bevel=.004)
def kieszenie(mt, z=1.33, y=.0):
    for s in (1, -1): patch('kieszen_%+d' % s, [(s*.040, z), (s*.130, z), (s*.128, z-.095), (s*.043, z-.095)], mt, .002, .009, nu=5, nv=5, tree=TB); patch('klapka_%+d' % s, [(s*.037, z+.008), (s*.133, z+.008), (s*.132, z-.026), (s*.039, z-.026)], mt, .009, .007, nu=5, nv=3, tree=TB)
def zamek(mt, z0=1.465, z1=1.05): patch('zamek', [(-.009, z0), (.009, z0), (.009, z1), (-.009, z1)], mt, .002, .005, nu=2, nv=14, tree=TB)
def spodnica(nm, zd, mt, szer=1., gora=1.055, luz=.0, rozc=False):      # dol kurtki, plaszcza albo sukni: gora z bioder, dol idzie za nogami
    def w(p):
        k = .80*(1-ss(.78, .99, p.z)); l = ss(-.09, .09, p.x); q = ss(.54, .40, p.z)*.55; return {'Hip': 1-k, 'UpperLeg.L': k*l*(1-q), 'UpperLeg.R': k*(1-l)*(1-q), 'LowerLeg.L': k*l*q, 'LowerLeg.R': k*(1-l)*q}
    R = []; n = max(6, int((gora-zd)/.05))
    for i in range(n+1):
        z = gora+(zd-gora)*i/n; d = gora-z; a = .158+luz+.028*ss(0, .14, d)+szer*.075*d; b = .120+luz+.030*ss(0, .14, d)+szer*.105*d
        R.append([V((x*(1+.022*sin(9*2*pi*j/48)*ss(.1, .4, d)*(not rozc)), y*(1+.022*sin(9*2*pi*j/48)*ss(.1, .4, d)*(not rozc))+.002, z)) for j, (x, y) in enumerate(se(a, b, 2*pi*j/48) for j in range(48))])
    return mk(nm, *grid(R, True), mt, w, sub=1, solid=.007, offs=0), w
def zbiorniki():      # dwie butle z paliwem, rama, zawory i waz do pasa
    wz = rigid({'Chest': .8, 'Spine': .2}); box('zbiornik_rama', (0, .150, 1.25), (.200, .030, .300), M_BRON2, wz, bevel=.008)
    for s in (1, -1):
        c = V((s*.078, .222, 0)); rr = [(1.055, .020), (1.062, .050), (1.085, .068), (1.13, .072), (1.38, .072), (1.425, .066), (1.448, .046), (1.455, .018)]; mk('zbiornik_%+d' % s, *grid([[c+V((r*cos(2*pi*j/20), r*sin(2*pi*j/20), z)) for j in range(20)] for z, r in rr], True, True), M_ZB, wz, sub=1)
        for i, z in enumerate((1.14, 1.35)): mk('zbiornik_obrecz_%+d_%d' % (s, i), *grid([[c+V((r*cos(2*pi*j/20), r*sin(2*pi*j/20), z+d)) for j in range(20)] for d, r in ((-.013, .070), (-.013, .078), (.013, .078), (.013, .070))], True), M_BRON2, wz)
        mk('zbiornik_zawor_%+d' % s, *grid(tube([c+V((0, 0, 1.45)), c+V((0, 0, 1.485))], [(.016, .016)]*2, 10), True, True), M_MET, wz)
    mk('zbiornik_rura', *grid(tube([V((x, .222, 1.482)) for x in (-.085, 0, .085)], [(.011, .011)]*3, 10, up=V((0, 0, 1))), True, True), M_MET, wz)
    q = [V((0, .235, 1.47)), V((0, .315, 1.40)), V((-.03, .322, 1.22)), V((-.10, .30, 1.06)), V((-.185, .20, 1.00)), V((-.215, .06, 1.02)), V((-.205, -.05, 1.05))]; q = [q[max(0, i-1)]*.0+q[i] for i in range(len(q))]
    qq = []
    for i in range(len(q)-1):
        for k in range(4): a, b, c_, d = q[max(i-1, 0)], q[i], q[i+1], q[min(i+2, len(q)-1)]; t = k/4; qq.append(.5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3))
    mk('zbiornik_waz', *grid(tube(qq+[q[-1]], [(.013, .013)]*(len(qq)+1), 10), True, True), M_WAZ, lambda p: {'Chest': ss(1.05, 1.3, p.z), 'Hip': 1-ss(1.05, 1.3, p.z)}, sub=1); szelki(M_PAS, .034, .010, .098, 1.14)
def naramienniki(mt, r=.092):
    for s, S in ((1, 'L'), (-1, 'R')):
        c = V((s*.205, .004, 1.392)); R = []
        for i in range(7): u = i/6*1.45; R.append([c+V((s*(r*cos(u)*.0+r*1.02*sin(u)*max(.0, cos(2*pi*j/18))*1.0+r*sin(u)*min(0, cos(2*pi*j/18))*.55), r*1.02*sin(u)*sin(2*pi*j/18), r*cos(u)*.92)) for j in range(18)])
        mk('naramiennik_'+S, *grid(R, True, False), mt, rigid({'Shoulder.'+S: .55, 'UpperArm.'+S: .45}), sub=1, solid=.012, offs=0)
def wylogi(kosz, krawat=None, vd=1.24, mt=None, sz=.058):      # koszula, krawat i klapy marynarki
    patch('koszula', [(-sz, 1.486), (sz, 1.486), (.008, vd), (-.008, vd)], kosz, .002, .004, nv=12, tree=TB)
    for s in (1, -1): patch('klapa_%+d' % s, [(s*.052, 1.486), (s*.104, 1.440), (s*.076, 1.350), (s*.004, vd-.012)], mt or M_GORA, .005, .009, nu=6, nv=10, tree=TB); patch('koszula_kolnierz_%+d' % s, [(s*.006, 1.490), (s*.056, 1.494), (s*.052, 1.452), (s*.030, 1.436)], kosz, .008, .005, nu=4, nv=4, tree=TB)
    kr = [[V((r*sin(t), .012-r*1.05*cos(t), z)) for t in [radians(40+280*j/20) for j in range(21)]] for r, z in ((.070, 1.470), (.074, 1.500), (.086, 1.496), (.098, 1.464))]; mk('kolnierz_tyl', *grid(kr), mt or M_GORA, w_torso, sub=1, solid=.006, offs=0)
    if krawat: patch('krawat_wezel', [(-.017, 1.474), (.017, 1.474), (.011, 1.440), (-.011, 1.440)], krawat, .009, .010, nu=3, nv=3, tree=TB); patch('krawat', [(-.011, 1.442), (.011, 1.442), (.021, vd+.02), (-.021, vd+.02)], krawat, .008, .006, nu=3, nv=10, tree=TB)
def guziki(zz, x=0., mt=None):
    for i, z in enumerate(zz): p, n = fr(x, z, off=.008, tree=TB); disc('guzik_%d' % i, p, n, .009, .005, mt or M_GUZ, rigid(w_torso(p)))
def kamizelka(mt, mp):
    VS = skorupa('pancerz_skorupa', 1.075, 1.335, .022, mt); BV = bvh([tors, VS])
    for b in (False, True):
        nm = 'tyl' if b else 'przod'; patch('pancerz_gora_'+nm, [(-.112, 1.425), (.112, 1.425), (.142, 1.290), (-.142, 1.290)], mt, .012, .016, back=b, nu=10, nv=8, tree=TB); patch('pancerz_plyta_'+nm, [(-.100, 1.375), (.100, 1.375), (.115, 1.215), (-.115, 1.215)], mt, .010, .018, back=b, nu=8, nv=8, tree=BV); patch('pancerz_pas_'+nm, [(-.128, 1.200), (.128, 1.200), (.128, 1.176), (-.128, 1.176)], mp, .003, .007, back=b, nu=10, nv=2, tree=BV)
    barki('pancerz_bark', .104, .074, .018, .008, mt, 1.36, 1.36)
    for s in (1, -1): p, n = fr(s*.060, 1.120, off=.018, tree=BV); box('ladownica_%+d' % s, p, (.080, .032, .076), mp, rigid(w_torso(p)), bevel=.008)
def dekolt(vd=1.36, sz=.075): patch('dekolt', [(-sz, 1.482), (sz, 1.482), (.014, vd), (-.014, vd)], M_SKIN, .002, .004, nv=10, tree=TB)
if KLASA == 'x-las': exec(PLYTY); pas(1.012, .030, M_SIDE, .006, .004, False, 'pas_strona')
elif KLASA == 'x-lsn':
    kolnierz(M_GORA); zamek(M_MET); kieszenie(M_GORA, 1.335); pas(1.045, .046, M_SIDE); szarfa('bandolier', [(-.13, -.22, 1.07), (0, -.24, 1.22), (.095, -.22, 1.36), (.115, -.10, 1.54), (.115, .10, 1.54), (.08, .24, 1.36), (-.02, .24, 1.2), (-.13, .20, 1.07)], .044, .009, M_KAM, .008)
    for i in range(4): p, n = fr(-.075+.045*i, 1.135+.062*i, off=.022, tree=TB); box('bandolier_ogniwo_%d' % i, p, (.030, .026, .050), M_BRON2, rigid(w_torso(p)), rot=Matrix.Rotation(radians(-38), 4, 'Y'), bevel=.006)
elif KLASA == 'x-rak':
    exec(PLYTY); naramienniki(M_PANC, .104); mk('kolnierz_pancerny', *grid([[V((q*sin(2*pi*j/28), .010-q*1.02*cos(2*pi*j/28), z)) for j in range(28)] for q, z in ((.128, 1.432), (.122, 1.478), (.112, 1.520), (.104, 1.520))], True), M_PANC2, w_torso, sub=1, solid=.012, offs=0); pas(1.000, .046, M_SIDE, .008, .010, False, 'pas_strona')
    box('zasilacz', (0, .185, 1.285), (.230, .110, .270), M_PANC2, rigid({'Chest': .8, 'Spine': .2}), bevel=.022); patch('zasilacz_znak', [(-.07, 1.36), (.07, 1.36), (.07, 1.31), (-.07, 1.31)], M_SIDE, .002, .006, back=True, nu=4, nv=3, wf=rigid({'Chest': .8, 'Spine': .2}), tree=bvh([bpy.data.objects['zasilacz']]))
elif KLASA == 'x-ogn':
    kolnierz(M_GORA, 1.515, .074); patch('listwa', [(-.022, 1.46), (.022, 1.46), (.022, 1.07), (-.022, 1.07)], M_GORA, .003, .007, nu=2, nv=12, tree=TB); guziki((1.40, 1.31, 1.22, 1.13), .030); pas(1.055, .050, M_SKORA, off=.010); spodnica('plaszcz_dol', .43, M_GORA, 1., 1.055, .006); zbiorniki()
elif KLASA == 'x-cyw' and not KOB: wylogi(M_KOSZ, M_SKORA, 1.23); guziki((1.20, 1.13), .0, M_SKORA); spodnica('marynarka_dol', .84, M_GORA, .3, 1.09, .004, True); patch('butonierka', [(.070, 1.345), (.118, 1.350), (.118, 1.336), (.070, 1.331)], M_KOSZ, .003, .004, nu=4, nv=1, tree=TB)
elif KLASA == 'x-cyw':
    dekolt(1.335, .085); spodnica('suknia_dol', .22, M_DOL, 1.15, 1.085, .002); pas(1.085, .040, M_SKORA, .007, .004, False); p, n = fr(0, 1.085, off=.014); disc('suknia_brosza', p, n, .017, .008, M_GUZ, rigid(w_torso(p)))
    szarfa('suknia_szal', [(-.12, -.22, 1.10), (-.01, -.24, 1.24), (.085, -.22, 1.37), (.120, -.10, 1.54), (.120, .10, 1.54), (.08, .24, 1.36), (-.02, .24, 1.2), (-.12, .20, 1.10)], .036, .006, M_KOSZ, .006)
elif KLASA == 'u-las':
    mk('kolnierz_skafander', *grid([[V((q*sin(2*pi*j/28), .008-q*1.02*cos(2*pi*j/28), z)) for j in range(28)] for q, z in ((.112, 1.445), (.116, 1.470), (.108, 1.498), (.094, 1.500), (.090, 1.470))], True), M_MET, w_torso, sub=1); zamek(M_KAM, 1.42)
    patch('panel_piersi', [(-.085, 1.345), (.085, 1.345), (.085, 1.235), (-.085, 1.235)], M_PANC, .006, .028, nu=6, nv=5, tree=TB); BV = bvh([bpy.data.objects['panel_piersi']])
    for i, (x, m_) in enumerate(((-.050, M_SIDE), (-.016, M_SWIATLO), (.018, M_MET), (.052, M_SIDE))): p, n = fr(x, 1.300, off=.004, tree=BV); disc('panel_lampka_%d' % i, p, n, .011, .008, m_, rigid(w_torso(p)))
    pas(1.050, .052, M_SIDE); box('plecak_zycia', (0, .195, 1.265), (.270, .130, .330), M_PANC, rigid({'Chest': .75, 'Spine': .25}), bevel=.030); patch('plecak_pas', [(-.11, 1.36), (.11, 1.36), (.11, 1.315), (-.11, 1.315)], M_SIDE, .002, .006, back=True, nu=4, nv=3, wf=rigid({'Chest': .75, 'Spine': .25}), tree=bvh([bpy.data.objects['plecak_zycia']])); szelki(M_KAM, .036, .010, .100, 1.12)
elif KLASA == 'u-lsn': kolnierz(M_GUM); zamek(M_MET, 1.465, 1.40); kamizelka(M_KAM, M_GUM); pas(1.030, .048, M_SIDE)
elif KLASA == 'u-ogn': kolnierz(M_GUM); zamek(M_MET); kieszenie(M_GUM, 1.33); pas(1.045, .050, M_SIDE); zbiorniki()
elif KLASA == 'u-cyw' and not KOB: kolnierz(M_GORA, 1.512, .070); patch('zapiecie', [(-.006, 1.47), (.006, 1.47), (.006, 1.04), (-.006, 1.04)], M_MET, .003, .005, nu=2, nv=14, tree=TB); pas(1.035, .034, M_MET, .007, .004, False); spodnica('tunika_dol', .88, M_GORA, .25, 1.05, .002, True); patch('odznaka', [(.075, 1.36), (.115, 1.36), (.105, 1.325), (.085, 1.325)], M_SWIATLO, .003, .005, nu=3, nv=3, tree=TB)
elif KLASA == 'u-cyw':
    for s in (1, -1): szarfa('ramiaczko_%+d' % s, [(s*.078, -.24, 1.36), (s*.080, -.22, 1.40), (s*.082, -.10, 1.56), (s*.082, .10, 1.56), (s*.080, .22, 1.40), (s*.078, .24, 1.36)], .024, .006, M_SIDE, .003)
    pas(1.040, .032, M_MET, .007, .004, False)
elif KLASA == 'r-cyw' and not KOB:
    M_SIDE_ = mat('ow_side', (176, 22, 26), .75, spec=.2); wylogi(M_SIDE, None, 1.13, M_GORA2, .070); spodnica('kurtka_dol', .90, M_GORA, .2, 1.07, .006, True); kieszenie(M_GORA2, 1.27)
elif KLASA == 'r-cyw': wylogi(M_SIDE, None, 1.16, M_GORA2, .070); spodnica('kurtka_dol', .93, M_GORA, .25, 1.07, .010, True); guziki((1.13,), .0); spodnica('suknia_dol', .36, M_DOL, .95, 1.05, .0)
elif KLASA == 'r-ogn': zbiorniki()
elif KLASA == 'r-uzb':
    kieszenie(M_GORA2, 1.31)
    for s in (1, -1): p, n = fr(s*.085, 1.100, off=.016, tree=TB); box('ladownica_%+d' % s, p, (.090, .036, .080), M_KAM, rigid(w_torso(p)), bevel=.008)
    szarfa('pas_skosny', [(.12, -.22, 1.07), (0, -.24, 1.22), (-.090, -.22, 1.36), (-.105, -.10, 1.54), (-.105, .10, 1.54), (-.08, .24, 1.36), (.02, .24, 1.2), (.12, .20, 1.07)], .036, .008, M_KAM, .008)
