# Brakujace arabskie przyciski: ksztalt z amerykanskich, tlo i kolory z istniejacych arabskich (180-212)
from v1 import *
import sys
from collections import Counter
G=sys.argv[1];A=rpng(G+'/Arab/buttons.png');U=rpng(G+'/Amer/buttons.png');yy,xx=np.mgrid[:41,:41]
IDS=list(range(180,213));W=np.stack([cell(A,i) for i in IDS]);L=W[...,:3].astype(int).sum(-1)
BG=np.zeros((41,205,4),np.uint8);zg=np.zeros((41,205),int)
for x in range(205):
    s=x//41;zn=1 if s in(0,3) else -1
    for y in range(41):
        o=np.argsort(zn*L[:,y,x],kind='stable')[:17];k,n=Counter(map(tuple,W[o,y,x])).most_common(1)[0];BG[y,x]=k;zg[y,x]=n
c3=W[:,:,123:164].astype(int);zie=(c3[...,1]-c3[...,0]>22)&(c3[...,1]-c3[...,2]>22);PT=zie.mean(0)>.6;PK=np.median(c3,0).astype(np.uint8)
z3=BG[:,123:164].copy();z3[PT]=BG[:,:41][PT];BG[:,123:164]=np.where(PT[...,None],BG[:,:41],z3)
print('Q zgodnosc tla min/mediana',[(zg[:,s*41:s*41+41].min(),np.median(zg[:,s*41:s*41+41])) for s in range(5)],'ptaszek px',PT.sum())
for s in range(5):                                         # resztki rysunkow w tle: podmiana na srodek czystego otoczenia
    t=BG[:,s*41:s*41+41];zn=1 if s in(0,3) else -1
    for _ in range(3):
        l=t[...,:3].astype(int).sum(-1);z=t.copy()
        for y in range(4,37):
            for x in range(4,37):
                o=t[max(y-4,0):y+5,max(x-4,0):x+5].reshape(-1,4);lo=o[:,:3].astype(int).sum(-1);me=np.median(lo)
                if zn*(l[y,x]-me)>(45 if s in(0,3) else 110):
                    k=o[np.abs(lo-me)<30];z[y,x]=k[(y*7+x*13)%len(k)] if len(k) else np.median(o,0)
        t[:]=z
KOL={}
for s in(0,1,2,4):
    q=W[:,:,s*41:s*41+41].astype(float);t=BG[:,s*41:s*41+41].astype(float);d=np.abs(q[...,:3]-t[...,:3]).max(-1);r=[]
    for y in range(6,36):
        m=d[:,y,5:36]>25;v=q[:,y,5:36,:3][m];l=v.sum(-1);u=np.quantile(l,.7 if s==0 else .3);w=v[(l>=u) if s==0 else (l<=u)];r.append([y,*np.median(w,0)])
    r=np.array(r);KOL[s]=np.array([np.polyval(np.polyfit(r[:,0],r[:,j],2 if s==0 else 1),np.clip(np.arange(41),6,35)) for j in(1,2,3)]).T
    print('Q kolor',s,KOL[s][[6,20,35]].round().tolist())
NOWE=[217,218,219,220,221,222,223,230];OUT={}
for i in NOWE:
    c=cell(U,i)[:,41:82];m=(c[...,3]>128)&(c[...,:3].max(-1)>95)
    ys,xs=np.nonzero(m);dy=int(round(20-(ys.min()+ys.max())/2));dx=int(round(20-(xs.min()+xs.max())/2));m=np.roll(m,(dy,dx),(0,1));ys,xs=np.nonzero(m)
    o=BG.copy();o[...,3]=W[:, :,:,3].max(0)
    for s in(0,1,2,3,4):
        a=m
        if s==4:a=np.roll(m,(min(2,38-ys.max()),min(2,38-xs.max())),(0,1))
        o[:,s*41:s*41+41,:3][a]=np.repeat(KOL[0 if s==3 else s][:,None],41,1)[a].round().clip(0,255)
    o[:,123:164][PT]=PK[PT];OUT[str(i)]=o
    print('Q',i,'zakres y',ys.min(),ys.max(),'x',xs.min(),xs.max())
np.savez('arab_nowe.npz',**OUT)
wpng('ar4.png',up(np.vstack([np.hstack([num(int(k)),bg(v)]) for k,v in OUT.items()]+[np.hstack([num(k),bg(cell(A,k))]) for k in(200,191,197)]),4))
