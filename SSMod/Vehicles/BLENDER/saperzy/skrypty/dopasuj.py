"""Dopasowuje sylwetke i pozy modelu 3D do oryginalnych klatek z gry (6 kierunkow naraz).
blender.exe -b ../../../../Vehicles/BLENDER/saperzy/r-m-sol.blend --python dopasuj.py -- sylwetka | pozy <czesc> <ile czesci>
Wynik: dopasowanie/<n>_sylwetka.json (mnozniki grubosci) i dopasowanie/<n>_pozy_<czesc>.json (obroty kosci na klatke)."""
import bpy, sys, os, math, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ARGV = sys.argv[sys.argv.index('--')+1:]; NP_ = os.path.basename(bpy.data.filepath)[:3]; os.environ['NACJA'], os.environ['PLEC'] = NP_[0], NP_[2]
from pakuj import rd, decode, read_p16, SIDE, SKIN, HAIR, SOL, WL
NAC, PLEC = NP_[0], NP_[2]; PLECAK = NAC == 'u'; OUT = os.path.join(HERE, 'dopasowanie'); os.makedirs(OUT, exist_ok=True)
src = open(os.path.join(HERE, 'animacje.py'), encoding='utf8').read(); DRY = True; NOFIT = 'od_zera' in ARGV
exec(compile(src[:src.index('# ============ zestaw glowny')], 'animacje.py', 'exec'))
exec(compile(src[src.index('def frame(n):'):src.index('for n in range(86): frame(n)')], 'frame', 'exec')); exec(compile(src[src.index('SPADA ='):src.index('for n in range(12): fall(n)')], 'fall', 'exec'))
PX, sE, cE = 39.3, 18/(28*math.sqrt(3)/2), math.sqrt(1-(18/(28*math.sqrt(3)/2))**2); H, W, AX, AY = 110, 124, 62, 66; rng = np.random.default_rng(3)
# ---- punkty na powierzchni ----
KOL = {'r': dict(gora=(36, 56, 14), dol=(33, 52, 11), buty=(44, 41, 36), bron=(30, 44, 28), bron2=(24, 36, 22), lufa=(95, 110, 115)), 'u': dict(gora=(28, 30, 28), dol=(64, 71, 77), buty=(40, 40, 38), kamizelka=(66, 69, 64), ochraniacz=(40, 37, 32), plecak=(74, 78, 73), plecak_klapa=(66, 70, 65), bron=(26, 28, 26), bron2=(20, 21, 20), lufa=(40, 44, 45)),
       'a': dict(gora=(14, 15, 13), dol=(9, 10, 9), buty=(24, 25, 24), biel=(145, 150, 140), sakwa=(128, 118, 96), bron=(82, 70, 50), bron2=(66, 56, 40), lufa=(48, 48, 46))}[NAC]; KOL.update(ow_side=(120, 6, 6), ow_skin=(118, 84, 60), ow_hair=(60, 40, 20), podeszwa=(15, 14, 12), metal=(90, 90, 86), paski=(40, 30, 22))
OSIE = {b.name: (tuple(b.head_local), tuple(b.tail_local)) for b in RB}
BN = [b.name for b in RB]; BI = {n: i for i, n in enumerate(BN)}; pos, wei, kol, typ = [], [], [], []; N = 9000
obs = [o for o in bpy.data.objects if o.type == 'MESH']; area = {}
for o in obs: o.data.calc_loop_triangles(); area[o] = sum(t.area for t in o.data.loop_triangles)
tot = sum(area.values())
for o in obs:
    me = o.data; T = me.loop_triangles; a = np.array([t.area for t in T]); k = max(12, int(N*area[o]/tot*(3 if 'karabin' in o.name else 1))); j = rng.choice(len(T), k, p=a/a.sum()); vi = np.array([t.vertices for t in T])[j]; co = np.array([v.co for v in me.vertices]); r = np.sort(rng.random((k, 2)), 1); b = np.stack([r[:, 0], r[:, 1]-r[:, 0], 1-r[:, 1]], 1)
    gn = {g.index: BI[g.name] for g in o.vertex_groups}; w = np.zeros((len(me.vertices), len(BN)))
    for v in me.vertices:
        for g in v.groups: w[v.index, gn[g.group]] = g.weight
    pos.append((co[vi]*b[..., None]).sum(1)); wei.append((w[vi]*b[..., None]).sum(1)); kol.append(np.tile(np.array(KOL.get(me.materials[0].name, (60, 60, 60)), float), (k, 1))); typ += [1 if o.name.startswith('zacisk') else 2 if o.name.startswith('palec') else 3 if o.name.startswith('glowa') else 4 if o.name.startswith('karabin') else 0]*k
pos, wei, kol, typ = np.concatenate(pos), np.concatenate(wei), np.concatenate(kol), np.array(typ); wei /= wei.sum(1, keepdims=True); USED = [i for i in range(len(BN)) if wei[:, i].any()]; RI = {i: np.array(REST[BN[i]].inverted()) for i in USED}
SP = {i: (np.flatnonzero(wei[:, i] > .001),) for i in USED}; SP = {i: (q[0], wei[q[0], i][:, None]) for i, q in SP.items()}
def skin(P0):
    out = np.zeros_like(P0); MAT = {}
    def pm(n):
        if n not in MAT: p = RB[n].parent; MAT[n] = (pm(p.name) if p else Matrix())@REL[n]@PB[n].matrix_basis
        return MAT[n]
    for i in USED: M = np.array(pm(BN[i]))@RI[i]; q, w = SP[i]; out[q] += w*(P0[q]@M[:3, :3].T+M[:3, 3])
    out[:, 2] = np.maximum(out[:, 2], 0); return out, MAT
# ---- obraz: zajetosc + kolor, lekko rozmyte ----
def blur(a):
    for ax in (0, 1): a = (np.roll(a, 1, ax)+2*a+np.roll(a, -1, ax))/4
    return a
def orig(F, pal, k): i, _ = decode(F[k]); c = np.zeros((H, W, 4), np.float32); y, x = np.nonzero(i); Y, X = y+AY+F[k][0][1], x+AX+F[k][0][0]; q = (Y >= 0) & (Y < H) & (X >= 0) & (X < W); c[Y[q], X[q], 0] = 1; c[Y[q], X[q], 1:] = pal[i[y[q], x[q]]]/95.; return blur(c)
PE = HERE+'/../../../../People/'; FO = rd(PE+SOL+'.gmz', b'Z'); FF = rd(PE+SOL+'-fal.gmz', b'Z'); po = read_p16(PE+SOL+'.p16', {0: SIDE, 1: SKIN}).astype(float); pf = read_p16(PE+SOL+'-fal.p16', {0: SIDE, 1: SKIN, WL: HAIR}).astype(float)
OG = {}
def cel(n):
    if n not in OG: OG[n] = [orig(FO, po, d*86+n) for d in range(6)] if n < 86 else [orig(FF, pf, d*12+n-86) for d in range(6)]
    return OG[n]
ROT = [(math.cos(a), math.sin(a)) for a in [math.radians(q+90) for q in (60, 0, -60, -120, 180, 120)]]; K4 = np.concatenate([np.ones((len(pos), 1)), kol/95.], 1).astype(np.float32)
def obraz(P, m, d, obr=0.):
    c, s = ROT[d]
    if obr: a = math.atan2(s, c)+obr; c, s = math.cos(a), math.sin(a)
    x = P[m, 0]*c-P[m, 1]*s; y = P[m, 0]*s+P[m, 1]*c; z = P[m, 2]; X = np.floor(AX+x*PX).astype(int); Y = np.floor(AY-(y*sE+z*cE)*PX).astype(int); q = (X >= 0) & (X < W) & (Y >= 0) & (Y < H); o = np.argsort((z*sE-y*cE)[q]); im = np.zeros((H*W, 4), np.float32); im[(Y[q]*W+X[q])[o]] = K4[m][q][o]; return blur(im.reshape(H, W, 4))
WAG = np.array([1.2, 1, 1, 1], np.float32)
def koszt(P, n, bron_, kier=range(6), obr=0.):
    m = np.flatnonzero((typ != (2 if bron_ else 1)) & ((typ != 3) | (n >= 86))); G = cel(n); return sum((((obraz(P, m, d, obr)-G[d])**2)*WAG).sum()/max(1., G[d][..., 0].sum()) for d in kier)/len(kier)
# ---- sylwetka ----
SN = ['ramie', 'przedramie', 'dlon', 'udo', 'lydka', 'stopa', 'x95', 'x110', 'x125', 'x140', 'y95', 'y110', 'y125', 'y140', 'barki', 'bron', 'wzrost']
exec(compile(open(os.path.join(HERE, 'sylwetka.py'), encoding='utf8').read(), 'sylwetka.py', 'exec'))
def poza(n):
    if n < 86: frame(n)
    else: fall(n-86)
    popraw(n)
if ARGV[0] == 'sylwetka':
    kl = [0, 2, 12, 20, 27, 30, 40, 52, 57, 77, 81, 82]; LB = {'Bron': typ == 4}; S0 = []; WB = {b: wei[:, BI[b]] for b in BN}
    for n in kl:
        poza(n); MM = {}; skin(pos); S0.append((n, AO['bron'] > .5, {b.name: (b.location.copy(), b.rotation_euler.copy()) for b in PB}))
    def f(v):
        P0 = ksztalt(pos, WB, typ == 4, dict(zip(SN, v))); t = 0
        for n, br, st in S0:
            for b, (l, r) in st.items(): PB[b].location = l; PB[b].rotation_euler = r
            t += koszt(skin(P0)[0], n, br, (1, 3, 5) if n % 2 else (0, 2, 4))
        return t/len(kl)+.10*sum((np.array(v[:14])-1)**2)+4*v[14]**2+.1*(v[15]-1)**2+4*(v[16]-1)**2
    start = json.load(open(OUT+'/%s_sylwetka.json' % NP_)) if os.path.exists(OUT+'/%s_sylwetka.json' % NP_) else {}; v = [1.]*14+[0., 1., 1.]; b = f(v); s = [.12]*14+[.02, .2, .02]; print('START %.4f' % b, flush=True); t0 = time.time()
    while max(np.array(s)/([.12]*14+[.02, .2, .02])) > .15 and time.time()-t0 < 50:
        for i in range(len(v)):
            for sg in (1, -1):
                u = list(v); u[i] += sg*s[i]; c = f(u)
                if c < b: b, v = c, u; break
            else: s[i] *= .5
    print('SYLWETKA %.4f' % b, {k: round(x, 3) for k, x in zip(SN, v)}); D = {k: round(x*start.get(k, 1) if k != 'barki' else x+start.get(k, 0), 4) for k, x in zip(SN, v)}; json.dump(D, open(OUT+'/%s_sylwetka.json' % NP_, 'w'), indent=1); sys.exit()
# ---- pozy ----
UPAD = ARGV[1] == 'upadek'; cz, ile = (86, 1) if UPAD else (int(ARGV[1]), int(ARGV[2])); PG = json.load(open(HERE+'/wzor/punkty.json'))[NP_]['glowa']; WYN = {}; sumy = [0, 0]
def rv(v, ax, a): return Matrix.Rotation(a, 3, ax)@v
def obroc(m, n):      # poza czolgania m obrocona o roznice kierunkow glowy, z wylotem lufy klatki n
    AO['bron'] = 1.; popraw(m); a = rz(HEAD[n-52]-HEAD[m-52]); h, w = a@pose('Hip'), a@pose('Bron')@REST['Bron'].inverted(); h.translation += V((*(V(PG[n])-(a@pose('Neck')@REST['Neck'].inverted()@V((0, 0, 1.5)))).xy, 0)); w.translation += MU(n)-w@WYLOT; put('Hip', h); put('Bron', w@REST['Bron'])
def start(n):
    poza(n)
    if n < 81: w = pose('Bron')@REST['Bron'].inverted(); w.translation += MU(n)-w@WYLOT; put('Bron', w@REST['Bron'])
    if 52 <= n < 74 and POZY:
        b = (koszt(skin(pos)[0], n, True), None)
        for m in range(52, 74): obroc(m, n); b = min(b, (koszt(skin(pos)[0], n, True)+.03, m), key=lambda x: x[0])
        obroc(b[1], n) if b[1] else poza(n)
def stan(): return AO['bron'], {b: (PB[b].location.copy(), PB[b].rotation_euler.copy()) for b in PB.keys()}
def ustaw(s):
    AO['bron'] = s[0]
    for b, (l, r) in s[1].items(): PB[b].location = l; PB[b].rotation_euler = r
pop = None
NAJ = {}
for n, WAR in [(n, w) for n in range(cz, 98 if UPAD else 86, ile) for w in ((0, 1) if UPAD and n > 86 else (0,))]:
    if UPAD: P(glowa=1)
    start(n)
    if n == 86 and not POZY.get('86') and '0' in POZY: popraw(0)
    if UPAD and WAR == 0: stan0 = stan()
    if UPAD and WAR and pop: w = stan(); ustaw(pop); AO['bron'] = w[0]      # drugi start: poza z poprzedniej klatki
    if True: pass
    br = AO['bron'] > .5; obr = math.radians(SC['upadek_obrot'][n-86]) if n >= 86 and 'upadek_obrot' in SC else 0.; HP = pose('Hip').copy(); e0 = {b: PB[b].rotation_euler.copy() for b in PB.keys()}; LG = {}; AR = {}; dwie = n < 50 or 52 <= n < 81 or n == 86; W0 = pose('Bron')@REST['Bron'].inverted(); Mz = W0@WYLOT; ra = 0. if n >= 86 else 1.
    for S in 'LR':
        a, k, t = base('UpperLeg.'+S).translation.copy(), base('LowerLeg.'+S).translation.copy(), base('Foot.'+S).translation.copy(); LG[S] = (t, (k-a)-(t-a)*((k-a).dot(t-a)/(t-a).length_squared), pose('Foot.'+S).to_3x3())
        a, k, t = base('UpperArm.'+S).translation.copy(), base('LowerArm.'+S).translation.copy(), base('Hand.'+S).translation.copy(); AR[S] = (t, (k-a)-(t-a)*((k-a).dot(t-a)/(t-a).length_squared), pose('Hand.'+S).to_3x3())
    WI = W0.inverted(); AT = {S: (WI@AR[S][0], WI.to_3x3()@AR[S][2]) for S in 'LR'}; chwyt = {'R': dwie or n in (50, 51), 'L': dwie}
    NP = 3+3+3+3+6+2+4+2+3+3+6; MN = 1.6 if UPAD else 1.; KR = MN*np.array([.04]*3+[.12]*3+[.10]*3+[.15]*3+[.06]*6+[.3]*2+[.2]*4+[.3]*2+[.06]*3+[.05 if n > 80 else .0]*3+[.0 if chwyt['L'] else .06]*3+[.0 if chwyt['R'] else .06]*3)
    def zastosuj(p):
        h = Matrix.Translation(HP.translation+V(p[0:3]))@(Euler(p[3:6]).to_matrix()@HP.to_3x3()).to_4x4(); put('Hip', h)
        for b, k in (('Spine', .4), ('Chest', .6)): PB[b].rotation_euler = [x+y*k for x, y in zip(e0[b], p[6:9])]
        PB['Neck'].rotation_euler = [x+y for x, y in zip(e0['Neck'], p[9:12])]
        for q, S in enumerate('LR'):
            t = LG[S][0]+V(p[12+3*q:15+3*q]); t.z = max(t.z, .055); ax = (t-base('UpperLeg.'+S).translation).normalized(); limb('UpperLeg.'+S, 'LowerLeg.'+S, t, rv(LG[S][1], ax, p[18+q])); R = Euler((0, 0, p[21+2*q])).to_matrix()@LG[S][2]@Matrix.Rotation(p[20+2*q], 3, 'X'); B_ = base('Foot.'+S).to_3x3(); PB['Foot.'+S].rotation_euler = (B_.inverted()@R).to_euler('XYZ')
        R = (Matrix.Rotation(p[26], 3, 'Z')@W0.to_3x3()@Matrix.Rotation(p[27], 3, 'X')@Matrix.Rotation(p[28], 3, 'Y')); T = Mz+V(p[29:32]); Wn = Matrix.Translation(T-R@WYLOT)@R.to_4x4()
        if n > 80 and n < 86: C = pose('Chest')@CH0i; Wn = C@Wn
        put('Bron', Wn@REST['Bron'])
        for q, S in enumerate('LR'):
            t = Wn@AT[S][0] if chwyt[S] else AR[S][0]+V(p[32+3*q:35+3*q]); t.z = max(t.z, .03); a = base('UpperArm.'+S).translation; ax = (t-a).normalized(); limb('UpperArm.'+S, 'LowerArm.'+S, t, rv(AR[S][1], ax, p[24+q])); R2 = R@AT[S][1] if chwyt[S] else AR[S][2]; PB['Hand.'+S].rotation_euler = (base('Hand.'+S).to_3x3().inverted()@R2).to_euler('XYZ')
    CH0i = pose('Chest').inverted() if 81 <= n < 86 else None; SKR = np.where(KR > 0, KR, 1)
    def f(p):
        zastosuj(p); P, MAT = skin(pos); c = koszt(P, n, br, range(6), obr)
        if n < 86: g = MAT['Neck']@REST['Neck'].inverted()@V((0, 0, 1.5)); c += 6*(g-V(PG[n])).length_squared
        for S in 'LR':
            if chwyt[S]: c += 8*(MAT['Hand.'+S].translation-(MAT['Bron']@REST['Bron'].inverted()@AT[S][0])).length_squared
        return c+.004*((p/SKR)**2).sum()
    p = np.zeros(NP); s = KR.copy(); b = b0 = f(p); t0 = time.time()
    for it in range(9):
        zm = 0
        for i in rng.permutation(np.flatnonzero(KR)):
            for sg in rng.permutation((1, -1)):
                u = p.copy(); u[i] += sg*s[i]; c = f(u)
                if c < b: b, p = c, u; zm += 1; s[i] *= 1.2; break
            else: s[i] *= .5
        if time.time()-t0 > float(os.environ.get('SEK', 12))*(1.6 if n > 86 else 2. if 50 <= n < 81 else .7): break
    zastosuj(p)
    if n in NAJ and NAJ[n][0] <= b: pop = NAJ[n][1]; print('KL %d %.3f -> %.3f' % (n, b0, NAJ[n][0]), flush=True); continue
    NAJ[n] = (b, stan()); pop = stan() if WAR or n == 86 or not UPAD else pop; WYN[n] = {q: [[round(x, 5) for x in PB[q].location], [round(x, 5) for x in PB[q].rotation_euler]] for q in KEYB}; sumy[0] += b0; sumy[1] += b; json.dump(WYN, open(OUT+'/%s_pozy_%s.json' % (NP_, ARGV[1]), 'w')); print('KL %d %.3f -> %.3f' % (n, b0, b), flush=True)
print('SREDNIO %.3f -> %.3f' % (sumy[0]/len(WYN), sumy[1]/len(WYN)))
