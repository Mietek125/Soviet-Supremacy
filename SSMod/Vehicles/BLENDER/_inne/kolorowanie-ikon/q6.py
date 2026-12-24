src=open('r10.py').read();i0=src.index("DY=int(");exec(src[:i0])
stare={i:C[i].copy() for i in NEW};PT=np.load('ptaszek170.npy');zp=PT[...,3]>0;M2=np.load('maski2.npz')
# braki brzegu tarczy: dopelnione z ikony 175
S=C[...,3]>128;Wz=S[:170].mean(0)>.5
for i in(170,173,174,208,210):
    d=Wz&~S[i];C[i][d]=C[175][d]
bz=bg0.copy();e=~(np.hypot(yy-20,xx-20)<16.8);bz[e]=st(175,0)[e]
def szara(m):
    p=np.pad(m,1);g=p[:-2,1:-1]&p[1:-1,:-2];d=p[2:,1:-1]&p[1:-1,2:];L=np.where(m,134.,0);L[m&~g]=176;L[m&g&~d]=100
    o=bz.copy();o[m,:3]=L[m][:,None];cien=np.roll(m,(1,1),(0,1))&~m;o[cien,:3]*=.55;return o
for s,q in M2.items():
    i=int(s);m=q.astype(bool);ys=np.nonzero(m)[0];sr=(ys.min()+ys.max())/2-20;dy=0
    while dy<3 and sr+dy<-1 and not (np.roll(m,dy+1,0)&(np.hypot(yy-20,xx-20)>17.3)).any():dy+=1
    m=np.roll(m,dy,0);print('Q srodek',i,sr,'przesuniete o',dy);AL[i]=m.astype(float);g=szara(m);C[i][:,:41]=g;h=g.copy();h[zp,:3]=PT[zp][:,:3];C[i][:,123:164]=h
    for k in(1,2):C[i][:,k*41:k*41+41]=TL[k]
# poduszkowiec 2 px nizej
bg0=bz
g0,g3=szary(173,2);g3=g0.copy();g3[zp,:3]=PT[zp][:,:3];AL[173]=np.roll(AL[173],2,0);C[173][:,:41]=g0;C[173][:,123:164]=g3
for k in(1,2):C[173][:,k*41:k*41+41]=TL[k]
for i in NEW:
    if i not in(170,230):N[i]=nowa(i)
z=np.load('rus_nowe.npz');N[170]=z['170'].copy();N[230]=z['230'].copy();N[174]=C[174].round().astype(np.uint8)

for t in(170,230):d=Wz&(N[t][...,3]<129);N[t][d]=C[175][d]
np.savez('rus_final.npz',**{str(k):v for k,v in N.items()})
print('Q alfa',[i for i in N if (Wz&(N[i][...,3]<129)).sum()>3])
P=[173]+[int(s) for s in M2]
wpng('q5.png',up(np.vstack([np.hstack([num(i),bg(stare.get(i,C[i]))[:,:123],bg(stare[i])[:,164:],np.zeros((41,8,3),np.uint8),bg(N[i])]) for i in P]),4))
