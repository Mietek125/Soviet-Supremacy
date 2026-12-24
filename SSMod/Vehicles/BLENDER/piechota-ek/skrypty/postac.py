"""Zolnierz albo saper do Original War: siatka od zera, szkielet, wagi, wszystkie pozy.
blender.exe -b --factory-startup --python postac.py      zmienne: NACJA=r|u|a  PLEC=m|f  SAPER=0|1  WYJ=plik.blend
Metry, postac patrzy w -Y, lewa strona = +X, 1 m = 39.3 px w grze. Bez glowy (gra dokleja ja sama); glowa_* tylko w upadku."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); _h = HERE
exec(compile(open(os.path.join(HERE, 'wspolne.py'), encoding='utf8').read(), 'wspolne.py', 'exec')); HERE = _h
NAC, PLEC, SAPER = os.environ.get('NACJA', 'r'), os.environ.get('PLEC', 'm'), os.environ.get('SAPER', '0') == '1'
KOB = PLEC == 'f'; KLASA = os.environ['KLASA']; MIL = KLASA not in ('r-ogn', 'r-uzb'); BEZ = os.environ.get('BEZ', '0') == '1'      # BEZ=1: Amerykanin bez plecaka, V na plecach koszuli
# ---------- materialy: (kolor, kolor plam lub None, sila fald) ----------
TK = {}      # nazwa -> (plamy, faldy); wykonczenie w tkaniny.py
def tk(name, rgb, plamy=None, fald=1., **k): m = mat(name, rgb, k.pop('rough', .9), spec=k.pop('spec', .12), **k); TK[name] = (plamy, fald); return m
if not MIL:
    if NAC == 'r':
        M_GORA = tk('gora', (68, 104, 27), [(46, 74, 19), (90, 124, 34)]); M_DOL = tk('dol', (64, 98, 25), [(44, 70, 17), (82, 116, 31)], 1.1); M_BUT = tk('buty', (92, 80, 74), None, .7, rough=.7)
        M_BRON, M_BRON2, M_LUFA = mat('bron', (52, 78, 50), .6, .2), mat('bron2', (38, 58, 36), .7), mat('lufa', (138, 160, 166), .35, .5); M_PLEC, M_PLECK, M_PAS = tk('plecak', (128, 112, 74), None, .7), tk('plecak_klapa', (108, 92, 58), None, .6), tk('paski', (84, 62, 40), None, .3)
    elif NAC == 'u':
        M_GORA = tk('gora', (40, 42, 42)) if not BEZ else tk('gora', (56, 59, 58), [(34, 36, 37), (82, 85, 83)], 1.5); M_DOL = tk('dol', (108, 122, 142), [(84, 96, 114), (128, 142, 160)], 1.1); M_BUT = tk('buty', (78, 80, 80), None, .6, rough=.7)
        M_KAM = tk('kamizelka', (92, 95, 90), None, .8); M_OCH = tk('ochraniacz', (66, 58, 50), None, .6)
        M_BRON, M_BRON2, M_LUFA = mat('bron', (46, 48, 48), .5, .2), mat('bron2', (34, 34, 36), .7), mat('lufa', (50, 54, 56), .5, .2); M_PLEC, M_PLECK, M_PAS = tk('plecak', (106, 112, 106), None, .7), tk('plecak_klapa', (90, 96, 90), None, .6), tk('paski', (70, 74, 70), None, .3)
    else:
        M_GORA = tk('gora', (30, 31, 30)); M_DOL = tk('dol', (24, 24, 24)); M_BUT = tk('buty', (56, 58, 56), None, .6, rough=.7)
        M_BIEL = tk('biel', (206, 208, 200), None, .5); M_KREM = tk('sakwa', (176, 164, 134), None, .7)
        M_BRON, M_BRON2, M_LUFA = mat('bron', (128, 108, 76), .7), mat('bron2', (104, 86, 60), .7), mat('lufa', (62, 62, 58), .5, .2); M_PLEC, M_PLECK, M_PAS = tk('plecak', (128, 108, 74), None, .7), tk('plecak_klapa', (110, 91, 60), None, .6), tk('paski', (96, 74, 48), None, .3)
exec(compile(open(os.path.join(HERE, 'piechota_mat.py'), encoding='utf8').read(), 'piechota_mat.py', 'exec'))
M_SIDE = mat('ow_side', (176, 22, 26), .75, spec=.2); M_SKIN = mat('ow_skin', (200, 150, 112), .6); M_HAIR = mat('ow_hair', (0, 200, 196), .7)
M_SOLE = mat('podeszwa', (48, 45, 42), .8); M_MET = mat('metal', (150, 150, 146), .35, .6)
if BEZ: TK['ow_side'] = (None, .55)
# ---------- tors ----------
TOR = [(.93, .158, .118, .004), (.98, .160, .120, .004), (1.04, .152, .114, .002), (1.09, .152, .114, .0), (1.15, .163, .121, -.002), (1.24, .180, .134, -.004), (1.32, .190, .136, -.004),
       (1.385, .190, .126, .0), (1.425, .172, .108, .006), (1.455, .135, .090, .010), (1.478, .094, .076, .012), (1.492, .068, .064, .012)]
rows = [[V((x, y+c, z)) for x, y in (se(a, b, 2*pi*j/32) for j in range(32))] for z, a, b, c in TOR]
tors = mk('tors', *grid(rows, True, True), M_GORA, w_torso, sub=2); TB = BODY = bvh([tors])
# szyja i dekolt
mk('szyja', *grid([[V((r*sin(2*pi*j/20), y-r*1.05*cos(2*pi*j/20), z)) for j in range(20)] for z, r, y in ((1.40, .058, .012), (1.47, .056, .010), (1.515, .053, .004), (1.528, .046, .003), (1.532, .025, .003))], True, True), M_SKIN, lambda p: {'Neck': ss(1.44, 1.50, p.z), 'Chest': 1-ss(1.44, 1.50, p.z)}, sub=1)
if not MIL:
    VD = (1.300 if NAC == 'r' else 1.40) if not KOB else 1.275
    if NAC != 'u' or KOB:
        if not (NAC == 'a' and not KOB): patch('dekolt', [(-.068, 1.484), (.068, 1.484), (.010, VD), (-.010, VD)], M_SKIN, .002, .004, nv=10, tree=TB)
    if NAC == 'r':
        for s in (1, -1): patch('kolnierz_%+d' % s, [(s*.060, 1.482), (s*.108, 1.448), (s*.080, 1.385), (s*.026, 1.345)], M_GORA, .006, .008, nu=6, nv=8, tree=TB)
        kr = [[V((r*sin(t), .012-r*1.05*cos(t), z)) for t in [radians(40+280*j/20) for j in range(21)]] for r, z in ((.070, 1.470), (.074, 1.500), (.084, 1.496), (.094, 1.470))]; mk('kolnierz_tyl', *grid(kr), M_GORA, w_torso, sub=1, solid=.005, offs=0)
        patch('listwa', [(-.010, VD), (.010, VD), (.010, 1.09), (-.010, 1.09)], M_GORA, .003, .004, nu=2, nv=10, tree=TB)
        for s in (1, -1): patch('kieszen_%+d' % s, [(s*.055, 1.285), (s*.125, 1.285), (s*.125, 1.255), (s*.055, 1.255)], M_GORA, .003, .007, nu=4, nv=2, tree=TB)
def round_belt(z, n=48): return [V((x*1.3, y*1.3, z)) for x, y in (se(.25, .2, 2*pi*j/n) for j in range(n))]
def szarfa(name, pts, w, th, mt, off): ribbon(name, around([V(p) for p in pts]), w, th, mt, off, w_torso, tree=TB)
def szelki(mt, w, off, x0=.105, zdol=1.09):      # dwa pasy: przod i tyl
    for s in (1, -1): szarfa('szelka_%+d' % s, [(s*(x0-.005), .24, zdol), (s*x0, .24, 1.33), (s*x0, .10, 1.56), (s*x0, -.10, 1.56), (s*(x0+.003), -.24, 1.35), (s*(x0+.012), -.24, zdol)], w, .008, mt, off)
exec(compile(open(os.path.join(HERE, 'piechota_tors.py'), encoding='utf8').read(), 'piechota_tors.py', 'exec'))
if not MIL:
    if NAC == 'r':
        ribbon('pas', round_belt(1.045), .040, .008, M_SIDE, .003, w_torso, closed=True); p, n = fr(0, 1.045, off=.010); box('klamra', p, (.050, .010, .044), M_MET, rigid(w_torso(p)), bevel=.004)
    elif NAC == 'u':
        ribbon('pas', round_belt(1.045 if not BEZ else 1.030), .070 if not BEZ else .046, .008, M_SIDE, .003, w_torso, closed=True)
        if not KOB:
            for s in (1, -1): patch('kamizelka_%+d' % s, [(s*.040, 1.40), (s*.135, 1.40), (s*.130, 1.10), (s*.018, 1.10)], M_KAM, .003, .016, nu=8, nv=12, tree=TB)
            for s in (1, -1):
                for z in (1.255, 1.165): p, n = fr(s*.080, z, off=.022, tree=TB); box('ladownica_%+d_%.2f' % (s, z), p, (.070, .026, .070), M_KAM, rigid(w_torso(p)), bevel=.008)
        if not BEZ: szelki(M_SIDE, .044, .006, .100, 1.385)
        else:      # z przodu jak zwykle, z tylu tylko do barku, zeby V bylo osobne
            for s in (1, -1): szarfa('szelka_%+d' % s, [(s*.100, .03, 1.56), (s*.100, -.10, 1.56), (s*.103, -.24, 1.35), (s*.112, -.24, 1.385)], .044, .008, M_SIDE, .006)
    else:
        ribbon('pas', round_belt(1.060), .046, .010, M_BIEL, .004, w_torso, closed=True); ribbon('pas_strona', round_belt(1.030), .024, .006, M_SIDE, .003, w_torso, closed=True)
        szarfa('szarfa_biala', [(-.13, -.22, 1.07), (0, -.24, 1.22), (.095, -.22, 1.36), (.115, -.10, 1.54), (.115, .10, 1.54), (.08, .24, 1.36), (-.02, .24, 1.2), (-.13, .20, 1.07)], .054, .008, M_BIEL, .005)
        szarfa('szarfa_strona', [(.02, -.24, 1.07), (-.05, -.24, 1.24), (-.10, -.22, 1.38), (-.115, -.10, 1.54), (-.115, .10, 1.54), (-.10, .24, 1.36), (-.085, .24, 1.2), (-.05, .22, 1.07)], .040, .007, M_SIDE, .004)
        p, n = fr(-.075, 1.02, True, .035, TB); box('sakwa', p, (.125, .070, .110), M_KREM, rigid({'Hip': 1}), bevel=.018)
# ---------- rece ----------
ARM = {}
GOLE = GOLEF if MIL else NAC != 'a'; RK = RKF if MIL else {'r': .245, 'u': .165, 'a': 9}[NAC]      # do kad siega rekaw
for s, S in ((1, 'L'), (-1, 'R')):
    A = V((s*.180, .004, 1.402)); E = A+V((s*sin(radians(16)), 0, -cos(radians(16))))*.285; W = E+V((s*.17, -.26, -.95)).normalized()*.245
    ARM[S] = (A, E, W); up, lo = (E-A).normalized(), (W-E).normalized()
    def wa(p, A=A, E=E, up=up, lo=lo, S=S):
        k = (p-A).dot(up); e = ss(-.045, .045, (p-E).dot((up+lo).normalized())); sh = 1-ss(-.05, .045, k); return {'Shoulder.'+S: sh*.55, 'UpperArm.'+S: (1-sh*.55)*(1-e), 'LowerArm.'+S: e}
    def rura(name, tab, mt, sub=1, f=1.):      # tab: (odleglosc wzdluz reki, promien)
        rows = []
        for d, r in tab:
            c, t = (A+up*d, up) if d < .265 else (E+(lo-up)*.004, (up+lo).normalized()) if d < .305 else (E+lo*(d-.285), lo); u = V((0, -1, 0)); u = (u-t*u.dot(t)).normalized(); q = t.cross(u); rows.append([c+u*(r*f*cos(2*pi*j/18))+q*(r*.94*f*sin(2*pi*j/18)) for j in range(18)])
        return mk(name, *grid(rows, True, True), mt, wa, sub=sub)
    bark = [(-.064, .012), (-.058, .034), (-.038, .056), (-.012, .068), (.03, .071), (.08, .067), (.14, .063)]
    if GOLE and KLASA == 'u-cyw': rura('ramie_'+S, [(-.058, .020), (-.048, .036), (-.030, .050), (0, .058), (.05, .056), (.10, .050), (.16, .046), (.25, .042), (.285, .041), (.32, .045), (.36, .046), (.42, .039), (.48, .031), (.53, .028)], M_SKIN)
    elif GOLE:
        rura('ramie_'+S, [(.10, .040), (.16, .045), (.20, .045), (.25, .042), (.285, .041), (.32, .045), (.36, .046), (.42, .039), (.48, .031), (.53, .028)], M_SKIN)
        rura('rekaw_'+S, bark+([(.19, .064), (RK, .061), (RK+.004, .052), (RK-.02, .046)] if NAC == 'r' and not MIL else [(RK, .060), (RK+.004, .052), (RK-.02, .046)]), M_REK if MIL else M_GORA)
        if NAC == 'r' and not MIL: rura('rekaw_zawiniety_'+S, [(RK-.045, .055), (RK-.043, .068), (RK-.02, .070), (RK+.006, .067), (RK+.008, .055)], M_GORA)
    else: rura('rekaw_'+S, bark+[(.20, .060), (.25, .057), (.285, .054), (.32, .054), (.38, .050), (.44, .045), (.50, .041), (.525, .040), (.528, .033)], M_GORA)
    if MIL and MANK: rura('mankiet_'+S, [(.505, .036), (.507, .046), (.527, .046), (.530, .034)], M_SIDE if KLASA == 'r-cyw' else M_KOSZ)
    if MIL and OPR: rura('opaska_ramie_'+S, [(.085, .060), (.087, .073), (.130, .072), (.178, .069), (.180, .056)], M_SIDE)
    # dlonie: rozluznione (palec_) i zacisniete na broni (zacisk_)
    H = V((lo.x*.6, lo.y*.9, lo.z)).normalized(); out = (V((s, 0, 0))-H*(H.x*s)).normalized(); fwd = V((0, -1, 0)); fwd = (fwd-H*fwd.dot(H)-out*fwd.dot(out)).normalized(); wh = rigid({'Hand.'+S: 1})
    mk('dlon_'+S, *grid([[W+H*d+out*(a*cos(2*pi*j/14))+fwd*(b*sin(2*pi*j/14)) for j in range(14)] for d, a, b in ((-.03, .026, .028), (0., .028, .031), (.03, .021, .040), (.065, .020, .044), (.092, .017, .041), (.10, .010, .034))], True, True), M_SKIN, wh, sub=1)
    for f in range(4):
        L = (.066, .074, .070, .056)[f]; b0 = W+H*.086+fwd*(.030-.020*f)
        for nm, a, da, l in (('palec', .15, .22, L), ('zacisk', .75, .75, L*1.05)):
            pth = [b0]; a0 = a
            for q in range(4): pth.append(pth[-1]+(H*cos(a0)-out*sin(a0))*l/4); a0 += da
            mk('%s_%s%d' % (nm, S, f), *grid(tube(pth, [(.0110, .0110)]*3+[(.0100, .0100), (.005, .005)], 8, up=fwd), True, True), M_SKIN, wh, sub=1)
    t0 = W+H*.022+fwd*.028; mk('kciuk_'+S, *grid(tube([t0, t0+H*.024+fwd*.018-out*.006, t0+H*.050+fwd*.022-out*.014, t0+H*.066+fwd*.018-out*.018], [(.013, .013), (.0125, .0125), (.011, .011), (.005, .005)], 8, up=out), True, True), M_SKIN, wh, sub=1)
    # naramienniki w kolorze strony
    wp = rigid({'Chest': .40, 'Shoulder.'+S: .60}); SB = bvh([tors]+[o for o in OBJ if o.name == 'rekaw_'+S])
    if NAC != 'a' and not MIL:
        rows = []; x0, x1, hw = (.115, .205, .034) if NAC == 'r' else (.130, .215, .046)
        for i in range(9):
            x = x0+(x1-x0)*i/8; r = []
            for j in range(7): h = SB.ray_cast(V((s*x, .008+hw*(j/3-1), 1.8)), V((0, 0, -1))); r.append(h[0]+V((0, 0, .004)))
            rows.append(r)
        z = [[p.z for p in r] for r in rows]
        for i in range(9):      # bez zapadania w szczeline miedzy torsem a rekawem
            for j in range(7): rows[i][j].z = max([z[i][j]]+[z[a][j]+(z[b][j]-z[a][j])*(i-a)/(b-a) for a in range(i) for b in range(i+1, 9)])
        vs, fs = grid(rows); mk('naramiennik_'+S, vs, fs if s > 0 else [f[::-1] for f in fs], M_SIDE, wp, solid=.012, offs=1, bevel=.003)
# ---------- nogi ----------
HIP, KNEE, ANK = V((.092, .0, .915)), V((.098, -.012, .500)), V((.100, .012, .095))
for s, S in ((1, 'L'), (-1, 'R')):
    m = lambda v: V((s*v.x, v.y, v.z))
    def wl(p, S=S): k = 1-ss(.44, .56, p.z); h = ss(.86, 1.0, p.z)*.8; return {'Hip': h, 'UpperLeg.'+S: (1-h)*(1-k), 'LowerLeg.'+S: k}
    LEG = [(1.03, .070, .0, .080, .108), (.94, .084, .0, .088, .112), (.86, .092, .0, .090, .104), (.76, .100, -.002, .086, .092), (.66, .100, -.006, .078, .082), (.58, .099, -.010, .072, .077), (.50, .098, -.010, .068, .073), (.44, .098, -.004, .067, .072), (.37, .099, .004, .070, .075), (.31, .099, .008, .074, .078), (.275, .099, .009, .068, .072), (.262, .099, .009, .052, .056)]
    if NAC == 'u': LEG = [(z, x, y, a*(1 if z > .4 else .93), b*(1 if z > .4 else .93)) for z, x, y, a, b in LEG]
    if NAC == 'a': LEG = [(z-(.02 if z < .4 else 0), x, y, a, b) for z, x, y, a, b in LEG]
    if MIL and NOGI == 'gole': LEG = [(z, x, y, a*.86, b*.86) for z, x, y, a, b in LEG]
    if MIL and NOGI == 'proste': LEG = LEG[:8]+[(.32, .100, .004, .070, .076), (.20, .100, .008, .069, .078), (.12, .101, .006, .070, .083), (.085, .101, .004, .071, .087), (.078, .101, .004, .055, .066)]
    noga = mk('spodnie_'+S, *grid([[m(V((cx+a*sin(2*pi*j/18), cy-b*cos(2*pi*j/18), z))) for j in range(18)] for z, cx, cy, a, b in LEG], True, True), M_DOL, wl, sub=1); LT = bvh([noga])
    def opaska(name, z0, z1, mt, th, off=.002):
        rows = []
        for i in range(5):
            z = z0+(z1-z0)*i/4; c = V((s*.099, .0, z)); r = []
            for j in range(20): d = V((sin(2*pi*j/20), -cos(2*pi*j/20), 0)); h = LT.ray_cast(c+d*.4, -d); r.append(h[0]+d*off)
            rows.append(r)
        return mk(name, *grid(rows, True), mt, wl, solid=th, offs=-1 if False else 1)
    if MIL and NOGI != 'but': pass
    elif MIL: opaska('opaska_'+S, .375, .285, M_SIDE, .009)
    elif NAC == 'r':
        rows = []
        for i in range(24):
            z = 1.00-.70*i/23; r = []
            for y in (-.009, 0, .009): h = LT.ray_cast(V((s*.5, y, z)), V((-s, 0, 0))); r.append(h[0]+V((s*.004, 0, 0)))
            rows.append(r)
        vs, fs = grid(rows); mk('lampas_'+S, vs, fs if s < 0 else [f[::-1] for f in fs], M_SIDE, wl, solid=.004, offs=0)
    elif NAC == 'u': opaska('ochraniacz_'+S, .60, .49, M_OCH, .012); p = V((s*.098, -.098, .545)); box('kolano_'+S, p, (.085, .022, .095), M_OCH, rigid(wl(p)), bevel=.010); opaska('sciagacz_'+S, .335, .285, M_OCH, .006)
    else: opaska('opaska_'+S, .285, .250, M_SIDE, .009)
    wf = lambda p, S=S: (lambda f: {'LowerLeg.'+S: 1-f, 'Foot.'+S: f})(1-ss(.07, .14, p.z)); wb = lambda p, S=S: wf(p, S) if p.y > -.075 else {'Foot.'+S: 1-ss(.10, .135, -p.y), 'Toe.'+S: ss(.10, .135, -p.y)}
    SH = [(.330, .050, .056, .008), (.300, .055, .061, .010), (.25, .055, .062, .011), (.19, .052, .058, .013), (.13, .049, .057, .012), (.09, .047, .060, .008), (.05, .046, .062, .004), (.025, .046, .062, .004)]
    mk('but_cholewa_'+S, *grid([[m(V((.099+a*sin(2*pi*j/18), cy-b*cos(2*pi*j/18), z))) for j in range(18)] for z, a, b, cy in SH], True, True), M_BUT, wf, sub=1)
    FT = [(.074, .022, .042, .062), (.055, .038, .074, .058), (.01, .046, .112, .058), (-.04, .047, .110, .057), (-.085, .050, .084, .046), (-.125, .052, .068, .040), (-.165, .047, .058, .036), (-.195, .032, .048, .032), (-.208, .013, .038, .028)]; rows = []
    for y, a, top, mid in FT:
        cx = .100+.02*ss(.02, .2, -y); r = []
        for j in range(16): c, q = cos(2*pi*j/16), sin(2*pi*j/16); zt = (top+.022)/2; r.append(m(V((cx+a*math.copysign(abs(q)**.8, q), y, max(.018, zt+(top-zt)*c)))))
        rows.append(r)
    mk('but_stopa_'+S, *grid(rows, True, True), M_BUT, wb, sub=1)
    ot = [(.077, .020), (.058, .040), (.01, .047), (-.04, .043), (-.085, .052), (-.125, .055), (-.165, .050), (-.198, .034), (-.214, .013)]
    ring = [V((.100+.02*ss(.02, .2, -y)+a-.004, y, 0)) for y, a in ot]+[V((.100+.02*ss(.02, .2, -y)-a+.004, y, 0)) for y, a in ot[::-1]]
    mk('podeszwa_'+S, *grid([[m(V((p.x, p.y, z if not (z == 0 and -.075 < p.y < -.0) else .008))) for p in ring] for z in (0, .024)], True, True), M_SOLE, wb, bevel=.002)
mk('miednica', *grid([[V((x, y, z)) for x, y in (se(a, b, 2*pi*j/20) for j in range(20))] for z, a, b in ((.83, .055, .07), (.87, .125, .105), (.95, .158, .118), (1.03, .150, .112))], True, True), M_DOL, rigid({'Hip': 1}), sub=1)
# ---------- glowa tylko do klatek upadku ----------
wg = rigid({'Head': 1}); GLT = [(1.505, .045, .055, .0), (1.54, .052, .070, -.018), (1.575, .066, .088, -.018), (1.62, .076, .098, -.012), (1.67, .079, .102, -.004), (1.72, .070, .090, .002), (1.755, .045, .058, .004), (1.768, .015, .02, .004)]
gr = lambda e, a, b: [[V(((x+e)*sin(2*pi*j/18), c-(y+e)*cos(2*pi*j/18), z+e*(z > 1.7))) for j in range(18)] for z, x, y, c in GLT[a:b]]
mk('glowa_twarz', *grid(gr(0, 0, 8), True, True), M_SKIN, wg, sub=1); mk('glowa_nos', *grid(tube([V((0, -.106, 1.665)), V((0, -.128, 1.628)), V((0, -.108, 1.618))], [(.010, .010), (.014, .012), (.010, .008)], 8, up=V((0, 0, 1))), True, True), M_SKIN, wg)
hr = [[V((q.x, q.y, q.z)) if q.y > -.045 or q.z > 1.70 else V((q.x*.9, q.y*.88, q.z)) for q in r] for r in gr(.007, 2, 8)]; mk('glowa_wlosy', *grid(hr, True, True), M_HAIR, wg, sub=1)
# ---------- karabin: chwyt w (0,0,0), lufa w -Y, wylot .60 m od chwytu ----------
wr = rigid({'Bron': 1}); WYL = .60
def kb(name, y, z, l, w, h, mt, tilt=0., bevel=.004): return box(name, (0, y, z), (w, l, h), mt, wr, rot=Matrix.Rotation(radians(tilt), 4, 'X'), bevel=bevel)
if BRON: exec(compile(open(os.path.join(HERE, 'piechota_bron.py'), encoding='utf8').read(), 'piechota_bron.py', 'exec'))
else:
    kb('karabin_komora', -.085, .045, .250, .036, .060, M_BRON); kb('karabin_pokrywa', -.080, .080, .220, .030, .020, M_BRON2); kb('karabin_chwyt', .012, -.022, .034, .028, .090, M_BRON2, 18)
    kb('karabin_kolba', .150, .030, .230, .032, .045, M_BRON, 6); kb('karabin_stopka', .262, .014, .026, .036, .105, M_BRON2)
    kb('karabin_loze', -.290, .048, .170, .040, .046, M_BRON); kb('karabin_nakladka', -.290, .083, .150, .030, .022, M_LUFA if NAC == 'r' else M_BRON2)
    for i, (y, z, t) in enumerate(((-.125, -.015, 10), (-.140, -.062, 22), (-.166, -.104, 34))): kb('karabin_magazynek%d' % i, y, z, .052, .024, .062, M_BRON2 if NAC != 'a' else M_LUFA, -t)
    mk('karabin_rura', *grid(tube([V((0, -.36, .052)), V((0, -.56, .052))], [(.0125, .0125)]*2, 10, up=V((0, 0, 1))), True, True), M_LUFA, wr); kb('karabin_muszka', -.520, .078, .018, .012, .044, M_LUFA); kb('karabin_celownik', -.190, .098, .024, .018, .018, M_BRON2)
    mk('karabin_hamulec', *grid(tube([V((0, -.55, .052)), V((0, -.556, .052)), V((0, -WYL, .052))], [(.012, .012), (.018, .018), (.021, .021)] if NAC == 'r' else [(.012, .012), (.015, .015), (.015, .015)], 10, up=V((0, 0, 1))), True, True), M_LUFA, wr)
# ---------- plecak ----------
wpl = rigid({'Chest': .75, 'Spine': .25}); PLECAK = SAPER or (NAC == 'u' and not BEZ and not MIL)
def plecak(duzy):
    k = 1. if duzy else 1.04; yb = .118; C = V((0, yb+.088*k, 1.262)); w, h, t = .300*k, .360*k, .165*k
    def pp(z, a, b, y): return [V((x, C.y+y+q, C.z+z)) for x, q in (se(a, b, 2*pi*j/24, 3.6) for j in range(24))]
    R = [(-h*.50, w*.36, t*.34, 0), (-h*.47, w*.47, t*.46, 0), (-h*.30, w*.51, t*.53, .006), (0, w*.505, t*.52, .004), (h*.28, w*.48, t*.48, .0), (h*.42, w*.45, t*.42, -.004), (h*.50, w*.34, t*.30, -.006)]
    mk('plecak_worek', *grid([pp(*r) for r in R], True, True), M_PLEC, wpl, sub=1)
    R = [(h*.20, w*.505, t*.505, .002), (h*.30, w*.515, t*.525, .002), (h*.44, w*.485, t*.475, -.002), (h*.535, w*.37, t*.33, -.006), (h*.55, w*.15, t*.12, -.006)]; g = [pp(*r) for r in R]
    for j, p in enumerate(g[0]): p.z -= .085*k*max(0, (p.y-C.y)/(t*.5))
    mk('plecak_klapa', *grid(g, True, True), M_PLECK, wpl, sub=1); PB_ = bvh([bpy.data.objects['plecak_worek'], bpy.data.objects['plecak_klapa']])
    if duzy:
        for s in (1, -1): box('plecak_kieszen_%+d' % s, C+V((s*(w*.5+.020), .0, -.070)), (.050, .105, .150), M_PLECK, wpl, bevel=.014)
        box('plecak_kieszen_tyl', C+V((0, t*.52+.016, -.090)), (.175, .046, .120), M_PLEC, wpl, bevel=.014); box('plecak_kieszen_klapka', C+V((0, t*.52+.022, -.040)), (.182, .046, .038), M_PLECK, wpl, bevel=.010)
        # zrolowany koc na gorze, przypiety paskami
        c = C+V((0, -.004, h*.5+.055)); mk('plecak_koc', *grid(tube([c+V((x, 0, 0)) for x in (-.185, -.180, -.09, 0, .09, .180, .185)], [(.030, .030)]+[(.052, .052)]*5+[(.030, .030)], 14), True, True), M_KOC, wpl, sub=1)
        for s in (1, -1):
            mk('plecak_rzemien_%+d' % s, *grid([[c+V((s*.095+dx, r*sin(a), r*cos(a))) for a in [2*pi*j/16 for j in range(16)]] for dx, r in ((-.013, .054), (-.013, .058), (.013, .058), (.013, .054))], True), M_PAS, wpl)
            q = []
            for i in range(10): z = C.z+h*.52-(h*.52+.05)*i/9; hh = PB_.ray_cast(V((s*.075, .8, z)), V((0, -1, 0))); q.append(hh[0]+V((0, .003, 0)))
            mk('plecak_pasek_%+d' % s, *grid([[p+V((-.010, 0, 0)), p+V((.010, 0, 0)), p+V((.010, .006, 0)), p+V((-.010, .006, 0))] for p in q], True, True), M_PAS, wpl)
        # znak w kolorze strony na klapie
        q = [[PB_.ray_cast(V((x, .8, z)), V((0, -1, 0)))[0]+V((0, .004, 0)) for x in (-.05, -.025, 0, .025, .05)] for z in [C.z+h*.40-.075*i/5 for i in range(6)]]; vs, fs = grid(q); mk('plecak_znak', vs, [f[::-1] for f in fs], M_SIDE, wpl, solid=.005, offs=0)
    else:      # znak V z oryginalu
        for s in (1, -1):
            q = []
            for i in range(9): t_ = i/8; x = s*(.092-.080*t_); z = C.z+.100-.23*t_; q.append([PB_.ray_cast(V((x+dx, .8, z)), V((0, -1, 0)))[0]+V((0, .004, 0)) for dx in (-.026, 0, .026)])
            vs, fs = grid(q); mk('plecak_V_%+d' % s, vs, [f[::-1] for f in fs], M_SIDE, wpl, solid=.005, offs=0)
    if NAC != 'u' or duzy: szelki(M_PAS if NAC != 'u' else M_KAM, .036, .016 if NAC != 'r' else .010, .098, 1.14)
if SAPER: M_KOC = tk('koc', {'r': (98, 92, 72), 'u': (72, 84, 72), 'a': (158, 146, 116)}[NAC], None, .8)
if PLECAK: plecak(SAPER)
if BEZ:      # V wszyte w plecy koszuli, przedluzenie czerwonych szelek
    for s in (1, -1):
        q = []
        for i in range(15): t_ = i/14; x = s*(.092-.078*t_); z = 1.395-.215*t_; q.append([TB.ray_cast(V((x+dx, .8, z)), V((0, -1, 0)))[0]+V((0, .004, 0)) for dx in (-.028, -.009, .009, .028)])
        vs, fs = grid(q); mk('znak_V_%+d' % s, vs, [f[::-1] for f in fs], M_SIDE, w_torso, solid=.005, offs=0)
# ---------- szkielet ----------
ar = bpy.data.armatures.new('Szkielet'); AO = bpy.data.objects.new('Postac_Szkielet', ar); COL.objects.link(AO); bpy.context.view_layer.objects.active = AO; bpy.ops.object.mode_set(mode='EDIT')
def bone(n, h, t, par=None, z=(0, 1, 0), con=False):
    b = ar.edit_bones.new(n); b.head, b.tail = h, t; b.align_roll(V(z)); b.use_deform = n != 'Root'
    if par: b.parent = ar.edit_bones[par]; b.use_connect = con
UP = (0, -1, 0)
bone('Root', (0, .25, 0), (0, 0, 0), z=(0, 0, 1)); bone('Hip', (0, 0, .96), (0, 0, 1.08), 'Root', UP); bone('Spine', (0, 0, 1.08), (0, 0, 1.22), 'Hip', UP, True)
bone('Chest', (0, 0, 1.22), (0, .008, 1.46), 'Spine', UP, True); bone('Neck', (0, .008, 1.46), (0, .003, 1.53), 'Chest', UP, True); bone('Head', (0, .003, 1.53), (0, .003, 1.74), 'Neck', UP, True)
for s, S in ((1, 'L'), (-1, 'R')):
    m = lambda v: V((s*v[0], v[1], v[2])); A, E, W = ARM[S]
    bone('Shoulder.'+S, m((.03, .0, 1.43)), A, 'Chest', UP); bone('UpperArm.'+S, A, E, 'Shoulder.'+S); bone('LowerArm.'+S, E, W, 'UpperArm.'+S, con=True); bone('Hand.'+S, W, W+(W-E).normalized()*.16, 'LowerArm.'+S, con=True)
    bone('UpperLeg.'+S, m(HIP), m(KNEE), 'Hip'); bone('LowerLeg.'+S, m(KNEE), m(ANK), 'UpperLeg.'+S, con=True); bone('Foot.'+S, m(ANK), m((.112, -.115, .03)), 'LowerLeg.'+S, (0, 0, -1), True); bone('Toe.'+S, m((.112, -.115, .03)), m((.118, -.20, .025)), 'Foot.'+S, (0, 0, -1), True)
bone('Bron', (0, 0, 0), (0, -.3, 0), 'Root', (0, 0, 1))
bpy.ops.object.mode_set(mode='OBJECT')
for pb in AO.pose.bones: pb.rotation_mode = 'XYZ'
for k, v in dict(bron=1., glowa=0.).items(): AO[k] = v      # bron=1: dlonie zacisniete na karabinie; glowa=1: glowa z klatek upadku
def pvar(d, name, prop): q = d.variables.new(); q.name = name; q.type = 'SINGLE_PROP'; q.targets[0].id = AO; q.targets[0].data_path = '["%s"]' % prop
if KOB: exec(compile(open(os.path.join(HERE, 'kobieta.py'), encoding='utf8').read(), 'kobieta.py', 'exec'))
_sy = os.path.join(HERE, 'dopasowanie', '%s-%s_sylwetka.json' % (NAC, PLEC))
if os.path.exists(_sy):      # grubosc ciala dopasowana do oryginalnych sprite'ow (dopasuj.py sylwetka)
    import json, numpy as np
    exec(compile(open(os.path.join(HERE, 'sylwetka.py'), encoding='utf8').read(), 'sylwetka.py', 'exec')); SY = json.load(open(_sy)); SY['bron'] = 1.15; OSIE = {b.name: (tuple(b.head_local), tuple(b.tail_local)) for b in ar.bones}
    for o in OBJ:
        if o.name.startswith(('glowa_', 'czapka_')): continue
        gn = {g.index: g.name for g in o.vertex_groups}; me = o.data; P0 = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', P0); P0 = P0.reshape(-1, 3).astype(float); WB = {k: np.zeros(len(P0)) for k in gn.values()}
        for v in me.vertices:
            t = sum(g.weight for g in v.groups) or 1
            for g in v.groups: WB[gn[g.group]][v.index] = g.weight/t
        me.vertices.foreach_set('co', ksztalt(P0, WB, np.full(len(P0), o.name.startswith('karabin')), SY).astype(np.float32).ravel()); me.update()
    bpy.ops.object.mode_set(mode='EDIT')
    for S, s in (('L', 1), ('R', -1)):
        E_ = {n: (ar.edit_bones[n+S].head.copy(), ar.edit_bones[n+S].tail.copy(), ar.edit_bones[n+S].roll) for n in ('UpperArm.', 'LowerArm.', 'Hand.')}; ar.edit_bones['Shoulder.'+S].tail.x -= s*SY['barki']
        for n, (h_, t_, r_) in E_.items(): b = ar.edit_bones[n+S]; b.head = h_-V((s*SY['barki'], 0, 0)); b.tail = t_-V((s*SY['barki'], 0, 0)); b.roll = r_
    bpy.ops.object.mode_set(mode='OBJECT')
for o in OBJ:
    o.parent = AO; m = o.modifiers.new('Armature', 'ARMATURE'); m.object = AO
    for pre, prop, on in (('zacisk_', 'bron', 1), ('palec_', 'bron', 0), ('glowa_', 'glowa', 1)):
        if o.name.startswith(pre):
            for at in ('hide_render', 'hide_viewport'): d = o.driver_add(at).driver; d.type = 'SCRIPTED'; pvar(d, 'v', prop); d.expression = 'v<0.5' if on else 'v>0.5'
exec(compile(open(os.path.join(HERE, 'piechota_koniec.py'), encoding='utf8').read(), 'piechota_koniec.py', 'exec'))
exec(compile(open(os.path.join(HERE, 'tkaniny.py'), encoding='utf8').read(), 'tkaniny.py', 'exec'))
exec(compile(open(os.path.join(HERE, 'ziemia.py'), encoding='utf8').read(), 'ziemia.py', 'exec'))
HA = bpy.data.objects.new('HEAD_ANCHOR', None); COL.objects.link(HA); HA.empty_display_size = .05; HA.parent = AO; HA.parent_type = 'BONE'; HA.parent_bone = 'Neck'
bpy.context.view_layer.update(); HA.matrix_world = Matrix.Translation((0, .0, 1.50))
exec(compile(open(os.path.join(HERE, 'animacje.py'), encoding='utf8').read(), 'animacje.py', 'exec'))
AO['opis'] = '%s-%s %s. Akcje: Gra_86 (klatki 1-86 = klatki gry 0-85), Upadek_12, Chod_16. ow_side = kolor strony, ow_skin = skora.' % (KLASA, PLEC, OPIS)
AO.show_in_front = True; ar.display_type = 'STICK'; AO.animation_data.action = bpy.data.actions['Gra_86']; SC.frame_set(1)
bad = [(o.name, sum(1 for v in o.data.vertices if not v.groups)) for o in OBJ]; print('OBIEKTY', len(OBJ), 'TROJKATY', sum(len(p.vertices)-2 for o in OBJ for p in o.data.polygons), 'BEZ WAG', [b for b in bad if b[1]])
bpy.context.preferences.filepaths.save_version = 0
if os.environ.get('ROB'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['ROB'], compress=True)      # wersja robocza z glowa: gra potrzebuje jej tylko w klatkach upadku i w cieniu
if 1:      # sam model jest bez glowy
    for o in [o for o in OBJ if o.name.startswith('glowa_')]: OBJ.remove(o); bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.environ['WYJ'], compress=True)
