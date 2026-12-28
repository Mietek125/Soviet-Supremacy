"""Chmury punktow 3D z klatek gry: glebia piksela to wysokosc, wiec 6 kierunkow sklada sie w jedna bryle w ukladzie postaci (patrzy w -Y, lewa = +X)."""
import sys, os, math, numpy as np
from pakuj import rd, decode, read_p16, SIDE, SKIN, HAIR, HE, WL
PX = 39.3; sE = 18/(28*math.sqrt(3)/2); cE = math.sqrt(1-sE*sE); KZ = PX*.5585; ANG = [math.radians(a+90) for a in (60, 0, -60, -120, 180, 120)]
def chmura(sciezka, i, per=12, kier=range(6)):
    F = rd(sciezka+'.gmz', b'Z'); pal = read_p16(sciezka+'.p16', {0: SIDE, 1: SKIN, **({WL: HAIR} if per == 12 else {})}); P, C, I, D = [], [], [], []
    for d in kier:
        f = F[d*per+i]; ix, dp = decode(f); y, x = np.nonzero(ix); X = (x+f[0][0]+.5)/PX; Y = -(y+f[0][1]+.5)/PX; z = dp[y, x]/KZ; Yr = (Y-z*cE)/sE; a = ANG[d]; c, s = math.cos(a), math.sin(a)
        P.append(np.stack([X*c+Yr*s, -X*s+Yr*c, z], 1)); C.append(pal[ix[y, x]]); I.append(ix[y, x]); D.append(np.full(len(x), d))
    return np.concatenate(P), np.concatenate(C), np.concatenate(I), np.concatenate(D)
