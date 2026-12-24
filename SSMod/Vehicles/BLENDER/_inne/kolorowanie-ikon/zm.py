from v1 import *
import sys
G=sys.argv[1];BM=float(sys.argv[2]);S={n:rpng(G+'/'+n+'/Buttons_Small.png').astype(float) for n in('Amer','Rus','Arab')};U=rpng(G+'/Amer/buttons.png')
c=lambda s,i:s[i*28:i*28+28];LISTA=[175,176,177]+list(range(180,213))+[215]+list(range(217,224))+[230]
VAN=[i for i in range(20,166) if (c(S['Amer'],i)[...,3]>200).sum()>60 and (c(S['Rus'],i)[...,3]>200).sum()>60]
lum=lambda p:p[...,:3]@[.3,.59,.11]
al=np.concatenate([c(S['Amer'],i)[...,3].ravel() for i in VAN]);print('Q alfa gra Amer: udzial polprzezroczystych',((al>5)&(al<250)).sum()/(al>250).sum())
# przesuniecie rysunku wzgledem Amer i kolory z gry
PR={};X={'Rus':[],'Arab':[]}
for n in X:
    for i in VAN:
        a=c(S['Amer'],i);b=c(S[n],i);ma=a[...,3]>128;mb=(b[...,3]>128)&((lum(b)>(30 if n=='Arab' else 0)))
        la=lum(a)*ma;lb=lum(b)*(b[...,3]>128);best=max((float(np.corrcoef(np.roll(la,(dy,dx),(0,1)).ravel(),lb.ravel())[0,1]),dy,dx) for dy in range(-2,4) for dx in range(-2,5))
        if best[0]<.8:continue
        PR.setdefault(n,[]).append(best[1:]);m=np.roll(ma,best[1:],(0,1))&mb;X[n].append(np.c_[lum(np.roll(a,best[1:],(0,1)))[m],b[m][:,:3]])
    u,k=np.unique(np.array(PR[n]),axis=0,return_counts=True);PR[n]=tuple(u[k.argmax()]);X[n]=np.vstack(X[n]);print('Q',n,'przesuniecie',PR[n],'ikon',k.sum(),'korelacja jasnosci',np.corrcoef(X[n][:,0],X[n][:,1:].mean(1))[0,1].round(2))
vA=np.vstack([c(S['Amer'],i)[c(S['Amer'],i)[...,3]>200][:,:3] for i in VAN if i not in range(165,169)]);vA=vA[(vA[:,1]>vA[:,0]+20)|(vA.max(1)<60)];vA=vA[np.argsort(vA@[.3,.59,.11])]
CK=np.median(np.vstack([c(S['Arab'],i)[(c(S['Arab'],i)[...,3]>200)&(lum(c(S['Arab'],i))<30)] for i in VAN]),0);print('Q kontur Arab',CK)
KW={n:X[n][np.argsort(X[n][:,1:].sum(1))][:,1:] for n in X}
def pom(a,f,cy,cx,ty,tx,n=8):                               # zmniejszanie polem
    g=(np.arange(28*n)+.5)/n-.5;sy=np.rint((g-ty)/f+cy).astype(int);sx=np.rint((g-tx)/f+cx).astype(int);o=((sy>=0)&(sy<41))[:,None]&((sx>=0)&(sx<41))[None]
    q=a[sy.clip(0,40)][:,sx.clip(0,40)]*o[...,None];return q.reshape(28,n,28,n,-1).mean((1,3))
K={};L=[]
for i in LISTA:
    b=cell(U,i)[:,41:82].astype(float);m=(b[...,3]>128)&(b[...,:3].max(-1)>60)
    if i in(221,222,223):m[:16,24:]=0
    y,x=np.nonzero(m);h,w=np.ptp(y)+1,np.ptp(x)+1;f=min(1,(BM-(3 if i in(217,219,221,222,223) else 0))/max(h,w))
    ty,tx=(13,11.5+1.5) if not 220<i<224 else (14.5,11);q=pom(np.dstack([b[...,:3]*m[...,None],m]),f,(y.min()+y.max())/2,(x.min()+x.max())/2,ty,tx)
    a=q[...,3];r=q[...,:3]/np.maximum(a,1e-6)[...,None];M=a>.34;l=lum(r)+60*(a-.7)
    if 220<i<224:
        M[:12,17:]=0
        for x0 in{221:(21,),222:(21,24),223:(20,22,24)}[i]:M[3:9,x0:x0+(2 if i<223 else 1)]=1;l[3:9,x0:x0+2]=np.percentile(l[M],85)
    K[i]=(M,l);L.append(l[M])
L=np.sort(np.concatenate(L));O={n:S[n].copy() for n in S}
for i,(M,l) in K.items():
    r=np.searchsorted(L,l)/len(L);ri=np.searchsorted(np.sort(l[M]),l)/M.sum();r=(.5*r+.5*ri);r=(r+(.56-np.median(r[M]))).clip(.04,.97)
    o=c(O['Amer'],i);o[:]=0;o[M,:3]=vA[(r*(len(vA)-1)).astype(int).clip(0,len(vA)-1)][M];o[M,3]=255
    for n in('Rus','Arab'):
        d=PR[n];M2=np.roll(M,d,(0,1));r2=np.roll(r,d,(0,1));o=c(O[n],i);o[:]=0;w=KW[n];o[M2,:3]=w[(r2*(len(w)-1)).astype(int).clip(0,len(w)-1)][M2];o[M2,3]=255
        if n=='Arab':p=np.pad(M2,1);e=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~M2;o[e]=CK
W={}
for n in O:
    O[n]=O[n].round().clip(0,255).astype(np.uint8);wpng('zm_'+n+'.png',O[n])
    print('Q',n,'zmienione',[i for i in range(250) if (c(O[n],i)!=c(S[n],i)).any()]==LISTA,'max wymiar',max(max(np.ptp(np.nonzero(c(O[n],i)[...,3])[0]),np.ptp(np.nonzero(c(O[n],i)[...,3])[1]))+1 for i in LISTA))
R=[]
for n in O:
    for ids in(list(range(100,111))+list(range(134,143)),[175,176,177]+list(range(180,197)),list(range(197,217)),list(range(217,224))+[230]+list(range(150,162))):R.append(np.hstack([bg(c(O[n],i),(100,100,100)) for i in ids]))
wpng('zm.png',up(np.vstack(R),3))

np.savez('male_zm.npz',**{n:O[n] for n in O})
wpng('male_podglad.png',up(np.vstack([np.hstack([bg(c(q[n],i),(28,24,18)) for i in ids]) for n in O for ids in([145,139,217,220,221,222,223,218,219,230,215,212],[181,182,183,187,190,193,199,202,203,205,208,211]) for q in(S,O)]),4))
