"""Porownanie glebi i punktow wylotu: wersje _small wzgledem duzych, oryginaly i nowa bron"""
from ow_sprites import *
import os
def g(p):
    F=read_gmz(p+'.gmz')[:36:4]; o=[decode(f) for f in F]; return F,np.mean([d.max() for i,d in o]),np.mean([d[i>0].mean() for i,d in o])
for A,B,N in (('wzor/Vehicles/','wzor/Vehicles_small/',('w-u-heavy','w-u-rocket','w-u-double','w-u-srock','w-r-rocket','w-r-gun')),('../../../../Vehicles/','../../../../Vehicles_small/',('w-u-longrocket',))):
    for n in N:
        if not os.path.exists(B+n+'.gmz'): print('brak',n); continue
        a,am,as_=g(A+n); b,bm,bs=g(B+n); print(n,'glebia max x%.2f sr x%.2f'%(bm/am,bs/as_),'szer x%.2f'%(sum(f[1] for f in b)/sum(f[1] for f in a)),a[1][0][2:8],b[1][0][2:8])
