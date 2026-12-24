"""dopasuj_free.py: uklad klatek 36..287 broni Free, z punktow wylotu oryginalow"""
import numpy as np, itertools, sys
from ow_sprites import *; from katy import *
B=['w-a-gun','w-a-lg','w-u-double','w-u-mg','w-u-lightgun','w-a-dmg']
D={}
for b in B:
    f=read_gmz('wzor/Vehicles/%s.gmz'%b); P=np.array([q[0][2:5] for q in f],float)
    # wylot w ukladzie broni z klatek plaskich
    A=[];y=[]
    for i in range(36):
        t=math.radians(60-10*i);c,s=math.cos(t),math.sin(t)
        A+=[[c,-s,0],[-s*KY,-c*KY,-KZ],[0,0,GLEB]]; y+=list(P[i])
    W=np.linalg.lstsq(np.array(A),np.array(y),rcond=None)[0]; D[b]=(P,W); print(b,W.round(1),len(P))
K=[(h,s,a) for h in range(0,360,60) for s in range(0,360,10) for a in PRZECHYL[1:]]
E=np.zeros((288,len(K)))
for b,(P,W) in D.items():
    Q=np.array([ekran(obrot(h,s,a)@W) for h,s,a in K]); E+=((P[:,None,:2]-Q[None,:,:2])**2).sum(2)
for i in range(36,288):
    j=np.argsort(E[i])[:2]; print(i,(i-36)//42,(i-36)%42,[(K[q],round(E[i,q]/len(B),1)) for q in j])
print('BLOKI')
for S0 in (36,):
  for b in range(7):
    o=[]
    for h in range(0,360,60):
        for a in np.arange(-24,25,1.):
            e=0
            for (P,W) in D.values():
                for j in range(36):
                    e+=np.abs(ekran(obrot(h,-10*j+0,a)@W)-P[36+36*b+j])[:2].sum()
            o.append((round(e/36/len(D),2),h,a))
    print(b,sorted(o)[:3])
