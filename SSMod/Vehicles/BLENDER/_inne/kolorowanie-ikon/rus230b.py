from v1 import *
D='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Rus/'
b=rpng(D+'buttons.png');s=rpng(D+'Buttons_Small.png');m=np.load('pila2.npy').clip(0,1)
I=[i for i in range(1,213) if i not in(171,172) and (cell(b,i)[...,3]>0).mean()>.5]
C=np.stack([cell(b,i) for i in I]).astype(int);H=C[:,:,:41]
def tlo(q,kr):
    t=np.zeros((41,41,4),int)
    for y in range(41):
        for x in range(41):
            v=q[:,y,x];ok=~kr(v);v=v[ok] if ok.sum()>4 else v
            u,n=np.unique(v,axis=0,return_counts=True);t[y,x]=u[n.argmax()]
    return t
red=lambda v:(v[:,0]>v[:,1]*1.9+20)&(v[:,3]>200)
R=[]
yy_,xx_=np.mgrid[:41,:41];kolo=((yy_-20)**2+(xx_-20)**2)<17.3**2
m=np.roll(m,-1,0)*kolo
h=cell(b,170)[:,:41].astype(float);dz=(h[...,:3].min(-1)>62)&(((yy_-20)**2+(xx_-20)**2)<16.5**2)
for _ in range(2):q_=np.pad(dz,1);dz=(q_[1:-1,1:-1]|q_[:-2,1:-1]|q_[2:,1:-1]|q_[1:-1,:-2]|q_[1:-1,2:])&(((yy_-20)**2+(xx_-20)**2)<16.5**2)
zr=h[...,:3][~dz&(((yy_-20)**2+(xx_-20)**2)<16**2)];h[dz,:3]=zr.mean(0)
for _ in range(300):
    v=(np.roll(h,1,0)+np.roll(h,-1,0)+np.roll(h,1,1)+np.roll(h,-1,1))/4;h[dz]=v[dz]
h[dz,:3]+=(np.random.default_rng(1).normal(0,4,(41,41))[dz])[:,None];bg0=h.clip(0,255)
for k in range(5):
    q=C[:,:,k*41:k*41+41]
    t=bg0 if k in(0,3) else tlo(q,red)
    col={0:(150,150,150),3:(140,140,140)}.get(k)
    if col is None:
        p=q[(q[...,0]>q[...,1]*1.9+20)&(q[...,3]>200)][:,:3];col=np.median(p,0);print(k,col)
    e=np.pad(m,1)[:-2,:-2]                                          # cien/faza: jasniej u gory z lewej, ciemniej z prawej u dolu
    yy=np.linspace(1.2,.85,41)[:,None,None];a=m[...,None];sh=(np.clip(e-m,0,1)*.45)[...,None]
    o=t.astype(float).copy();o[...,:3]=o[...,:3]*(1-sh)*(1-a)+(np.array(col)*yy).clip(0,255)*a
    if k==3:
        c3=cell(b,170)[:,123:164].astype(int);z=(c3[...,1]>c3[...,0]+25)&(c3[...,3]>200)
        o[z]=c3[z];print('ptaszek',z.sum())
    R.append(o)
o=np.hstack(R).round().astype(np.uint8);np.save('rus230.npy',o)
# mala: kolor oliwkowy jak u sasiadow, ksztalt z amerykanskiej malej
A=rpng('nowe_small.png')[230*28:231*28];z=A[...,3]>0
L=np.concatenate([s[i*28:i*28+28].reshape(-1,4) for i in(170,199,203,218)]);L=L[L[:,3]>200][:,:3];c=np.percentile(L.astype(float),80,axis=0);print('maly kolor',c)
lu=A[...,:3].mean(-1);lu=lu/lu[z].max();S=np.zeros((28,28,4),np.uint8);S[z]=np.dstack([(c*1.25*lu[...,None]).clip(0,255),np.full((28,28,1),255)])[z];np.save('rus230s.npy',S)
def P(x):return np.pad(bg(x),((6,7),(6,7),(0,0)))
wpng('z_r.png',up(np.vstack([np.hstack([bg(o),P(S)]),np.hstack([bg(cell(b,99)),P(s[99*28:100*28])]),np.hstack([bg(cell(b,170)),P(s[170*28:171*28])])]),4))
