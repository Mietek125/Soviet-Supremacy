"""Uklady klatek broni, zmierzone z punktow wylotu oryginalow (dopasuj_free*.py i miotacz/skrypty/dopasuj.py):
Free_gyro 36: obrot 60-10*i. Limited 216: 36 plasko + 30 na przechyl (kadlub co 60 st., skret o-2 po 10 st.).
Free 288: 36 plasko + 7 blokow po 36 obrotow; bloki 0-5: przechyl -5 st. kadluba w strone 60-60*b, blok 6: -10 st. w strone 60."""
import numpy as np, math
KY = 18/(28*3**.5/2); KZ = (1-KY*KY)**.5; GLEB = .5585; ILE = dict(Free=288, Limited=216, Free_gyro=36)
PRZECHYL = (0, -5, -10, -15, 5, 10, 15)
def opis(i, rodz='Limited'):      # -> kierunek pochylenia, skret broni wzgledem niego, przechyl w stopniach
    if i < 36: return 60-10*i, 0, 0
    if rodz == 'Free': b, j = divmod(i-36, 36); h = 60-60*b if b < 6 else 60; return h, 60-10*j-h, -5 if b < 6 else -10
    p, r = divmod(i-36, 30); d, o = divmod(r, 5); return 60-60*d, -10*(o-2), PRZECHYL[p+1]
def obrot(h, s, a):
    h, s, a = map(math.radians, (h, s, a)); z = lambda t: np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]]); y = np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]]); return z(h)@y@z(s)
def ekran(p): x, y, z = p; return np.array([x, -(y*KY+z*KZ), z*GLEB])
