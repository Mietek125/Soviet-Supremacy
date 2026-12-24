s=open('q7.py').read();exec(s[:s.index("for s,q in M2.items():")])
import sys
from math import erf
U=rpng(sys.argv[1]+'/Amer/buttons.png');NR=list(range(213,224));RG=np.hypot(yy-20,xx-20)
def dopasuj(m,rmax=16.4):
    y,x=np.nonzero(m);best=min((np.hypot(y-cy,x-cx).max(),cy,cx) for cy in np.arange(12,28,.5) for cx in np.arange(12,28,.5));R,cy,cx=best;f=min(1,rmax/R)
    if f==1:cy,cx=round(cy),round(cx)
    if f==1:return np.roll(m,(20-int(cy),20-int(cx)),(0,1)).astype(float),f
    n=8;g=(np.arange(41*n)+.5)/n-.5;sy=np.rint((g-20)/f+cy).astype(int);sx=np.rint((g-20)/f+cx).astype(int);ok=lambda v:(v>=0)&(v<41)
    q=m[sy.clip(0,40)][:,sx.clip(0,40)]*ok(sy)[:,None]*ok(sx)[None];a=q.reshape(41,n,41,n).mean((1,3));return ((a-.25)/.5).clip(0,1),f
for i in NR:
    c=cell(U,i)[:,41:82];m=(c[...,3]>128)&(c[...,:3].max(-1)> {213:75,214:95,215:150,216:60}.get(i,95))
    if i>220:                                               # kolba bez kresek, kreski rysowane osobno z przerwa
        m=m.copy();m[:13,26:]=0;a,f=dopasuj(m,99);y,x=np.nonzero(m);n=8;f=.8;g=(np.arange(41*n)+.5)/n-.5;cy,cx=y.max()+.5,(x.min()+x.max())/2
        sy=np.rint((g-30.4)/f+cy).astype(int).clip(0,40);sx=np.rint((g-18)/f+cx).astype(int).clip(0,40);a=((m[sy][:,sx].reshape(41,n,41,n).mean((1,3))-.25)/.5).clip(0,1)
        a[8:16,23:]=0
        for x0 in{221:(29,),222:(27,30),223:(25,28,31)}[i]:a[9:15,x0:x0+2]=1
        a[RG>16.9]=0
    else:a,f=dopasuj(m)
    if i==215:a=np.roll(a,-1,0)
    AL[i]=a;C[i]=0;C[i][:,:41]=0
    g=szara(a>.5);z=(a>0)&(a<1);L=g.copy();mm=a>.5
    pol=bz.copy();pol[...,:3]=np.where(mm[...,None],g[...,:3],g[...,:3]);w_=np.where(mm,.45+.55*a,0)[...,None];g[...,:3]=np.where(mm[...,None],bz[...,:3]*(1-w_)+g[...,:3]*w_,g[...,:3])
    C[i][:,:41]=g;h=g.copy();h[zp,:3]=PT[zp][:,:3];C[i][:,123:164]=h
    for k in(1,2):C[i][:,k*41:k*41+41]=TL[k]
    N[i]=nowa(i);d=Wz&(N[i][...,3]<129);N[i][d]=C[175][d];y,x=np.nonzero(a>.5);print('Q',i,'skala',round(float(f),2),'zasieg',round(float(RG[a>.5].max()),1),'srodek',(y.min()+y.max())/2-20,(x.min()+x.max())/2-20)
np.savez('rus_213.npz',**{str(i):N[i] for i in NR})
RU=rpng(sys.argv[1]+'/Rus/buttons.png')
m2=open('bm1.py').read();exec(m2[m2.index("def ostrosc"):m2.index("for n in(")])
print('Q ostrosc',{i:[round(float(ostrosc(N[i][:,s*41:s*41+41,1])),2) for s in(1,2)] for i in NR})
wpng('rn1.png',up(np.vstack([np.hstack([num(i),bg(N[i]),bg(cell(U,i))[:,41:82],bg(cell(rpng(sys.argv[1]+'/Arab/buttons.png'),i))[:,41:82]]) for i in(215,217,219,221,222,223)]),6))
