src=open('bm2.py').read();exec(src[:src.index("def dopasuj")])
SG=.45;OUT={}
for i in[217,218,219,220,221,222,223,230]:
    c=cell(U,i)[:,41:82];m=(c[...,3]>128)&(c[...,:3].max(-1)>95)
    ys,xs=np.nonzero(m);dy=int(round(20-(ys.min()+ys.max())/2));dx=int(round(20-(xs.min()+xs.max())/2));m=np.roll(m,(dy,dx),(0,1));ys,xs=np.nonzero(m)
    o=cell(A,i).copy()
    for s in range(5):
        a=np.roll(m,(min(2,38-ys.max()),min(2,38-xs.max())),(0,1)) if s==4 else m
        k=rozmyj(a,SG)[...,None];t=BG[:,s*41:s*41+41,:3].astype(float);o[:,s*41:s*41+41,:3]=(t*(1-k)+KOL[0 if s==3 else s][:,None]*k).round().clip(0,255)
    o[:,123:164][PT]=PK[PT];OUT[str(i)]=o
q=cell(A,212).copy();stara=cell(rpng(sys.argv[2]+'/kopie/2026-12-24_przed_gwiazdka_212/Arab/buttons.png'),212).astype(int)   # szpic: tylko miejsca zmienione przy gwiazdce, plus piksel wokol
for s in(0,1,2,4):
    i=q[:,s*41:s*41+41].astype(float);z=np.abs(i[...,:3]-stara[:,s*41:s*41+41,:3]).max(-1)>0;p=np.pad(z,1);d=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]|z);b=np.dstack([rozmyj(i[...,j],SG) for j in range(3)])
    n=q[:,s*41:s*41+41].copy();n[d,:3]=b[d].round();
    if s==0:s3=q[:,123:164].copy();r=d&(np.abs(s3[...,:3].astype(int)-i[...,:3]).max(-1)<=2);s3[r]=n[r];q[:,123:164]=s3
    q[:,s*41:s*41+41]=n
OUT['212']=q;np.savez('arab_rozmyte.npz',**OUT)
B=A.copy()
for k,v in OUT.items():cell(B,int(k))[:]=v
wpng('ar_rozm.png',B);assert (rpng('ar_rozm.png')==B).all();print('Q zmienione',[i for i in range(340) if (cell(A,i)!=cell(B,i)).any()])
m2=open('bm1.py').read();exec(m2[m2.index("def ostrosc"):m2.index("for n in(")])
for s in(1,2):print('Q ostrosc stan',s,{k:(round(float(ostrosc(cell(A,int(k))[:,s*41:s*41+41,1])),2),round(float(ostrosc(v[:,s*41:s*41+41,1])),2)) for k,v in OUT.items()})
wpng('arab_rozmycie.png',up(np.vstack([np.hstack([num(k),bg(cell(A,k)),np.zeros((41,6,3),np.uint8),bg(cell(B,k))]) for k in(217,218,219,220,221,222,223,230,212)]+[np.hstack([num(k),bg(cell(A,k)),np.zeros((41,211,3),np.uint8)]) for k in(140,60,115)]),4))
