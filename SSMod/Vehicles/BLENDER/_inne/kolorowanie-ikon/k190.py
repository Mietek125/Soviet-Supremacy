import numpy as np
W=dict(np.load('maski2_przed190.npz'));q=W['190'];q[22:29,12:27]=1
for x in(14,18,22):q[22,x+1]=0;q[23:29,x:x+3]=0
np.savez('maski2.npz',**W)
B="'D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Vehicles/BLENDER/_inne/kolorowanie-ikon/kopie/2026-12-24_przed_dorysowaniem_rus/buttons.png'"
s=open('r10.py').read();assert s.count("rpng(D+'buttons.png')")==1;open('r10b.py','w').write(s.replace("rpng(D+'buttons.png')","rpng("+B+")"))
a=open('q6.py').read().replace("open('r10.py')","open('r10b.py')").replace("'q5.png'","'q7.png'");open('q7.py','w').write(a)
a=open('w2.py').read().replace("open('r10.py')","open('r10b.py')").replace("'w2.png'","'w3.png'").replace("'w1.png'","'w1b.png'");open('w3.py','w').write(a)
