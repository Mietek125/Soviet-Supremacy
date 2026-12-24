from v1 import *
import sys
src=open('src.png','rb').read();print('typ png (bity,kolor):',src[24],src[25])
a=rpng('src.png').copy();b=rpng('zlozone.png');old=a.copy()
al=lambda q:q[...,3]>128
for i in(213,214,215,216,205,180):
    x,y=al(cell(a,i)[:,41:82]),al(cell(b,i)[:,41:82]);best=max((( np.roll(x,(dy,dx),(0,1))&y).sum()/max(x.sum(),1),dy,dx) for dy in range(-3,4) for dx in range(-3,4))
    print(i,'przesuniecie png->psd',best)
ID=list(range(175,224))+[230,274,275]
for i in ID:cell(a,i)[:]=cell(b,i)
wpng('nowe_buttons.png',a);r=rpng('nowe_buttons.png');assert (r==a).all() and r.shape==old.shape
z=(old!=r).any(-1);print('zmienione',[i for i in range(340) if z[i%85*41:i%85*41+41,i//85*205:i//85*205+205].any()])
sheet('z_p.png',[r],[205,206]+list(range(213,224))+[230],2,3)
