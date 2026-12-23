"""obok.py <katalog z Vehicles*> <wynik.png>: trzy oryginalne pojazdy rosyjskie, spychacz i nowy trał w tych samych ujeciach"""
import sys; from oryg import *
T=sys.argv[1]; S=dict(W=164,H=150,AX=82,AY=84); K=(6,1,14,20,33,57); R=[np.hstack([rys(poj2(z,n),**S) for n in K]) for z in zestaw()]
for z in (zest('wzor/Vehicles/','r-heavyt','wh-r-heavtrack','n-doze-r-heavyt'),zest(T+'/Vehicles/','r-minesweep','wh-r-minesweep','n-trawl-r-minesweep')): R.append(np.hstack([rys(poj(z,n),**S) for n in K]))
write_png(sys.argv[2],upscale(np.vstack(R),2))
