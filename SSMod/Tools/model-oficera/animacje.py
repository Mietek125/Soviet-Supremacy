"""Wszystkie pozy oficera z pistoletem. Zalezy tylko od szkieletu, wiec dziala tez na recznie poprawionym modelu:
blender.exe -b moj_model.blend --python animacje.py -- zapisz nowy_plik.blend"""
import bpy, sys
from math import sin, cos, pi, radians, sqrt, atan2, acos
from mathutils import Vector as V, Matrix, Euler
AO = bpy.data.objects['Oficer_Szkielet']; PB = AO.pose.bones; SC = bpy.context.scene; RB = AO.data.bones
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
    P(bron=1, glowa=0, lezy=0, sf=0, sb=0)
KEYB = [b for b in PB.keys() if not b.startswith('Skirt') and b != 'Root']
def key(f):
    for b in KEYB: PB[b].keyframe_insert('rotation_euler', frame=f)
    for b in ('Hip', 'Bron'): PB[b].keyframe_insert('location', frame=f)
    for p in ('bron', 'glowa', 'lezy', 'sf', 'sb'): AO.keyframe_insert('["%s"]' % p, frame=f)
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
def body(): return pose('Chest')
def arm_free(S, w=.04, el=.22): PB['UpperArm.'+S].rotation_euler = (w, 0, (1 if S == 'L' else -1)*radians(3)); PB['LowerArm.'+S].rotation_euler = (-el, 0, 0)
def ready(dy=0., yaw=0.):       # pistolet opuszczony, gotowy
    R = rz(yaw); sh = base('UpperArm.R').translation; limb('UpperArm.R', 'LowerArm.R', sh+R@V((-.035, -.235+dy, -.375+abs(dy)*.25)), (-.55, 1, -.1)); hand('R', R@V((.22, -.88, -.42)), R@V((0, -.42, .9)))
def aim(a, dz=-.015, reach=.505, pitch=0.):       # wyprostowana prawa reka, a = kat celowania od kierunku postaci
    d = rz(a)@V((0, -cos(radians(pitch)), sin(radians(pitch)))); sh = base('UpperArm.R').translation; t = sh+d*reach+V((0, 0, dz))+rz(a)@V((.055, 0, 0)); limb('UpperArm.R', 'LowerArm.R', t, (-.5, .1, -1)); hand('R', d)
def act(n): a = bpy.data.actions.get(n) or bpy.data.actions.new(n); bpy.data.actions.remove(a); a = bpy.data.actions.new(n); a.use_fake_user = True; AO.animation_data_create(); AO.animation_data.action = a
FAN = (25, 15, 5, -5, -15, -25)
def stand(yaw=0., rback=0.):
    clear(); legs_stand(rback); torso(1, yaw); PB['Neck'].rotation_euler = (0, radians(-yaw*.2), 0); arm_free('L', .04+yaw*.004, .22); ready(yaw=yaw*.8)
def aim_top(a): torso(2, 22+a*.75); PB['Neck'].rotation_euler = (0, radians(-22-a*.4), 0); arm_free('L', .30, .55); aim(a)
def walk(f, ap=None):
    clear(); c = legs_walk(f % 16); PB['Hip'].rotation_euler.y = radians(4)*c
    if ap is None: torso(3, -7*c); PB['Neck'].rotation_euler = (radians(-3), radians(3)*c, 0); arm_free('L', -.36*c, .42-.10*c); ready(dy=-.05*c)
    else: aim_top(ap+3*c); torso(3, 22+ap*.75+2*c); aim(ap+3*c); PB['UpperArm.L'].rotation_euler.x = .18-.20*c
def kneel(a):       # prawe kolano na ziemi, lewa stopa z przodu; punkt glowy 0.96 m
    clear(); PB['Hip'].location = (0, .465-HIP.z, -.20); PB['Hip'].rotation_euler.x = radians(8)
    legw('L', .12, -.22, .095); limb('UpperLeg.R', 'LowerLeg.R', V((-.115, .62, .115)), (0, -1, -.6)); foot('R', 62, 0, -50)
    torso(38, 16+a*.8); PB['Neck'].rotation_euler = (radians(-24), radians(-12), 0); aim(a, dz=.03, reach=.50); limb('UpperArm.L', 'LowerArm.L', V((.15, -.18, .60)), (1, .4, -.4)); hand('L', (-.3, -.8, -.3)); P(sb=.09)
def splay(S, q, h, hy, bx=0.):       # lezac: q=0 noga prosta, q=1 kolano podciagniete w bok; kostka i kolano leza na ziemi
    s = 1 if S == 'L' else -1; R = rz(h); limb('UpperLeg.'+S, 'LowerLeg.'+S, R@V((bx+s*(.095+.13*q), hy+.85-.29*q, .070)), R@V((s, -.25, -.12)))
    d = R@V((s*(.25+.5*q), 1, -.12)); orient('Foot.'+S, d, R@V((-1, s*.4, 0))); PB['Toe.'+S].rotation_euler = (0, 0, 0)
def prone(h, qL, qR, reach=0., a=None, roll=0.):
    clear(); P(lezy=1, sf=.10, sb=-.24+.17*max(qL, qR)); R = rz(h)
    put('Hip', Matrix.Translation(R@V((.02*(qL-qR), .235, .135)))@R@rx(87)@Matrix.Rotation(radians(roll), 4, 'Z')@REST['Hip'].to_3x3().to_4x4())
    splay('L', qL, h, .235); splay('R', qR, h, .235); PB['Spine'].rotation_euler = (radians(-10), 0, radians(5*(qR-qL))); PB['Chest'].rotation_euler = (radians(-15), radians(-4*reach), radians(5*(qL-qR))); PB['Neck'].rotation_euler = (radians(-22), 0, 0)
    ad = R@V((.10, -1, .0)) if a is None else rz(a)@V((0, -1, .02))
    limb('UpperArm.R', 'LowerArm.R', R@V((-.17, -.56-.06*reach, .085 if a is None else .17)), R@V((-1, .2, -.5))); hand('R', ad)
    limb('UpperArm.L', 'LowerArm.L', R@V((.13, -.47+.09*reach, .055)), R@V((1, .1, -.3))); hand('L', R@V((-.55, -.8, -.05)), R@V((-.6, .3, .5)))
HEAD = [0, -18, 0, 4, 19, 9, -15, -18, 10, 37, 69, 59, 29, 20, -21, -12, -30, -30, -43, -66, -67, 0]
LEGS = [(0, .8), (0, .9), (.4, .8), (.8, .5), (1, 0), (.9, .2), (.5, .7), (0, .8), (.1, .8), (.7, .7), (1, .2), (1, .3), (.3, .9), (0, 1), (0, .8), (.3, .9), (.8, .6), (.9, 0), (.9, .2), (.7, .1), (.1, 0), (0, .8)]
def gesture(k):       # 81-85: pistolet w kaburze, wolne rece
    clear(); P(bron=0); legs_stand(); sh = lambda S: base('UpperArm.'+S).translation
    if k == 0: torso(2, -6); arm_free('L', -.12, .45); arm_free('R', -.12, .45)
    elif k in (1, 2):
        torso(7, 0); g = .30 if k == 1 else .24
        for S, s in (('L', 1), ('R', -1)): limb('UpperArm.'+S, 'LowerArm.'+S, V((s*.09, -g-.06, 1.22+.03*(k == 1))), (s, .3, -.8)); hand(S, V((-s*.55, -.8, .1)), V((0, .1, 1)))
    elif k == 3: torso(-2, 14); arm_free('L', -.05, .5); limb('UpperArm.R', 'LowerArm.R', sh('R')+V((-.03, -.36, .36)), (-1, .2, -.6)); hand('R', V((0, -.62, .78)), V((0, .78, .62)))
    else: torso(-1, -22); PB['Neck'].rotation_euler = (0, radians(8), 0); arm_free('L', .22, .50); arm_free('R', .25, .60)
# ============ zestaw glowny: klatka gry n -> klatka akcji n+1 ============
act('Gra_86')
def frame(n):
    if n == 6: stand(-30, .16)
    elif n < 8: stand((0, 14, 25, -8, -18, 0, 0, 0)[n])
    elif n < 25: walk(n-8)
    elif n < 32: clear(); legs_stand(); aim_top((FAN+(0,))[n-25])
    elif n < 49: walk(n-32, 0)
    elif n == 49: stand(-5)
    elif n == 50:       # przysiad przed polozeniem sie
        clear(); PB['Hip'].location = (0, .60-HIP.z, -.21); PB['Hip'].rotation_euler.x = radians(14); legw('L', .12, -.11, .095); legw('R', -.11, .57, .135, 48, toe=-46); torso(30, 5); PB['Neck'].rotation_euler.x = radians(-28); arm_free('L', -.5, .7); ready(dy=-.05)
    elif n == 51:       # opad na lewa reke
        clear(); put('Hip', Matrix.Translation(V((0, .30, .485)))@rx(41)@REST['Hip'].to_3x3().to_4x4()); limb('UpperLeg.R', 'LowerLeg.R', V((-.11, .60, .11)), (0, -1, -.8)); foot('R', 60, 0, -45); limb('UpperLeg.L', 'LowerLeg.L', V((.13, .98, .20)), (0, -.3, -1)); foot('L', 70, 0, -40)
        torso(16, -8); PB['Neck'].rotation_euler.x = radians(-35); limb('UpperArm.L', 'LowerArm.L', V((.20, -.30, .13)), (1, .5, 0)); hand('L', (0, -.8, -.45), (0, -.45, .8)); limb('UpperArm.R', 'LowerArm.R', V((-.20, -.42, .42)), (-1, .5, -.3)); hand('R', (.1, -1, -.25)); P(sb=.10, sf=-.05)
    elif n < 74: k = n-52; prone(HEAD[k], *LEGS[k], reach=LEGS[k][0]-LEGS[k][1])
    elif n == 74: prone(-23, 0, .6, reach=1, a=-12)
    elif n < 81: kneel(FAN[n-75])
    else: gesture(n-81)
for n in range(86): frame(n); key(n+1)
# ============ upadek ============
act('Upadek_12')
def pist(x, y, a): put('Bron', Matrix.Translation(V((x, y, .035)))@rz(a)@Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0))).to_4x4()@Matrix.Rotation(pi/2, 4, 'X')@Matrix.Rotation(pi/2, 4, 'Y'))
def fall(n):
    clear(); H = lambda x, y, z, p, yaw=0, roll=0: put('Hip', Matrix.Translation(V((x, y, z)))@rz(yaw)@rx(p)@Matrix.Rotation(radians(roll), 4, 'Z')@REST['Hip'].to_3x3().to_4x4())
    if n == 0: stand()
    elif n < 4:
        z, y, p = ((.955, .0, -3), (.93, .02, -9), (.80, -.05, -10))[n-1]; H(0, y, z, p); fp = lambda S, x, yy: legw(S, x, yy, .095, 0)
        fp('L', .11, .02); fp('R', -.11, -.05); torso((-5, -12, -8)[n-1], (4, 8, 12)[n-1]); PB['Neck'].rotation_euler.x = radians((0, -8, 6)[n-1])
        up = (.1, .45, .75)[n-1]; c = base('UpperArm.L').translation; limb('UpperArm.L', 'LowerArm.L', c+V((.16, -.20-.12*up, -.34+.42*up)), (1, .3, -.6)); hand('L', (.2, -.6, .3))
        c = base('UpperArm.R').translation; limb('UpperArm.R', 'LowerArm.R', c+V((-.12, -.24-.12*up, -.34+.5*up)), (-1, .3, -.5)); hand('R', V((-.1, -.7, -.3+.9*up)), V((0, -.5, .6)))
    elif n in (4, 5):
        z, y, p = ((.64, -.12, 2), (.49, -.32, 24))[n-4]; H(0, y, z, p)
        for S, x in (('L', .12), ('R', -.12)): legw(S, x, .07+.02*(x > 0), .11 if n == 4 else .12, 25 if n == 4 else 60, toe=-24 if n == 4 else -45)
        torso((8, 22)[n-4], 6); PB['Neck'].rotation_euler.x = radians((14, 18)[n-4]); sh = lambda S: base('UpperArm.'+S).translation
        limb('UpperArm.L', 'LowerArm.L', sh('L')+V((.10, -.36, (.02, -.12)[n-4])), (1, .3, -.6)); hand('L', (0, -1, .1)); limb('UpperArm.R', 'LowerArm.R', sh('R')+V((-.13, -.33, (-.02, -.18)[n-4])), (-1, .3, -.6)); hand('R', (-.2, -1, 0))
        pist(-.33, (-.42, -.50)[n-4], 25) if n == 5 else None
    elif n == 6:
        H(0, -.52, .40, 60); limb('UpperLeg.L', 'LowerLeg.L', V((.12, .06, .12)), (0, -.6, -1)); limb('UpperLeg.R', 'LowerLeg.R', V((-.12, .02, .12)), (0, -.6, -1)); foot('L', 70, 0, -45); foot('R', 70, 0, -45)
        torso(14, 0); PB['Neck'].rotation_euler.x = radians(-10); limb('UpperArm.L', 'LowerArm.L', V((.26, -1.18, .12)), (1, .3, .3)); hand('L', (.1, -.9, -.2), (0, -.2, .9)); limb('UpperArm.R', 'LowerArm.R', V((-.26, -1.10, .12)), (-1, .3, .3)); hand('R', (-.1, -.9, -.2), (0, -.2, .9)); pist(-.40, -.62, 40)
    else:
        k = n-7; P(lezy=1, sf=.10, sb=-.26); r = (0, 0, 0, 6, 10)[k]; hy = (-.70, -.72, -.73, -.76, -.78)[k]; H(0, hy, .135, (86, 88, 89, 90, 90)[k], 0, r)
        splay('L', (.10, .10, .12, .22, .30)[k], 0, hy); splay('R', (.30, .28, .26, .16, .08)[k], 0, hy); PB['Spine'].rotation_euler.x = radians((-8, -3, 0, 2, 3)[k]); PB['Chest'].rotation_euler.x = radians((-10, -5, -1, 0, 0)[k]); PB['Neck'].rotation_euler = (radians((-8, -2, 4, 5, 6)[k]), radians((10, 20, 30, 40, 48)[k]), 0)
        y = (-1.30, -1.28, -1.24, -1.12, -1.02)[k]; limb('UpperArm.L', 'LowerArm.L', V((.36, y, .06)), (1, .2, .1)); hand('L', (.3, -.9, 0), (-.9, -.3, .2)); limb('UpperArm.R', 'LowerArm.R', V((-.38, -1.02+.05*k, .06)), (-1, .1, .1)); hand('R', (-.4, -.8, 0), (.8, -.4, .2)); pist(-.42, -.66, 40)
    P(glowa=1)
if 'upadek_obrot' in SC:       # oficerka pada na plecy
    import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() and str(__file__).endswith('animacje.py') else HERE, 'upadek_kobieta.py'), encoding='utf8').read(), 'upadek_kobieta.py', 'exec'))
for n in range(12): fall(n); key(n+1)
# ============ sam chod do ogladania w petli ============
act('Chod_16')
for f in range(17): walk(f); key(f+1)
AO.animation_data.action = bpy.data.actions['Gra_86']; SC.frame_start, SC.frame_end = 1, 86; SC.render.fps = 16; SC.frame_set(1)
if '--' in sys.argv and 'zapisz' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1], compress=True)
