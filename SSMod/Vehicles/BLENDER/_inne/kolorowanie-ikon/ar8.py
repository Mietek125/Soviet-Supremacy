from v1 import *
import sys
G=sys.argv[1];U=rpng(G+'/Amer/Buttons_Small.png');A=rpng(G+'/Arab/Buttons_Small.png');c=lambda s,i:s[i*28:i*28+28]
r=[]
for i in(181,182,190,196,199,200,202,208,212):
    q=c(A,i).astype(float);m=(q[...,3]>230)&(q[...,:3].max(-1)>40);y,x=np.nonzero(m);r.append(np.c_[y,q[m][:,:3]])
r=np.vstack(r);fit=[np.polyfit(r[:,0],r[:,k],1) for k in(1,2,3)];kol=np.array([np.polyval(f,np.arange(28)) for f in fit]).T
kol=kol*np.array([1.32,1.3,1.25]);print('Q kolor gora/dol',kol[[2,25]].round().tolist())
q=c(A,200);k=q[(q[...,3]>200)&(q[...,:3].max(-1)<=30)];print('Q kontur',np.median(k,0))
ob=np.median(k,0) if len(k) else np.array([0,0,0,255.]);B=A.copy();N=[215,217,218,219,220,221,222,223,230]
for i in N:
    u=c(U,i).astype(float);m=u[...,3]>128;l=u[...,:3].max(-1);s=np.clip(l/np.median(l[m]),.72,1.22);
    if i in(221,222,223):                                   # kreski I, II, III z wyrazna przerwa
        m[:11,19:]=0
        for x in{221:(24,),222:(22,25),223:(20,23,26)}[i]:m[1:8,x:x+(2 if i<223 else 1)]=1;s[1:8,x:x+2]=1.35
    p=np.pad(m,1)
    e=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~m;o=np.zeros((28,28,4))
    o[e]=ob;o[m,:3]=(kol[:,None]*s[...,None])[m] if 0 else (np.repeat(kol[:,None],28,1)*s[...,None])[m];o[m,3]=255
    c(B,i)[:]=o.round().clip(0,255).astype(np.uint8)
wpng('arab_male.png',B);assert (rpng('arab_male.png')==B).all();print('Q zmienione',[i for i in range(250) if (c(A,i)!=c(B,i)).any()])
I=[84,170,181,190,200,214,216]+N
I=[181,190,200]+N;wpng('ar8.png',up(np.vstack([np.hstack([bg(c(B,i),(130,130,130)) for i in q]) for q in (I[:6],I[6:])]),10))
