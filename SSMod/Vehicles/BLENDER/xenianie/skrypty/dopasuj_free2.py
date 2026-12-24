import numpy as np
from dopasuj_free import D, obrot, ekran
print('BLOKI2')
for b in range(7):
    o=[]
    for t in range(0,360,20 if 0 else 30):
        for a in (-15,-10,-7.5,-5):
            e=0
            for (P,W) in D.values():
                for j in range(36): e+=np.abs(ekran(obrot(t,60-10*j-t,a)@W)-P[36+36*b+j])[:2].sum()
            o.append((round(e/36/len(D),2),t,a))
    print(b,sorted(o)[:3])
