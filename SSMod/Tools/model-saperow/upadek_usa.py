# Upadek Amerykanina i Amerykanki ulozony recznie (wczytywane z animacje.py przy NACJA=u, zamiast dopasowania do sylwetki, ktore wykrecalo rece).
# M: kleka na oba kolana, karabin w prawej rece w bok, lewa podpiera, na koncu tulow na ziemi. K: kleka na prawe kolano, upuszcza karabin, pada na rece.
def _lk(T, n):       # interpolacja miedzy klatkami kluczowymi T = {klatka: (liczby)}
    k = sorted(T); a = max(q for q in k if q <= n); b = min(q for q in k if q >= n); t = 0 if a == b else (n-a)/(b-a); return [x+(y-x)*t for x, y in zip(T[a], T[b])]
def _karabin(g, u, up=(0, 0, 1)):      # karabin trzymany prawa dlonia w punkcie g, lufa w strone u
    bron((0, 0, 0), u, up); bron(V(g)-GW[0]@V((-.026, .072, -.004)), u, up)
def _bark(S): return base('UpperArm.'+S).translation
def _dlon(S, t, lokiec, d, up=(0, 0, 1)): t = V(t); t.z = max(t.z, .05); limb('UpperArm.'+S, 'LowerArm.'+S, t, lokiec); hand(S, d, up)
def _noga(S, kol, st, pitch, toe):     # kolano i kostka w podanych miejscach (kostka dokladnie, kolano w te strone)
    h = base('UpperLeg.'+S).translation; limb('UpperLeg.'+S, 'LowerLeg.'+S, V(st), V(kol)-(h+V(st))/2); foot(S, pitch, 0, toe)
#            biodro y,   z,  pochyl.; tulow pochyl., skret; szyja pochyl., skret; stopy y, z, pitch, palce
UM = {1: (.02, .93, -4,   -4,  8,  -6,  0,   .02, .10,  2,   0),
      2: (.10, .70, -10,  -6, 10, -8,  0,   .16, .13, 24, -24),
      3: (.09, .50, -6,   -2, 10,   4,  0,   .40, .11, 62, -45),
      4: (.08, .49, -3,    2, 10,  10,  0,   .42, .11, 66, -48),
      6: (.07, .49, -1,    4, 10,  14,  0,   .42, .11, 66, -48),
      7: (.03, .49, 8,     8,  6,  16,  0,   .42, .11, 66, -48),
      8: (-.07, .48, 32,  14,  2,  12,  4,   .42, .11, 66, -48),
      9: (-.18, .44, 60,  16, -2,   4, 12,   .42, .11, 68, -48),
      10: (-.27, .37, 86, 12, -5,  -4, 24,   .42, .11, 70, -50),
      11: (-.32, .33, 98, 8, -6,  -8, 32,   .42, .11, 70, -50)}
#            prawa dlon wzgledem barku;  lewa dlon wzgledem barku
UMR = {1: (-.20, -.36, -.22, .10, -.24, -.38), 2: (-.34, -.34, -.08, .20, -.20, -.40), 3: (-.42, -.32, -.02, .20, -.18, -.44), 6: (-.42, -.32, -.04, .18, -.20, -.44), 7: (-.38, -.34, -.14, .16, -.28, -.42)}
UMZ = {8: (-.36, -.62, .34, .24, -.60, .30), 9: (-.40, -.80, .07, .28, -.78, .05), 10: (-.50, -1.00, .06, .34, -.98, .05), 11: (-.50, -1.04, .06, .36, -1.00, .05)}      # dlonie w ukladzie swiata
UK = {1: (.03, .90, -3,   -4, -4,  -4,  0,   -.12, .095, 0, 0,     .14, .12, 14, -14),
      2: (.08, .80, -7,   -6, -6,  -6,  0,   -.20, .095, 0, 0,     .28, .14, 34, -34),
      3: (.09, .66, -8,   -4, -8,  -4,  0,   -.24, .095, 0, 0,     .40, .13, 54, -45),
      4: (.07, .56, -6,    0, -8,   2,  0,   -.24, .095, 0, 0,     .44, .11, 64, -48),
      6: (.04, .53, 0,     4, -6,   8,  0,   -.24, .095, 0, 0,     .44, .11, 66, -48),
      7: (.02, .51, 8,     8, -4,  12,  0,   -.22, .095, 0, 0,     .44, .11, 66, -48),
      8: (-.02, .50, 26,  14, -2,  12,  0,   .05, .16, 34, -30,    .44, .11, 66, -48),
      9: (-.05, .49, 46,  18,  0,  10,  0,   .34, .12, 62, -46,    .44, .11, 66, -48),
      10: (-.07, .48, 60, 20,  2,  10,  4,   .42, .11, 66, -48,    .44, .11, 66, -48),
      11: (-.08, .47, 66, 22,  2,  12,  6,   .42, .11, 66, -48,    .44, .11, 66, -48)}
UKR = {1: (0, 0, 0, .10, -.30, -.30), 2: (-.12, -.38, -.20, .20, -.36, -.18), 3: (-.20, -.40, -.10, .26, -.36, -.08), 4: (-.20, -.42, -.08, .24, -.40, -.06), 6: (-.16, -.42, -.14, .18, -.42, -.12), 7: (-.13, -.40, -.24, .16, -.40, -.22)}
UKZ = {8: (-.20, -.62, .26, .22, -.60, .28), 9: (-.22, -.74, .08, .24, -.72, .09), 10: (-.23, -.78, .05, .25, -.76, .05), 11: (-.24, -.80, .05, .26, -.78, .05)}
UKB = {2: (-.24, -.46, .98, -.10, -.55, .8), 3: (-.26, -.56, .86, -.05, -.45, .9), 4: (-.27, -.62, .72, .0, -.42, .9), 6: (-.28, -.68, .56, .1, -.6, .75), 7: (-.29, -.72, .40, .2, -.8, .5), 8: (-.30, -.78, .20, .35, -.9, .2), 9: (-.32, -.80, .05, .5, -.85, 0), 11: (-.32, -.80, .05, .5, -.85, 0)}      # upuszczony karabin: chwyt i kierunek lufy
def fall(n):
    if n == 0: frame(0); popraw(0); P(glowa=1); return
    clear(); KO = PLEC == 'f' if 'PLEC' in globals() else SC.get('kobieta', 0); T = _lk(UK if KO else UM, n); y, z, p, tp, ty, sp, sy = T[:7]
    put('Hip', Matrix.Translation(V((0, y, z)))@rx(p)@REST['Hip'].to_3x3().to_4x4())
    if KO:
        a, b, c, d = T[7:11]; e, f, g, h = T[11:]
        _noga('L', (.13, -.34 if n < 8 else -.10, .40 if n < 7 else .06), (.12, a, b), c, d); _noga('R', (-.12, -.30, .05), (-.12, e, f), g, h)
    else:
        a, b, c, d = T[7:]
        for S, s in (('L', 1), ('R', -1)): _noga(S, (s*.15, -.60, .10), (s*.125, a, b), c, d)
    torso(tp, ty); PB['Neck'].rotation_euler = (radians(sp), radians(sy), 0)
    P(glowa=1, bron=0 if n > (1 if KO else 8) else 1); R, Z = (UKR, UKZ) if KO else (UMR, UMZ); rel = n < 8; q = _lk(R if rel else Z, n); r, l = V(q[:3]), V(q[3:])
    if rel: r, l = r+_bark('R'), l+_bark('L')
    if KO and n == 1: M = MU(0); trzyma(M, M-KOLBA); _dlon('L', l, (.8, .4, -.7), (.1, -1, .1)); return
    lz = n >= 9; dl = (.15, -1, 0) if lz else (.2, -.8, -.45); dp = (-.15, -1, 0) if lz else (-.2, -.9, .1)
    if KO: _karabin(_lk(UKB, n)[:3], _lk(UKB, n)[3:], (0, 0, 1) if n < 9 else (-1, -.3, .15)); _dlon('R', r, (-1, .5, -.4), dp, (0, 0, 1)); _dlon('L', l, (1, .5, -.4), dl, (0, 0, 1)); return
    t = _lk({1: (.10, -.8, .25), 2: (-.05, -.8, .55), 3: (-.15, -.75, .65), 6: (-.10, -.8, .55), 7: (.0, -.9, .30), 8: (.2, -1, .05), 9: (.30, -1, 0), 11: (.30, -1, 0)}, n); g = V(r)
    if n >= 9: g = V((r.x-.04, r.y-.02, .05))
    _karabin(g, t, (0, 0, 1) if n < 9 else (-1, -.3, .15))
    if n < 9: prawa((-.6, .5, -.6))
    else: _dlon('R', r+V((0, 0, .02)), (-1, .3, .1), dp)
    _dlon('L', l, (1, .45, -.3) if n < 8 else (1, .3, .1), dl)
