src=open('r10b.py').read();i0=src.index("DY=int(");exec(src[:i0])
stare={i:C[i].copy() for i in NEW};PT=np.load('ptaszek170.npy');zp=PT[...,3]>0;M2=np.load('maski2.npz')
# braki brzegu tarczy: dopelnione z ikony 175
S=C[...,3]>128;Wz=S[:170].mean(0)>.5
for i in(170,173,174,208,210):
    d=Wz&~S[i];C[i][d]=C[175][d]
bz=bg0.copy();e=~(np.hypot(yy-20,xx-20)<16.8);bz[e]=st(175,0)[e]
def szara(m):
    p=np.pad(m,1);g=p[:-2,1:-1]&p[1:-1,:-2];d=p[2:,1:-1]&p[1:-1,2:];L=np.where(m,np.clip(128-.9*(xx+yy-40),98,140),0);L[m&~g]=np.clip(186-.8*(xx+yy-40),160,200)[m&~g];L[m&g&~d]=74
    o=bz.copy();o[m,:3]=L[m][:,None];cien=np.roll(m,(1,1),(0,1))&~m;o[cien,:3]*=.55;return o
for s,q in M2.items():
    if s in('198','190','181'):continue
    i=int(s);m=q.astype(bool);ys=np.nonzero(m)[0];sr=(ys.min()+ys.max())/2-20;dy=0
    while dy<3 and sr+dy<-1 and not (np.roll(m,dy+1,0)&(np.hypot(yy-20,xx-20)>17.3)).any():dy+=1
    m=np.roll(m,dy,0);print('Q srodek',i,sr,'przesuniete o',dy);AL[i]=m.astype(float);g=szara(m);C[i][:,:41]=g;h=g.copy();h[zp,:3]=PT[zp][:,:3];C[i][:,123:164]=h
    for k in(1,2):C[i][:,k*41:k*41+41]=TL[k]
from stary190 import zbuduj
GL=zbuduj(stare[190][:,:41,:3].mean(-1));m=GL>0;AL[190]=m.astype(float);g=bz.copy();g[m,:3]=GL[m][:,None]
cien=np.roll(m,(1,1),(0,1))&~m;g[cien,:3]*=.55;C[190][:,:41]=g;h=g.copy();h[zp,:3]=PT[zp][:,:3];C[190][:,123:164]=h
for k in(1,2):C[190][:,k*41:k*41+41]=TL[k]
print('Q zasieg190',np.hypot(yy-20,xx-20)[m].max())
PRZ={181:(1,1),196:(0,1),209:(0,-1),212:(-1,0)}        # u Mietka stan 1 jest przesuniety wzgledem stanu 2
def alfa2(i):
    r=[];R_=np.hypot(yy-20,xx-20)
    for k,lo in((1,18),(2,45)):
        t,q=TL[k],stare[i][:,k*41:k*41+41].astype(float);d=(t[...,1]-q[...,1])/np.maximum(t[...,1]-lo,25)
        d=np.where((t[...,3]>200)&(t[...,1]>45)&(R_<17.9)&((q[...,0]-q[...,1]>28)|((t[...,1]-q[...,1]>60)&(R_<16.7))),d,0);r.append(np.roll(d,PRZ[i],(0,1)) if k==1 else d)
    o=((np.maximum(*r)-.25)/.5).clip(0,1)
    if i==181:                                              # jasnorozowe refleksy tez sa rysunkiem, nie tlem
        q=stare[i][:,82:123].astype(float);t=TL[2];h=(q[...,0]-q[...,1])-(t[...,0]-t[...,1]);o=np.maximum(o,np.where((R_<17.4)&(t[...,3]>200),((h-14)/22).clip(0,1),0))
    return o
for i in PRZ:
    AL[i]=alfa2(i)
    for k in(1,2):C[i][:,k*41:k*41+41]=TL[k]
# poduszkowiec 2 px nizej
bg0=bz
g0,g3=szary(173,2);g3=g0.copy();g3[zp,:3]=PT[zp][:,:3];AL[173]=np.roll(AL[173],2,0);C[173][:,:41]=g0;C[173][:,123:164]=g3
for k in(1,2):C[173][:,k*41:k*41+41]=TL[k]
for i in NEW:
    if i not in(170,230):N[i]=nowa(i)
for i,(dy,dx) in PRZ.items():
    q=N[i][:,41:82].copy();m=np.roll(AL[i]>0,(-dy,-dx),(0,1))&(TL[1][...,3]>200);n=TL[1].round().astype(np.uint8);n[m,:3]=np.roll(q,(-dy,-dx),(0,1))[m][:,:3];N[i][:,41:82]=n
z=np.load('rus_nowe.npz');N[170]=z['170'].copy();N[230]=z['230'].copy();N[174]=C[174].round().astype(np.uint8)

for t in(170,230):d=Wz&(N[t][...,3]<129);N[t][d]=C[175][d]
np.savez('rus_final.npz',**{str(k):v for k,v in N.items()})
print('Q alfa',[i for i in N if (Wz&(N[i][...,3]<129)).sum()>3])
P=[173]+[int(s) for s in M2]
wpng('q7.png',up(np.vstack([np.hstack([num(i),bg(stare.get(i,C[i]))[:,:123],bg(stare[i])[:,164:],np.zeros((41,8,3),np.uint8),bg(N[i])]) for i in P]),4))
