src=open('r10.py').read();exec(src[:src.index("DY=int(")])
A=rpng('D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Amer/buttons.png')
ra=np.hypot(yy-20,xx-20);LIM=16.9;R2=np.pad(ra<=LIM,14);rr=[]
def naj(g):                                              # najlepsze polozenie przycietego rysunku
    h,w=g.shape;best=None
    for y in range(max(0,34-h//2-6),34-h//2+7):
        for x in range(max(0,34-w//2-6),34-w//2+7):
            o=int((g&~R2[y:y+h,x:x+w]).sum());c=o+.12*np.hypot(y+h/2-34.5,x+w/2-34.5)
            if best is None or c<best[0]:best=(c,o,y,x)
    return best
def zmniejsz(g,tol,mx,chron=()):
    kr=[]
    while True:
        b=naj(g)
        if b[1]<=tol or len(kr)>=mx:return g,b,kr
        op=[]
        for ax in(0,1):
            a=g if ax==0 else g.T
            for k in range(1,a.shape[0]-1):
                d=min((a[k]!=a[k-1]).sum(),(a[k]!=a[k+1]).sum());h=np.delete(a,k,0);h=h if ax==0 else h.T
                op.append((d-1.6*(b[1]-naj(h)[1])+ (0 if len([1 for q in kr if q[0]==ax and abs(q[1]-k)<4])==0 else 4),ax,k))
        c,ax,k=min(op);g=np.delete(g,k,ax);kr.append((ax,k))
W={}
for i,tol,mx in((181,1,4),(189,2,6),(190,2,10),(196,1,4),(197,1,4),(198,1,5),(202,1,4),(203,2,10),(204,3,6),(208,1,4),(209,6,3),(210,0,2)):
    n=cell(A,i)[:,41:82][...,3]>110
    if i in(189,209):                                    # linia ziemi: skrocona, a nie sciskana
        y=np.nonzero(n.sum(1)>24)[0].max();xs=np.nonzero(n[y])[0];n[y,:xs.min()+7]=0;n[y,xs.max()-6:]=0
    if i==190:n[np.nonzero(n.any(1))[0].max(),-3:]=0
    ys,xs=np.nonzero(n);g,b,kr=zmniejsz(n[ys.min():ys.max()+1,xs.min():xs.max()+1],tol,mx)
    q=np.zeros((69,69),bool);q[b[2]:b[2]+g.shape[0],b[3]:b[3]+g.shape[1]]=g;q&=R2;q=q[14:55,14:55];W[str(i)]=q
    print('Q',i,'zostalo poza',b[1],'wyciete',kr,'wym',g.shape)
    v=np.full((41,41,3),40,np.uint8);v[ra<17.8]=(75,75,65);v[q]=255
    rr.append(np.hstack([num(i),bg(cell(A,i)[:,41:82]),bg(st(i,1).astype(np.uint8)),v]))
np.savez('maski.npz',**W);wpng('q4.png',up(np.vstack([np.hstack(rr[k:k+3]) for k in range(0,12,3)]),4))
