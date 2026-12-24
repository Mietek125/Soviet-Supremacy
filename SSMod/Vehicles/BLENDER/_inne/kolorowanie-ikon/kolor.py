# Tylko kolory: kazdy piksel rysunku Mietka zostaje na miejscu, zmienia sie jego barwa (krzywa kwantyli czerwieni -> oryginaly z gry).
src=open('r10b.py').read();exec(src[:src.index("NEW=[170")]);exec(src[src.index("st=lambda"):src.index("for k in TL:print")])
NEW=[173,175,176,177]+list(range(180,213));yy,xx=np.mgrid[:41,:41]
ORG={i:cell(b,i).copy() for i in NEW}
def pokrycie(q,k):                                         # 0..1: ile w pikselu jest czerwonego rysunku
    q=q.astype(float);t=TL[k];h=(q[...,0]-np.maximum(q[...,1],q[...,2]))-(t[...,0]-np.maximum(t[...,1],t[...,2]))
    n=(q[...,0]-q[...,1])/np.maximum(q[...,0],30);n0=.24 if k==1 else .06
    o=((n-n0)/(.45-n0)).clip(0,1);br=np.hypot(yy-20-(k==4),xx-20-2*(k==4))>16.3      # przy brzegu tarczy tylko wyrazna czerwien
    o=np.where(br,((n-.5)/.2).clip(0,1)*(q[...,0]>45),o);return np.where(q[...,3]>200,o,0)
Q=np.linspace(0,1,21);LUT={}
for k in(1,2,4):
    def zb(ids,org):
        r=[]
        for i in ids:
            q=(ORG[i] if org else cell(b,i))[:,k*41:k*41+41].astype(float);m=pokrycie(q,k)>.95;m&=np.hypot(yy-20,xx-20)<17;v=q[m]
            u=((xx+yy-40)/34.)[m];r.append(np.c_[v[:,:3],u])
        return np.vstack(r)
    V=zb(OLD,0);H=zb(NEW,1);A=np.c_[np.ones(len(V)),V[:,3]];sl=np.linalg.lstsq(A,V[:,0],rcond=None)[0][1]
    A=np.c_[np.ones(len(H)),H[:,3]];sh=np.linalg.lstsq(A,H[:,0],rcond=None)[0][1]
    x=np.quantile(H[:,0],Q);y=np.quantile(V[:,0]-sl*V[:,3],Q);x=np.maximum.accumulate(x+np.arange(21)*1e-3)
    o=np.argsort(V[:,0]);S=V[o];n=len(S)//24;R=np.array([np.r_[S[j*n:j*n+n,0].mean(),np.quantile(S[j*n:j*n+n,1:3],.35,0)] for j in range(24)])
    LUT[k]=(x,y,sl,sh,R);print('Q stan',k,'mediana gra',np.median(V[:,:3],0).round(),'Mietek',np.median(H[:,:3],0).round(),'gradient',round(sl),round(sh))
def przekoloruj(c):
    o=c.copy()
    for k in(1,2,4):
        q=c[:,k*41:k*41+41].astype(float);a=pokrycie(q,k)[...,None];x,y,sl,sh,R=LUT[k]
        r=(np.interp(q[...,0],x,y)+sl*((xx+yy-40)/34.)).clip(R[0,0],R[-1,0]);p=np.dstack([np.interp(r,R[:,0],R[:,j]) for j in range(3)])
        o[:,k*41:k*41+41,:3]=(q[...,:3]*(1-a)+p*a).round().clip(0,255).astype(np.uint8)
    return o
N={i:przekoloruj(ORG[i]) for i in NEW}
OUT={str(i):v for i,v in N.items()}
np.savez('rus_kolor.npz',**OUT)
print('Q piksele zmienione poza czerwonym rysunkiem:',sum(int(((N[i][:,k*41:k*41+41]!=ORG[i][:,k*41:k*41+41]).any(-1)&(pokrycie(ORG[i][:,k*41:k*41+41],k)==0)).sum()) for i in NEW for k in range(5) if k in(1,2,4)),'szare:',sum(int((N[i][:,k*41:k*41+41]!=ORG[i][:,k*41:k*41+41]).sum()) for i in NEW for k in(0,3)))
def ark(f,ids,kol,sk):
    r=[np.hstack([num(i),bg(ORG[i])[:,41:123],bg(ORG[i])[:,164:],np.zeros((41,5,3),np.uint8),bg(N[i])[:,41:123],bg(N[i])[:,164:]]) if i in N else np.hstack([num(i),bg(cell(b,i))[:,41:123],bg(cell(b,i))[:,164:],np.zeros((41,128,3),np.uint8)]) for i in ids]
    while len(r)%kol:r.append(r[0]*0)
    n=len(r)//kol;wpng(f,up(np.hstack([np.vstack(r[j*n:j*n+n]) for j in range(kol)]),sk))
ark('k_all.png',NEW+[109,115,38,67],3,2);ark('k_zb.png',[173,181,189,190,197,198,202,203,204,208,209,210,196,109,38,115],2,3)
