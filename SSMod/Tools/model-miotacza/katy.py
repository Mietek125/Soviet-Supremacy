"""Uklad 216 klatek broni typu Limited: 0-35 plasko (60-10*i st.), dalej 36+30*p+5*d+o: przechyl p, kierunek kadluba d*60 st., skret o-2 (co 10 st.)"""
import numpy as np, math
KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5; GLEB = .5585
PRZECHYL = (0, -5, -10, -15, 5, 10, 15)      # stopnie, zmierzone na w-a-flame i w-a-gg (dopasuj.py)
def opis(i):      # -> kierunek kadluba, skret broni, numer przechylu (0 = plasko)
    if i < 36: return 60-10*i, 0, 0
    p, r = divmod(i-36, 30); d, o = divmod(r, 5); return 60-60*d, -10*(o-2), p+1
def obrot(h, s, a):      # Rz(h) * Ry(-a) * Rz(s): najpierw skret broni na kadlubie, potem przechyl kadluba
    h, s, a = map(math.radians, (h, s, a)); z = lambda t: np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]]); y = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]]); return z(h)@y@z(s)
def ekran(p): x, y, z = p; return np.array([x, -(y*KY+z*KZ), z*GLEB])
