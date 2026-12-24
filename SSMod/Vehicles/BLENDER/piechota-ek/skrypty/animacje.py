"""Wszystkie pozy zolnierza z karabinem. Zalezy tylko od szkieletu, wiec dziala tez na recznie poprawionym modelu:
blender.exe -b moj_model.blend --python animacje.py -- zapisz nowy_plik.blend"""
import bpy, sys
from math import sin, cos, pi, radians, degrees, sqrt, atan2, acos
from mathutils import Vector as V, Matrix, Euler
AO = bpy.data.objects['Postac_Szkielet']; PB = AO.pose.bones; SC = bpy.context.scene; RB = AO.data.bones
def ss(a, b, x): t = max(0., min(1., (x-a)/(b-a))); return t*t*(3-2*t)
HIP, KNEE, ANK = [V(v) for v in (RB['UpperLeg.L'].head_local, RB['LowerLeg.L'].head_local, RB['LowerLeg.L'].tail_local)]
L1, L2 = (KNEE-HIP).length, (ANK-KNEE).length; HZ0 = RB['Hip'].head_local.z
REST = {b.name: b.matrix_local.copy() for b in RB}; REL = {b.name: (REST[b.parent.name].inverted()@REST[b.name] if b.parent else REST[b.name]) for b in RB}
RX = {'UpperLeg': atan2(KNEE.y-HIP.y, HIP.z-KNEE.z), 'LowerLeg': atan2(ANK.y-KNEE.y, KNEE.z-ANK.z)}
def rx(a): return Matrix.Rotation(radians(a), 4, 'X')
def rz(a): return Matrix.Rotation(radians(a), 4, 'Z')
# ---- kinematyka bez przeliczania sceny ----
def base(b): p = RB[b].parent; return (pose(p.name) if p else Matrix())@REL[b]
def pose(b): return base(b)@PB[b].matrix_basis
def put(b, M):          # M: pelna macierz kosci w ukladzie szkieletu
    B = base(b).inverted()@M; PB[b].rotation_euler = B.to_euler('XYZ')
    if b in ('Hip', 'Bron'): PB[b].location = B.translation
def orient(b, y, x=None):
    B = base(b); y = V(y).normalized(); R = B.to_3x3()
    if x is None: R = R.col[1].rotation_difference(y).to_matrix()@R
    else: x = V(x); x = (x-y*x.dot(y)).normalized(); R = Matrix((x, y, x.cross(y))).transposed()
    PB[b].rotation_euler = (B.to_3x3().inverted()@R).to_euler('XYZ')
def limb(b1, b2, tgt, pole):
    A = base(b1).translation; la, lb = RB[b1].length, RB[b2].length; d = V(tgt)-A; D = max(abs(la-lb)+.01, min(d.length, (la+lb)*.998)); u = d.normalized()
    p = V(pole); p = (p-u*p.dot(u)).normalized(); c = (la*la+D*D-lb*lb)/(2*la*D); E = A+u*la*c+p*la*sqrt(max(0, 1-c*c))
    orient(b1, E-A); orient(b2, A+u*D-E)
def foot(S, pitch=0., yaw=0., toe=0.):   # pitch + palce w dol
    d = rz(yaw)@rx(pitch)@(RB['Foot.'+S].tail_local-RB['Foot.'+S].head_local); orient('Foot.'+S, d, rz(yaw)@V((1, 0, 0))); PB['Toe.'+S].rotation_euler = (radians(toe), 0, 0)
def legw(S, x, y, z, pitch=0., pole=(0, -1, 0), toe=0.): limb('UpperLeg.'+S, 'LowerLeg.'+S, V((x, y, z)), pole); foot(S, pitch, 0, toe)
def hand(S, d, up=(0, 0, 1)): d = V(d).normalized(); orient('Hand.'+S, d, d.cross(-V(up)))
def P(**k):
    for a, b in k.items(): AO[a] = float(b)
def clear():
    for p in PB:
        if not p.name.startswith('Skirt'): p.rotation_euler = (0, 0, 0); p.location = (0, 0, 0)
    P(bron=1, glowa=0)
KEYB = [b for b in PB.keys() if not b.startswith('Skirt') and b != 'Root']
def key(f):
    for b in KEYB: PB[b].keyframe_insert('rotation_euler', frame=f)
    for b in ('Hip', 'Bron'): PB[b].keyframe_insert('location', frame=f)
    for p in ('bron', 'glowa'): AO.keyframe_insert('["%s"]' % p, frame=f)
def torso(pitch=0., yaw=0., roll=0.):
    for b, k in (('Spine', .4), ('Chest', .6)): PB[b].rotation_euler = (radians(pitch*k), radians(yaw*k), radians(roll*k))
# ---- nogi w chodzie i staniu (biodra pionowo) ----
def leg(S, y, z, pitch, hz):
    dy, dz = y-HIP.y, hz-z; D = min(sqrt(dy*dy+dz*dz), (L1+L2)*.9995); b0 = atan2(dy, dz)
    a = acos((L1*L1+D*D-L2*L2)/(2*L1*D)); b = acos((L1*L1+L2*L2-D*D)/(2*L1*L2)); th = b0-a; ra = th-RX['UpperLeg']; rk = th+(pi-b)-RX['LowerLeg']
    PB['UpperLeg.'+S].rotation_euler.x = ra; PB['LowerLeg.'+S].rotation_euler.x = rk-ra; PB['Foot.'+S].rotation_euler.x = pitch-rk
def legs_stand(rback=0.):
    leg('L', .035-.03*(rback > 0), .095, 0, HIP.z-.004); PB['Hip'].location.y = -.004
    leg('R', -.045+rback, .095+.03*(rback > .1), radians(22)*(rback > .1), HIP.z-.004)
    if rback > .1: PB['Toe.R'].rotation_euler.x = -radians(22)
STEP = .71
def legs_walk(f):
    ph = f/16; drop = .038+.022*cos(4*pi*(ph-.25)); hz = HIP.z-drop; PB['Hip'].location.y = -drop
    for S, o in (('L', .25), ('R', .75)):
        u = (ph+o) % 1.
        if u < .5: t = u*2; y = -STEP/2+STEP*t-.05*ss(.62, 1, t); pit = -radians(14)*(1-ss(0, .22, t))+radians(38)*ss(.62, 1, t); z = 0
        else: t = (u-.5)*2; y = STEP/2-.05-(STEP-.05)*ss(0, 1, t); z = .114+.115*sin(pi*min(1, t*1.05))*(1-t*.35)+.066*(1-ss(0, .5, t)); pit = radians(38)*(1-ss(0, .75, t))-radians(14)*ss(.6, 1, t)
        need = max(.127*sin(pit)+.095*cos(pit), .095*cos(pit)-.074*sin(pit)); z = need if u < .5 else max(z, need+.004)
        leg(S, y, z, pit, hz); PB['Toe.'+S].rotation_euler.x = -max(0, pit)*(1 if u < .5 else 1-ss(.5, .75, u))
    return cos(2*pi*ph+pi/2)
# ---- rece ----
def arm_free(S, w=.04, el=.22): PB['UpperArm.'+S].rotation_euler = (w, 0, (1 if S == 'L' else -1)*radians(3)); PB['LowerArm.'+S].rotation_euler = (-el, 0, 0)
def act(n): a = bpy.data.actions.get(n) or bpy.data.actions.new(n); bpy.data.actions.remove(a); a = bpy.data.actions.new(n); a.use_fake_user = True; AO.animation_data_create(); AO.animation_data.action = a
FAN = (25, 15, 5, -5, -15, -25)
# ---- karabin: wylot M zmierzony w oryginale (punkty.json), u = kierunek lufy ----
import json, os
PKT = json.load(open(os.path.join(HERE, 'wzor', 'punkty.json')))['%s-%s' % (NAC, PLEC)]['wylot']; MU = lambda n: V(PKT[n])
az = lambda v: degrees(atan2(v.x, -v.y)); WYLOT = V((0, -.60, .052)); GW = [Matrix()]
def bron(M, u, up=(0, 0, 1)):
    y = -V(u).normalized(); z = V(up); z = (z-y*z.dot(y)).normalized(); R = Matrix((y.cross(z), y, z)).transposed(); GW[0] = Matrix.Translation(V(M)-R@WYLOT)@R.to_4x4(); put('Bron', GW[0]@REST['Bron'])
def prawa(pole=(-.55, 1, -.35)): W = GW[0]; r = W.to_3x3(); limb('UpperArm.R', 'LowerArm.R', W@V((-.026, .072, -.004)), pole); hand('R', r@V((.10, -1, -.28)), r@V((0, -.28, 1)))
def lewa(pole=(.45, .35, -1)): W = GW[0]; r = W.to_3x3(); limb('UpperArm.L', 'LowerArm.L', W@V((.062, -.215, -.012)), pole); hand('L', r@V((-.80, -.52, .12)), r@V((.52, -.80, 0)))
def trzyma(M, u, up=(0, 0, 1), pr=(-1, .6, -.05), pl=(.45, .35, -1)): bron(M, u, up); prawa(pr); lewa(pl)
AZ0 = az(MU(0)); KOLBA = V((-.25, -.05, 1.12))
def nisko(n, dz=0.):       # karabin w poprzek tulowia, wylot w lewo w dol
    M = MU(n)+V((0, 0, dz)); y = az(M)-AZ0; trzyma(M, M-rz(y)@(KOLBA+V((0, 0, dz)))); return y
def stoi(n, rback=0.): clear(); legs_stand(rback); y = az(MU(n))-AZ0; torso(2, y*.9); PB['Neck'].rotation_euler = (0, radians(-y*.4), 0); nisko(n)
def celuje(n, a, noc=0.): torso(3, a-28); PB['Neck'].rotation_euler = (0, radians(28-a*.6), 0); trzyma(MU(n), rz(a)@V((0, -1, 0)))
def idzie(n, f, cel=False):
    clear(); c = legs_walk(f % 16); PB['Hip'].rotation_euler.y = radians(4)*c
    if cel: celuje(n, az(MU(n))+5-az(MU(27)))
    else: y = az(MU(n))-AZ0; torso(4, y*.8-4*c); PB['Neck'].rotation_euler = (radians(-3), radians(-y*.4), 0); nisko(n, -.03)
def kleczy(n, a):       # prawe kolano na ziemi, lewa stopa z przodu
    clear(); PB['Hip'].location = (0, .465-HIP.z, -.17); PB['Hip'].rotation_euler.x = radians(6)
    legw('L', .13, -.25, .095); limb('UpperLeg.R', 'LowerLeg.R', V((-.115, .60, .115)), (0, -1, -.6)); foot('R', 62, 0, -50)
    torso(30, 0); PB['Chest'].rotation_euler.y = radians(a-24); PB['Neck'].rotation_euler = (radians(-22), radians(20-a*.6), 0); trzyma(MU(n), rz(a)@V((0, -1, 0)))
def splay(S, q, h, hy, bx=0.):       # lezac: q=0 noga prosta, q=1 kolano podciagniete w bok
    s = 1 if S == 'L' else -1; R = rz(h); limb('UpperLeg.'+S, 'LowerLeg.'+S, R@V((bx+s*(.095+.13*q), hy+.85-.29*q, .070)), R@V((s, -.25, -.12)))
    d = R@V((s*(.25+.5*q), 1, -.12)); orient('Foot.'+S, d, R@V((-1, s*.4, 0))); PB['Toe.'+S].rotation_euler = (0, 0, 0)
def czolga(n, h, qL, qR, a=None):
    clear(); R = rz(h); put('Hip', Matrix.Translation(R@V((.02*(qL-qR), .235, .135)))@R@rx(87)@REST['Hip'].to_3x3().to_4x4())
    splay('L', qL, h, .235); splay('R', qR, h, .235); PB['Spine'].rotation_euler = (radians(-12), 0, radians(5*(qR-qL))); PB['Chest'].rotation_euler = (radians(-17), 0, radians(5*(qL-qR))); PB['Neck'].rotation_euler = (radians(-18), 0, 0)
    M = MU(n)
    if a is None: trzyma(M, M-R@V((-.30, -.30, M.z-.02)), R@V((0, .7, .7)), R@V((-1, -.1, -.6)), R@V((1, -.3, -.5)))
    else: trzyma(M, rz(a)@V((0, -1, .02)), (0, 0, 1), R@V((-1, .1, -.7)), R@V((.7, .1, -1)))
HEAD = [0, -18, 0, 4, 19, 9, -15, -18, 10, 37, 69, 59, 29, 20, -21, -12, -30, -30, -43, -66, -67, 0]
LEGS = [(0, .8), (0, .9), (.4, .8), (.8, .5), (1, 0), (.9, .2), (.5, .7), (0, .8), (.1, .8), (.7, .7), (1, .2), (1, .3), (.3, .9), (0, 1), (0, .8), (.3, .9), (.8, .6), (.9, 0), (.9, .2), (.7, .1), (.1, 0), (0, .8)]
def na_plecach():       # karabin przewieszony; z plecakiem wisi przy jego prawym boku, jak u Amerykanow w oryginale
    C = pose('Chest')@REST['Chest'].inverted(); M, B, up = ((-.215, .165, 1.63), (-.255, .19, .78), (0, -1, 0)) if PLECAK else ((.20, .185, 1.72), (-.19, .200, .93), (.8, .25, -.4)); M, B = C@V(M), C@V(B); bron(M, M-B, C.to_3x3()@V(up))
def gest(k):       # 81-85: wolne rece
    clear(); legs_stand(); sh = lambda S: base('UpperArm.'+S).translation; L = lambda S, v, p: limb('UpperArm.'+S, 'LowerArm.'+S, V(v), p)
    if k == 0: torso(2, -8); arm_free('L', -.15, .45); arm_free('R', .10, .55)
    elif k in (1, 2):
        torso(6, 0); z = 1.27 if k == 1 else 1.22
        for S, s in (('L', 1), ('R', -1)): L(S, (s*.085, -.44, z), (s, .3, -.8)); hand(S, V((-s*.35, -1, .05)), V((0, .05, 1)))
    elif k == 3: torso(-2, 6); L('R', sh('R')+V((-.10, -.20, .42)), (-1, .1, -.5)); hand('R', V((0, -.25, 1)), V((.3, .9, .25))); L('L', sh('L')+V((.10, -.42, .03)), (1, .3, -.8)); hand('L', V((.05, -1, .25)), V((0, .25, 1)))
    else:
        torso(-1, -6)
        for S, s in (('L', 1), ('R', -1)): L(S, (s*.185, -.045, 1.06), (s, .55, -.1)); hand(S, V((-s*.6, -.8, -.2)), V((0, -.2, 1)))
    P(bron=0); na_plecach()
# ---- pozy dopasowane do oryginalnych klatek (dopasuj.py); bez pliku zostaja pozy policzone wyzej ----
_pl = os.path.join(HERE, 'pozy', '%s-%s.json' % (NAC, PLEC)); POZY = json.load(open(_pl)) if os.path.exists(_pl) and not globals().get('NOFIT') else {}
def popraw(n):
    for b, (l, r) in POZY.get(str(n), {}).items(): PB[b].location = l; PB[b].rotation_euler = r
    if 81 <= n < 86 and (globals().get('BEZ') or globals().get('SAPER') and NAC != 'u'): na_plecach()      # karabin obok plecaka, nie w nim
# ============ zestaw glowny: klatka gry n -> klatka akcji n+1 ============
act('Gra_86')
def frame(n):
    if n == 6: stoi(n, .16)
    elif n < 8 or n == 49: stoi(n)
    elif n < 25: idzie(n, n-8)
    elif n < 32: clear(); legs_stand(); celuje(n, (FAN+(5,))[n-25])
    elif n < 49: idzie(n, n-32, True)
    elif n == 50:       # przysiad przed polozeniem sie: lewe kolano w dol, lewa reka szuka ziemi
        clear(); PB['Hip'].location = (0, .58-HIP.z, -.21); PB['Hip'].rotation_euler.x = radians(14); legw('R', -.12, -.13, .095); legw('L', .11, .57, .135, 48, toe=-46); torso(30, -5); PB['Neck'].rotation_euler.x = radians(-28)
        M = MU(n); bron(M, M-V((-.24, -.02, .92))); prawa(); c = base('UpperArm.L').translation; limb('UpperArm.L', 'LowerArm.L', c+V((.10, -.24, -.40)), (1, .4, -.2)); hand('L', (.1, -.5, -.8), (0, -.8, .5))
    elif n == 51:       # opad na lewa reke
        clear(); put('Hip', Matrix.Translation(V((0, .30, .485)))@rx(41)@REST['Hip'].to_3x3().to_4x4()); limb('UpperLeg.R', 'LowerLeg.R', V((-.11, .60, .11)), (0, -1, -.8)); foot('R', 60, 0, -45); limb('UpperLeg.L', 'LowerLeg.L', V((.13, .98, .20)), (0, -.3, -1)); foot('L', 70, 0, -40)
        torso(16, -8); PB['Neck'].rotation_euler.x = radians(-35); limb('UpperArm.L', 'LowerArm.L', V((.24, -.36, .13)), (1, .5, 0)); hand('L', (0, -.8, -.45), (0, -.45, .8)); M = MU(n); bron(M, M-V((-.26, -.12, .60))); prawa()
    elif n < 74: k = n-52; czolga(n, HEAD[k], *LEGS[k])
    elif n == 74: czolga(n, -23, 0, .6, a=-12)
    elif n < 81: kleczy(n, FAN[n-75])
    else: gest(n-81)
CYW = str(globals().get('KLASA', '')).endswith('cyw'); TECZKA = globals().get('BRON') == 'teczka'
def cywil(n, f=None):       # cywil nie trzyma broni: rece luzno wzdluz ciala, w chodzie wahaja sie przeciwnie do nog
    if n < 81: P(bron=0)
    if n > 49: return
    stoi_ = n < 8 or n == 49 or 25 <= n < 32; f = f if f is not None else (n-8 if n < 25 else n-32) % 16; c = 0 if stoi_ else cos(2*pi*f/16+pi/2); y = (FAN+(5,))[n-25] if 25 <= n < 32 else 0
    torso(1 if stoi_ else 3, y*.8-5*c); PB['Neck'].rotation_euler = (0, radians(4*c), 0)
    for S, s in (('L', 1), ('R', -1)):
        k = .35 if TECZKA and S == 'R' else 1; PB['Shoulder.'+S].rotation_euler = (0, 0, 0); PB['UpperArm.'+S].rotation_euler = (.05+s*.42*c*k, 0, s*radians(4)); PB['LowerArm.'+S].rotation_euler = (-(.14 if stoi_ else .34-.18*s*c)*(k if k < 1 else 1), 0, 0); PB['Hand.'+S].rotation_euler = (0, 0, 0)
for n in range(86):
    frame(n); popraw(n)
    if CYW: cywil(n)
    key(n+1)
# ============ upadek ============
act('Upadek_12')
SPADA = [None, None, ((.50, -.42, .88), (.88, -.35, -.10)), ((.46, -.46, .72), (.90, -.30, -.05)), ((.44, -.52, .50), (.92, -.25, -.05)), ((.42, -.60, .24), (.95, -.2, -.05))]
def fall(n):
    clear(); H = lambda x, y, z, p, yaw=0, roll=0: put('Hip', Matrix.Translation(V((x, y, z)))@rz(yaw)@rx(p)@Matrix.Rotation(radians(roll), 4, 'Z')@REST['Hip'].to_3x3().to_4x4())
    if n == 0: stoi(0); P(glowa=1); return
    if n < 4:
        z, y, p = ((.955, .0, -3), (.93, .02, -9), (.80, -.05, -10))[n-1]; H(0, y, z, p); fp = lambda S, x, yy: legw(S, x, yy, .095, 0)
        fp('L', .11, .02); fp('R', -.11, -.05); torso((-5, -12, -8)[n-1], (4, 8, 12)[n-1]); PB['Neck'].rotation_euler.x = radians((0, -8, 6)[n-1])
        up = (.1, .45, .75)[n-1]; c = base('UpperArm.L').translation; limb('UpperArm.L', 'LowerArm.L', c+V((.16, -.20-.12*up, -.34+.42*up)), (1, .3, -.6)); hand('L', (.2, -.6, .3))
        c = base('UpperArm.R').translation; limb('UpperArm.R', 'LowerArm.R', c+V((-.12, -.24-.12*up, -.34+.5*up)), (-1, .3, -.5)); hand('R', V((-.1, -.7, -.3+.9*up)), V((0, -.5, .6)))
    elif n in (4, 5):
        z, y, p = ((.64, -.12, 2), (.49, -.32, 24))[n-4]; H(0, y, z, p)
        for S, x in (('L', .12), ('R', -.12)): legw(S, x, .07+.02*(x > 0), .11 if n == 4 else .12, 25 if n == 4 else 60, toe=-24 if n == 4 else -45)
        torso((8, 22)[n-4], 6); PB['Neck'].rotation_euler.x = radians((14, 18)[n-4]); sh = lambda S: base('UpperArm.'+S).translation
        limb('UpperArm.L', 'LowerArm.L', sh('L')+V((.10, -.36, (.02, -.12)[n-4])), (1, .3, -.6)); hand('L', (0, -1, .1)); limb('UpperArm.R', 'LowerArm.R', sh('R')+V((-.13, -.33, (-.02, -.18)[n-4])), (-1, .3, -.6)); hand('R', (-.2, -1, 0))
    elif n == 6:
        H(0, -.52, .40, 60); limb('UpperLeg.L', 'LowerLeg.L', V((.12, .06, .12)), (0, -.6, -1)); limb('UpperLeg.R', 'LowerLeg.R', V((-.12, .02, .12)), (0, -.6, -1)); foot('L', 70, 0, -45); foot('R', 70, 0, -45)
        torso(14, 0); PB['Neck'].rotation_euler.x = radians(-10); limb('UpperArm.L', 'LowerArm.L', V((.26, -1.18, .12)), (1, .3, .3)); hand('L', (.1, -.9, -.2), (0, -.2, .9)); limb('UpperArm.R', 'LowerArm.R', V((-.26, -1.10, .12)), (-1, .3, .3)); hand('R', (-.1, -.9, -.2), (0, -.2, .9))
    else:
        k = n-7; r = (0, 0, 0, 6, 10)[k]; hy = (-.70, -.72, -.73, -.76, -.78)[k]; H(0, hy, .135, (86, 88, 89, 90, 90)[k], 0, r)
        splay('L', (.10, .10, .12, .22, .30)[k], 0, hy); splay('R', (.30, .28, .26, .16, .08)[k], 0, hy); PB['Spine'].rotation_euler.x = radians((-8, -3, 0, 2, 3)[k]); PB['Chest'].rotation_euler.x = radians((-10, -5, -1, 0, 0)[k]); PB['Neck'].rotation_euler = (radians((-8, -2, 4, 5, 6)[k]), radians((10, 20, 30, 40, 48)[k]), 0)
        y = (-1.30, -1.28, -1.24, -1.12, -1.02)[k]; limb('UpperArm.L', 'LowerArm.L', V((.36, y, .06)), (1, .2, .1)); hand('L', (.3, -.9, 0), (-.9, -.3, .2)); limb('UpperArm.R', 'LowerArm.R', V((-.38, -1.02+.05*k, .06)), (-1, .1, .1)); hand('R', (-.4, -.8, 0), (.8, -.4, .2))
    P(glowa=1, bron=1 if n < 2 else 0)
    if n == 1: M = MU(0); trzyma(M, M-KOLBA)
    elif n < 6: bron(*SPADA[n])
    else: bron((.40, -.70, .045), (1, -.12, 0), (0, 1, .12))
for n in range(12):
    fall(n); popraw(86+n)
    if CYW: P(bron=0)
    key(n+1)
# ============ sam chod do ogladania w petli ============
act('Chod_16')
for f in range(17): idzie(8+f, f); popraw(8+f % 16); cywil(8+f % 16, f) if CYW else None; key(f+1)
AO.animation_data.action = bpy.data.actions['Gra_86']; SC.frame_start, SC.frame_end = 1, 86; SC.render.fps = 16; SC.frame_set(1)
