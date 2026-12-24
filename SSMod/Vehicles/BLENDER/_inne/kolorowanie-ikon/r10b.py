from v1 import *
import time;T0=time.time()
D='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Rus/'
b=rpng('D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Vehicles/BLENDER/_inne/kolorowanie-ikon/kopie/2026-12-24_przed_dorysowaniem_rus/buttons.png');C=np.stack([cell(b,i) for i in range(231)]).astype(float)
C[230]=np.load('rus230m.npy');OLD=[i for i in range(170) if (C[i][...,3]>0).mean()>.7 and i not in(0,1,7,8,9,10,16,17,18,22,23,24,25,26,50,58,61,63,70,73,74,75,76,79,80,85,90,91,96,111,112,113,114)]
NEW=[170,173]+list(range(175,178))+list(range(180,213))+[230]
st=lambda i,k:C[i][:,k*41:k*41+41]
def tlo(I,k):                                              # najczestszy kolor piksela poza rysunkiem
    q=np.stack([st(i,k) for i in I]);t=np.zeros((41,41,4))
    for y in range(41):
        for x in range(41):
            v=q[:,y,x];g=v[((v[:,1]>v[:,0]*.52) if k==1 else (v[:,0]-v[:,1]<22))|(v[:,3]==0)];v=g if len(g)>4 else v
            u,n=np.unique(v,axis=0,return_counts=True);t[y,x]=u[n.argmax()]
    return t
TL={k:tlo(OLD,k) for k in(1,2,4)}
for k in TL:print('R tlo nowe-stare',k,np.percentile(np.abs(tlo(NEW[:-1],k)-TL[k]).max(-1),[50,90,99]))
wpng('tlo.png',up(np.hstack([bg(TL[k]) for k in(1,2,4)]),5))
yy,xx=np.mgrid[:41,:41]
def alfa(i):
    r=[]
    for k in(1,2):
        t,q=TL[k],st(i,k);d=(t[...,1]-q[...,1])/np.maximum(t[...,1]-(18 if k==1 else 45),25);r.append(np.where((t[...,3]>200)&(t[...,1]>60),d,0))
    a=np.maximum(*r);a=((a-.25)/.5).clip(0,1);q=st(i,2);a[(((yy-20.)**2+(xx-20.)**2)>17.2**2)|((q[...,0]-q[...,1]<28)&~((TL[2][...,1]-q[...,1]>70)&(((yy-20.)**2+(xx-20.)**2)<16.7**2)))]=0;return a
def blur(a,s):
    g=np.arange(41);K=np.exp(-(g[:,None]-g[None])**2/2/s/s);K/=K[20].sum();return K@a@K
def cechy(i,a):
    L=st(i,0)[...,:3].mean(-1)/128*a;F=[np.ones_like(a),yy/20-1,xx/20-1]
    ys,xs=np.nonzero(a>.5);F+=[(yy-ys.min())/max(np.ptp(ys),1),(xx-xs.min())/max(np.ptp(xs),1)]
    P,Q=np.pad(a,2),np.pad(L,2)
    for dy in(-2,-1,0,1,2):
        for dx in(-2,-1,0,1,2):F.append(P[2+dy:43+dy,2+dx:43+dx]);(abs(dy)<2 and abs(dx)<2) and F.append(Q[2+dy:43+dy,2+dx:43+dx])
    for s in(1.5,3,6):F+=[blur(a,s),blur(L,s)]
    return np.dstack(F)
AL={i:alfa(i) for i in OLD+NEW};mp=np.load('pila_rus.npy');AL[230]=((mp-.12)/.7).clip(0,1);X=[];Y=[];G=[]
for i in OLD:
    m=AL[i]>.95
    if m.sum()<20:continue
    X.append(cechy(i,AL[i])[m]);Y.append(np.hstack([st(i,1)[m][:,:3],st(i,2)[m][:,:3]]));G+=[i]*m.sum()
X=np.vstack(X);Y=np.vstack(Y);G=np.array(G);mu,sd=X.mean(0),X.std(0)+1e-6;print('R probki',X.shape,round(time.time()-T0,1))
rg=np.random.default_rng(3);W=rg.normal(0,.5,(X.shape[1],220));B0=rg.normal(0,1,220)
def phi(x):z=(x-mu)/sd;return np.hstack([np.ones((len(z),1)),z,np.maximum(np.einsum('ij,jk->ik',z,W)+B0,0)])
def fit(m):Z=phi(X[m]);S=np.einsum('ij,ik->jk',Z,Z)+30*np.eye(Z.shape[1]);return np.linalg.solve(S,np.einsum('ij,ik->jk',Z,Y[m]))
te=np.isin(G,OLD[::6]);w=fit(~te);e=np.einsum('ij,jk->ik',phi(X[te]),w);print('R blad na odlozonych',np.abs(e-Y[te]).mean(0).round(1),'sama srednia',np.abs(Y[te]-Y[~te].mean(0)).mean(0).round(1))
w=fit(np.ones(len(G),bool))
for i in NEW:
    q=AL[i]>.5;ys,xs=np.nonzero(q);print('R srodek',i,'dol/gora %+.1f'%((ys.min()+ys.max())/2-20),'bok %+.1f'%((xs.min()+xs.max())/2-20),'masa %+.1f'%(ys.mean()-20))
def nowa(i,k=1.12):
    a=AL[i];o=C[i].copy();m=a>0;p=np.zeros((41,41,6));p[m]=np.einsum('ij,jk->ik',phi(cechy(i,a)[m]),w)
    mm=a>.95
    for c in(0,3):v=p[mm][:,c];p[...,c]=(p[...,c]-v.mean())*k+v.mean()
    for c,lo in((0,48),(3,84)):
        r=p[...,c]=p[...,c].clip(lo,225);lim=r*(.1+.34*((r-(125 if c==0 else 185))/60).clip(0,1))
        for e in(1,2):p[...,c+e]=np.minimum(p[...,c+e],lim)
        p[...,c+2]=np.minimum(p[...,c+2],p[...,c+1]+6)
    p=p.clip(0,255);A=a[...,None]
    if i==230:
        for s in(1,2):o[:,s*41:s*41+41]=TL[s]
    for s,q in((1,p[...,:3]),(2,p[...,3:])):
        t=TL[s][...,:3];z=(a>0);o[:,s*41:s*41+41,:3][z]=(t*(1-A)+q*A)[z]
    ok=(TL[4][...,3]>200)&(TL[4][...,:3].max(-1)>40)
    strata=lambda d:(np.roll(a,d,(0,1))*~ok).sum()+(0 if d==(1,2) else 6)+2*abs(2-d[1])
    d=min(((1,2),(1,1),(1,0),(0,2),(0,1)),key=strata);d!=(1,2) and i>169 and print('R przesuniecie',i,d,round(strata(d)),round(strata((1,2))))
    a4=np.roll(a,d,(0,1))*ok;q=np.roll(p[...,3:],d,(0,1));o[:,164:205]=np.dstack([TL[4][...,:3]*(1-a4[...,None])+q*a4[...,None],TL[4][...,3]])
    return o.round().astype(np.uint8)
N={i:nowa(i) for i in NEW};np.savez('rus_nowe.npz',**{str(i):v for i,v in N.items()})
def ark(f,ids,fn,kol,sk):
    r=[fn(i) for i in ids]
    while len(r)%kol:r.append(r[0]*0)
    n=len(r)//kol;wpng(f,up(np.hstack([np.vstack(r[j*n:j*n+n]) for j in range(kol)]),sk))
ark('r3a.png',NEW,lambda i:np.hstack([num(i),bg(cell(b,i))[:,41:],np.zeros((41,6,3),np.uint8),bg(N[i])[:,41:]]),3,2)
wpng('r3b.png',up(np.vstack([np.hstack([bg(nowa(i)),bg(cell(b,i))]) for i in(122,86,48)]+[np.hstack([bg(N[i]),bg(N[j])]) for i,j in((202,199),(190,207),(177,212),(170,230),(186,193))]),4))
print('R czas',round(time.time()-T0,1))

def zas(o,s,sh=(0,0)):
    d=np.abs(o[:,s*41:s*41+41,:3].astype(float)-TL[s][...,:3]).max(-1)>40;return np.hypot(yy-20-sh[0],xx-20-sh[1])[d].max()
print('R pila zasieg od srodka',[round(zas(N[230],k),1) for k in(1,2,4)],'tarcza',[round(np.hypot(yy-20,xx-20)[(TL[k][...,3]>200)&(TL[k][...,:3].max(-1)>90)].max(),1) for k in(1,2,4)])
wpng('pila_rus_podglad.png',up(np.vstack([bg(cell(b,230)),bg(N[230]),bg(cell(b,99))]),6))

yy_,xx_=yy,xx
h=cell(b,170)[:,:41].astype(float);dz=(h[...,:3].min(-1)>62)&(((yy_-20)**2+(xx_-20)**2)<16.5**2)
for _ in range(2):q_=np.pad(dz,1);dz=(q_[1:-1,1:-1]|q_[:-2,1:-1]|q_[2:,1:-1]|q_[1:-1,:-2]|q_[1:-1,2:])&(((yy_-20)**2+(xx_-20)**2)<16.5**2)
zr=h[...,:3][~dz&(((yy_-20)**2+(xx_-20)**2)<16**2)];h[dz,:3]=zr.mean(0)
for _ in range(300):
    v=(np.roll(h,1,0)+np.roll(h,-1,0)+np.roll(h,1,1)+np.roll(h,-1,1))/4;h[dz]=v[dz]
h[dz,:3]+=(np.random.default_rng(1).normal(0,4,(41,41))[dz])[:,None];bg0=h.clip(0,255)
def szary(i,d):                                            # przesuniecie rysunku w szarych stanach o d w dol
    g=st(i,0);m=(np.abs(g[...,:3]-bg0[...,:3]).max(-1)>14)&(((yy-20)**2+(xx-20)**2)<16.8**2);g2=bg0.copy();g2[...,3]=g[...,3]
    e=~(((yy-20)**2+(xx-20)**2)<16.8**2);g2[e]=g[e]
    m2=np.roll(m,d,0);g2[m2]=np.roll(g,d,0)[m2];g3=g2.copy();c=st(i,3);z=(c[...,1]>c[...,0]+4)&(np.abs(c[...,:3]-g[...,:3]).max(-1)>16)&(c[...,3]>200);g3[z]=c[z];np.save('ptaszek.npy',np.dstack([c[...,:3],z*255.]));return g2,g3
DY=int(__import__('sys').argv[1]);i=170
C2=C[i].copy();g0,g3=szary(i,DY);AL[i]=np.roll(AL[i],DY,0)
C[i][:,:41]=g0;C[i][:,123:164]=g3
for k in(1,2):C[i][:,k*41:k*41+41]=TL[k]
N[i]=nowa(i);np.savez('rus_nowe.npz',**{str(k):v for k,v in N.items()})
wpng('buldozer.png',up(np.vstack([bg(C2),bg(N[i]),bg(cell(b,72))]),6))
t=np.load('ptaszek.npy');z=t[...,3]>0;N[230][:,123:164][z,:3]=t[z][:,:3];np.savez('rus_nowe.npz',**{str(k):v for k,v in N.items()})
wpng('buldozer.png',up(np.vstack([bg(C2),bg(N[170]),bg(N[230])]),6));print('R ptaszek',z.sum())
