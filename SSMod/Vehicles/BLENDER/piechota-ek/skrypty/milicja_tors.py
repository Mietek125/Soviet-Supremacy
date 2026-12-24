# Tors milicji: kurtka RU, kamizelka AM w kolorze strony, pancerz AR.
def skorupa(name, z0, z1, off, mt, n=9, zz=1.3):      # pelny pierscien wokol torsu
    rows = []
    for i in range(n):
        z = z0+(z1-z0)*i/(n-1); a, b, c = lerp(TOR, z); k = off*(.55 if i in (0, n-1) else 1); rows.append([V((x, y+c, z)) for x, y in (se(a+k, b+k, 2*pi*j/36, 2.8) for j in range(36))])
    return mk(name, *grid(rows, True, True), mt, w_torso, sub=1)
def barki(name, x, w, th, off, mt, zp=1.30, zt=1.30, dx=0.):
    for s in (1, -1): szarfa('%s_%+d' % (name, s), [(s*x, -.24, zp), (s*(x+dx), -.24, 1.38), (s*(x+dx), -.10, 1.56), (s*(x+dx), .10, 1.56), (s*(x+dx), .24, 1.38), (s*x, .24, zt)], w, th, mt, off)
if NAC == 'r':
    # koszula pod szyja, kolnierz wykladany, listwa z guzikami, cztery kieszenie, pas, dol kurtki
    patch('koszula', [(-.050, 1.486), (.050, 1.486), (.006, 1.420), (-.006, 1.420)], M_KOSZ, .002, .004, nv=6, tree=TB)
    mk('koszula_kolnierz', *grid([[V((r*sin(2*pi*j/20), .010-r*1.05*cos(2*pi*j/20), z)) for j in range(20)] for r, z in ((.066, 1.470), (.064, 1.508))], True), M_KOSZ, w_torso, solid=.004, offs=0)
    for s in (1, -1): patch('kolnierz_%+d' % s, [(s*.050, 1.488), (s*.112, 1.452), (s*.088, 1.385), (s*.012, 1.415)], M_GORA2, .006, .010, nu=6, nv=8, tree=TB)
    kr = [[V((r*sin(t), .012-r*1.05*cos(t), z)) for t in [radians(40+280*j/20) for j in range(21)]] for r, z in ((.070, 1.470), (.074, 1.500), (.086, 1.496), (.100, 1.462))]; mk('kolnierz_tyl', *grid(kr), M_GORA2, w_torso, sub=1, solid=.006, offs=0)
    patch('listwa', [(-.018, 1.410), (.018, 1.410), (.018, 1.07), (-.018, 1.07)], M_GORA2, .003, .006, nu=2, nv=12, tree=TB)
    for i, z in enumerate((1.375, 1.285, 1.195, 1.105)): p, n = fr(0, z, off=.009, tree=TB); disc('guzik_%d' % i, p, n, .010, .006, M_GUZ, rigid(w_torso(p)))
    for s in (1, -1):
        patch('kieszen_%+d' % s, [(s*.040, 1.325), (s*.135, 1.325), (s*.132, 1.215), (s*.043, 1.215)], M_GORA2, .002, .010, nu=5, nv=5, tree=TB); patch('klapka_%+d' % s, [(s*.036, 1.335), (s*.139, 1.335), (s*.137, 1.295), (s*.038, 1.295)], M_GORA2, .010, .008, nu=5, nv=3, tree=TB)
        p, n = fr(s*.087, 1.303, off=.019, tree=TB); disc('guzik_k%+d' % s, p, n, .008, .005, M_GUZ, rigid(w_torso(p)))
    def w_pola(p): k = .72*ss(1.00, .84, p.z) if False else .72*(1-ss(.84, 1.00, p.z)); l = ss(-.07, .07, p.x); return {'Hip': 1-k, 'UpperLeg.L': k*l, 'UpperLeg.R': k*(1-l)}
    PL = [(1.055, .158, .120), (1.02, .168, .130), (.97, .180, .141), (.91, .190, .150), (.855, .196, .156), (.850, .188, .148)]
    POLA = mk('kurtka_dol', *grid([[V((x, y+.002, z)) for x, y in (se(a, b, 2*pi*j/40) for j in range(40))] for z, a, b in PL], True), M_GORA, w_pola, sub=1, solid=.006, offs=0); PT = bvh([POLA])
    for s in (1, -1): patch('kieszen_dol_%+d' % s, [(s*.050, .990), (s*.150, .990), (s*.152, .885), (s*.050, .885)], M_GORA2, .003, .010, nu=5, nv=5, wf=w_pola, tree=PT); patch('klapka_dol_%+d' % s, [(s*.045, 1.000), (s*.155, 1.000), (s*.155, .958), (s*.045, .958)], M_GORA2, .011, .008, nu=5, nv=3, wf=w_pola, tree=PT)
    patch('listwa_dol', [(-.018, 1.03), (.018, 1.03), (.018, .862), (-.018, .862)], M_GORA, .003, .006, nu=2, nv=6, wf=w_pola, tree=PT)
    ribbon('pas', round_belt(1.055), .050, .009, M_SKORA, .010, w_torso, closed=True); p, n = fr(0, 1.055, off=.020); box('klamra', p, (.056, .010, .052), M_MET, rigid(w_torso(p)), bevel=.004)
elif NAC == 'u':
    # kolnierz koszuli, kamizelka kuloodporna w kolorze strony, czarny pas z kabura
    for s in (1, -1): patch('kolnierz_%+d' % s, [(s*.008, 1.490), (s*.075, 1.478), (s*.070, 1.425), (s*.010, 1.448)], M_GORA, .006, .008, nu=6, nv=6, tree=TB)
    mk('kolnierz_tyl', *grid([[V((r*sin(t), .012-r*1.05*cos(t), z)) for t in [radians(30+300*j/20) for j in range(21)]] for r, z in ((.068, 1.470), (.070, 1.506), (.082, 1.500), (.088, 1.472))]), M_GORA, w_torso, sub=1, solid=.005, offs=0)
    VS = skorupa('pancerz_skorupa', 1.075, 1.335, .022, M_SIDE); BV = bvh([tors, VS])
    for b in (False, True):
        nm = 'tyl' if b else 'przod'
        patch('pancerz_gora_'+nm, [(-.112, 1.425), (.112, 1.425), (.142, 1.290), (-.142, 1.290)], M_SIDE, .012, .016, back=b, nu=10, nv=8, tree=TB)
        patch('pancerz_plyta_'+nm, [(-.100, 1.375), (.100, 1.375), (.115, 1.215), (-.115, 1.215)], M_SIDE, .010, .018, back=b, nu=8, nv=8, tree=BV)
        patch('pancerz_szew_'+nm, [(-.128, 1.196), (.128, 1.196), (.128, 1.180), (-.128, 1.180)], M_KAM, .003, .006, back=b, nu=10, nv=2, tree=BV)
        patch('pancerz_brzuch_'+nm, [(-.112, 1.165), (.112, 1.165), (.100, 1.050), (-.100, 1.050)], M_SIDE, .006, .016, back=b, nu=8, nv=5, tree=BV)
    barki('pancerz_bark', .104, .074, .018, .008, M_SIDE, 1.36, 1.36)
    for s in (1, -1):
        for i, z in enumerate((1.245, 1.130)): p = V((s*(lerp(TOR, z)[0]+.026), .0, z)); box('pancerz_rzep_%+d_%d' % (s, i), p, (.012, .120, .040), M_KAM, rigid(w_torso(p)), bevel=.004)
        for q in (.052, ): p, n = fr(s*q, 1.105, off=.030, tree=BV); box('ladownica_%+d' % s, p, (.070, .030, .072), M_KAM, rigid(w_torso(p)), bevel=.008)
    ribbon('pas', round_belt(1.030), .046, .009, M_SKORA, .003, w_torso, closed=True)
    p = V((-.178, .010, .930)); box('kabura', p, (.040, .070, .150), M_SKORA, rigid({'Hip': .6, 'UpperLeg.R': .4}), bevel=.010); box('kabura_klapa', p+V((-.004, 0, .055)), (.046, .076, .050), M_SKORA, rigid({'Hip': .6, 'UpperLeg.R': .4}), bevel=.010)
else:
    # czarny podkoszulek, bezowy pancerz plytowy, paski boczne
    VS = skorupa('pancerz_podklad', 1.080, 1.300, .010, M_PANC2); BV = bvh([tors, VS])
    for b in (False, True):
        nm = 'tyl' if b else 'przod'
        patch('pancerz_podklad_'+nm, [(-.105, 1.420), (.105, 1.420), (.140, 1.285), (-.140, 1.285)], M_PANC2, .004, .010, back=b, nu=10, nv=8, tree=TB)
        for s in (1, -1): patch('pancerz_piers_%s_%+d' % (nm, s), [(s*.006, 1.405), (s*.100, 1.415), (s*.146, 1.300), (s*.006, 1.262)], M_PANC, .012, .018, back=b, nu=8, nv=8, tree=BV); patch('pancerz_bok_%s_%+d' % (nm, s), [(s*.066, 1.262), (s*.146, 1.285), (s*.132, 1.215), (s*.060, 1.200)], M_PANC, .010, .012, back=b, nu=5, nv=4, tree=BV)
        for i in range(3):
            z = 1.245-.062*i; w = .112-.012*i
            for s in (1, -1): patch('pancerz_brzuch_%s_%d_%+d' % (nm, i, s), [(0, z-.004), (s*w, z-(.045 if i == 0 else .012)), (s*(w-.004), z-(.085 if i == 0 else .058)), (0, z-.054)], M_PANC, .010, .013, back=b, nu=6, nv=4, tree=BV)
    barki('pancerz_bark', .098, .060, .014, .008, M_PANC, 1.37, 1.37)
    for s in (1, -1):
        p, n = fr(s*.098, 1.405, off=.030, tree=TB); box('sprzaczka_%+d' % s, p, (.046, .012, .026), M_MET, rigid(w_torso(p)), bevel=.004)
        for i, z in enumerate((1.225, 1.150)): p = V((s*(lerp(TOR, z)[0]+.012), .0, z)); box('pasek_boczny_%+d_%d' % (s, i), p, (.010, .150, .026), M_PANC, rigid(w_torso(p)), bevel=.003)
    ribbon('pas', round_belt(1.045), .044, .009, M_SKORA, .003, w_torso, closed=True)
