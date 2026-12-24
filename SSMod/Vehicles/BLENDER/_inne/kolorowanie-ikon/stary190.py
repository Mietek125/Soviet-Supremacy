# 190: rysunek Mietka 1:1, wieza z podstawa 2 px wyzej, dopelniony prawy dolny bok kadluba
import numpy as np
def zbuduj(g):
    yy,xx=np.mgrid[:41,:41];L=np.zeros((41,41))
    poc=(yy>=5)&(yy<=15)&(xx>=8)&(xx<=18)&(g>50)
    w=(yy>=14)&(yy<=33)&(xx>=8)&(xx<=35)&(g>50)&~poc&~((yy<16)&(xx<32))&~((yy<20)&(xx>19)&(xx<28))
    lin=(yy==36)&(xx>=14)&(xx<=28)&(g>80)
    T=np.where(w|lin,g,0.)
    for y,p in((29,35),(30,35),(31,35),(32,35),(33,34)):      # uciety bok: przedluzony do pionu
        z=T[y,29:p];z[z<=60]=102;T[y,p]=60;T[y,p+1:]=0
    for x in(15,19,23):T[24,x+1]=0;T[25:30,x:x+3]=0        # komory dokladnie jak w jego czerwonych stanach
    for x in(15,17,19,21,23,25):T[24,x]=max(T[24,x],75)
    L=np.roll(np.where(poc,g,np.roll(T,-2,0)),-1,1)          # 1 px w lewo, jak jego czerwone stany
    L[np.hypot(yy-20,xx-20)>17.5]=0;return L
