"""Punkty glowy i wylotu lufy z oryginalow przeliczone na metry w ukladzie postaci (patrzy w -Y, lewa = +X); srednia z 6 kierunkow."""
import sys, os, json; HE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HE)
from ow_sprites import *
from math import *
PX = 39.3; E = asin(18/(28*sqrt(3)/2)); A = [radians(a+90) for a in (60, 0, -60, -120, 180, 120)]
def loc(d, x, y, g):
    z = g/PX/.5585; X = x/PX; Y = (-y/PX-z*cos(E))/sin(E); c, s = cos(-A[d]), sin(-A[d]); return (X*c-Y*s, X*s+Y*c, z)
out = {}
for n in ('r-m', 'u-m', 'a-m', 'r-f', 'u-f', 'a-f'):
    F = read_gmz(HE+'/../../../../People/%s-sol.gmz' % n); H = np.array([[loc(d, *F[d*86+i][0][2:5]) for d in range(6)] for i in range(86)]); M = np.array([[loc(d, *F[d*86+i][0][5:8]) for d in range(6)] for i in range(86)])
    out[n] = dict(glowa=np.median(H, 1).round(3).tolist(), wylot=np.median(M, 1).round(3).tolist())
    if n in ('r-m', 'u-m', 'r-f'):
        print(n)
        for i in range(86): print(i, 'gl', np.median(H, 1)[i].round(2), H[i].std(0).round(2), 'wyl', np.median(M, 1)[i].round(2), M[i].std(0).round(2), F[3*86+i][0][5:])
json.dump(out, open(HE+'/wzor/punkty.json', 'w'))
