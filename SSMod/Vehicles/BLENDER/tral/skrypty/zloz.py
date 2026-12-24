"""Sklada pojazd z warstw .gmz (z testem glebi), zeby obejrzec oryginal i nowy model."""
import numpy as np
from ow_sprites import *
SR=(190,30,30)
def wcz(b): return read_gmz(b+'.gmz'), read_p16(b+'.p16',{0:SR})
def rys(warstwy, W=240,H=220,AX=120,AY=120,tlo=(96,104,72)):
    """warstwy: [(klatki,paleta,nr,(x,y,z))]"""
    im=np.zeros((H,W,3),np.uint8); im[:]=tlo; Z=np.full((H,W),-999)
    for F,P,n,(ox,oy,oz) in warstwy:
        f=F[n]; i,d=decode(f); h,w=i.shape
        if not h: continue
        x=AX+ox+f[0][0]; y=AY+oy+f[0][1]; Zs=Z[y:y+h,x:x+w]; m=(i>0)&(d.astype(int)+oz>=Zs)
        im[y:y+h,x:x+w][m]=P[i[m]]; Zs[m]=(d.astype(int)+oz)[m]
    return im
