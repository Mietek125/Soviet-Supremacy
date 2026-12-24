# 212: gwiazdka Mietka scieta do szpicow na wszystkich 5 ramionach (tylko zdejmowanie pikseli)
s=open('gw2.py').read();exec(s[:s.index("def profil(")]);exec(s[s.index("def odl(m)"):s.index("def nowy(")])
T0_="""
.........#.........|.........#.........
........###........|........###........
.......#####.......|........###........
......#######......|........###........
......#######......|.......#####.......
.....#########.....|.......#####.......
....###########....|......#######......
.#################.|..###############..
###################|###################
.#################.|..###############..
..###############..|...#############...
...#############...|....###########....
....###########....|....###########....
...#############...|....###########....
..#######.#######..|...######.######...
..######...######..|...#####...#####...
..#####.....#####..|..####.......####..
..####.......####..|..##...........##..
""".split()
wz=[np.array([[c=='#' for c in r.split('|')[k]] for r in T0_]) for k in(0,1)];assert not (wz[1]&~wz[0]).any()
def wstaw(q,y,x,n):o=np.zeros((n+40,n+40),bool);o[y+10:y+28,x+10:x+29]=q;return o[10:10+n,10:10+n]
def ustaw(o):
    n=len(o);b=max(((int((wstaw(wz[0],y,x,n)&o).sum()-(wstaw(wz[0],y,x,n)&~o).sum())),y,x) for y in range(5,n-14) for x in range(5,n-12));return wstaw(wz[0],b[1],b[2],n),wstaw(wz[1],b[1],b[2],n),b
def od_(m,n):
    p=np.argwhere(m);return np.sqrt(((yy[:n,:n,None]-p[:,0])**2+(xx[:n,:n,None]-p[:,1])**2).min(-1))
def sgn(m):n=len(m);return np.where(m,od_(~m,n),-od_(m,n))
def norm_(m):
    f=m.astype(float)
    for _ in range(2):p=np.pad(f,1,mode='edge');f=(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]+2*f)/6
    g=np.dstack(np.gradient(f));return g/np.maximum(np.hypot(g[...,0],g[...,1]),.05)[...,None]
def przenies(img,A,B,zasieg,stop):                          # kolor z tej samej glebokosci i strony krawedzi co w starym rysunku
    r=img.copy();a,b=sgn(A),sgn(B);na,nb=norm_(A),norm_(B);P=np.argwhere((a>-1.5)&~stop)
    for y,x in np.argwhere((b>-zasieg)&~stop&(np.abs(a-b)>.2)):
        k=3*np.abs(np.minimum(a[P[:,0],P[:,1]],4)-min(b[y,x],4))+.25*np.hypot(P[:,0]-y,P[:,1]-x)+1.5*np.hypot(*(na[P[:,0],P[:,1]]-nb[y,x]).T);r[y,x]=img[tuple(P[k.argmin()])]
    return r
def ros(m,c=1):
    for _ in range(c):p=np.pad(m,1);m=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]|p[:-2,:-2]|p[2:,2:]|p[:-2,2:]|p[2:,:-2]
    return m
W={}
for n in('Amer','Rus','Arab'):
    c=cell(rpng(ST+'/'+n+'/buttons.png'),212).astype(float);q=c.copy();P=[c[:,k*41:k*41+41] for k in range(5)];Z0=None
    for k in(0,1,2,4):
        i=P[k]
        if n=='Amer':d=P[1][...,3]>128;t=np.zeros((41,41,4))
        elif n=='Rus':t=(bz if k==0 else TL[k]).copy();d=(np.abs(i[...,:3]-t[...,:3]).max(-1)>30)&(np.hypot(yy-20-(k==4),xx-20-2*(k==4))<17.5)
        else:t=ABG[:,k*41:k*41+41];d=np.abs(i[...,:3]-t[...,:3]).max(-1)>(75 if k==2 else 70 if k==0 else 35)
        o=skladowa(d,22+(k==4 and n!='Amer'),26+(k==4 and n!='Amer'));A,B,b=ustaw(o);print('Q',n,k,'dopasowanie',b,'pikseli',int(A.sum()),int(B.sum()))
        inne=d&~ros(A)&~o;r=i.copy() if n=='Arab' else przenies(i,A,B,0,inne)
        z=ros(A)&~B&~ros(inne) if n!='Amer' else A&~B
        z&=~ros(B)|A;r[z]=t[z]
        if n=='Amer' and k in(2,4):
            b2=(d&~A)|B;D0,D1=odl(d),odl(b2);tab={v:np.median(i[(D0.round(2)==v)&~d],0) for v in np.unique(D0[~d].round(2))};kl=np.array(sorted(tab))
            for y,x in np.argwhere((D0.round(2)!=D1.round(2))&~b2):r[y,x]=tab[kl[np.abs(kl-D1[y,x]).argmin()]]
        if n=='Arab':
            z=np.abs(r[...,:3]-i[...,:3]).max(-1)>0;p=ros(z)&~ros(inne);J=np.array([.1333,.7334,.1333]);e=np.pad(r[...,:3],((1,1),(1,1),(0,0)),mode='edge')
            bl=sum(J[u]*J[v]*e[u:41+u,v:41+v] for u in range(3) for v in range(3));r[p,:3]=bl[p]
        if n=='Rus' and k==4:                               # nic poza tarcza ani na jej brzegu
            tar=(TL[4][...,3]>200)&(TL[4][...,:3].max(-1)>110);wn=~ros(~tar);por=skladowa(B&wn,24,28);z=ros(A)&~por&~ros(inne);z&=~ros(por)|A;r[z]=t[z];print('Q przyciete',int((B&~por).sum()))
        q[:,k*41:k*41+41]=r
    if n=='Rus':                                            # wcisniety: caly rysunek ze stanu 2 przesuniety (1,2) jak w oryginalach
        g=q[:,82:123];m=(np.abs(g[...,:3]-TL[2][...,:3]).max(-1)>14)&(np.hypot(yy-20,xx-20)<17.3)&(g[...,0]-g[...,1]>28);h=TL[4].copy();m4=np.roll(m,(1,2),(0,1))
        ok=(TL[4][...,3]>200)&(TL[4][...,:3].max(-1)>60);print('Q poza tarcza',int((m4&~ok).sum()));m4&=ok;h[m4,:3]=np.roll(g,(1,2),(0,1))[m4][:,:3];h[...,3]=c[:,164:][...,3];q[:,164:]=h
    # stan 3 = stan 0 z ptaszkiem (u Arabow rysunek o piksel w prawo)
    d=(0,1) if n=='Arab' else (0,0);s3=P[3];Pr,Qr=np.roll(P[0],d,(0,1)),np.roll(q[:,:41],d,(0,1));z=np.abs(Qr-Pr).max(-1)>0;r=s3.copy()
    if n=='Arab':
        v=np.array([80.,165,22])-Pr[...,:3];a=(((s3-Pr)[...,:3]*v).sum(-1)/(v*v).sum(-1)).clip(0,1);a[(s3[...,1]-s3[...,0])<14]=0;r[z,:3]=(s3[...,:3]+(1-a[...,None])*(Qr-Pr)[...,:3])[z]
    else:zt=(np.abs(s3-Pr).max(-1)>14)&((s3[...,1]>s3[...,0]+12) if n=='Rus' else True);r[z&~zt]=Qr[z&~zt]
    q[:,123:164]=r;W[n]=q.round().clip(0,255).astype(np.uint8)
np.savez('gwiazda4.npz',**W)
MW={}
for n in('Amer','Rus','Arab'):
    c=rpng(ST+'/'+n+'/Buttons_Small.png')[212*28:213*28].astype(float)
    for pr in(60,120,180,230,250):
        o=skladowa(c[...,3]>pr,17,17)
        if o.any() and not o[:,:8].any():break
    A,B,b=ustaw(o);inne=(c[...,3]>pr)&~ros(A)&~o;r=przenies(c,A,B,0 if n=='Amer' else 1.1,inne|(ros(inne)&~A))
    z=ros(A)&~(B if n=='Amer' else (sgn(B)>-1.1))&~(ros(inne)&~A);r[z]=0;MW[n]=r.round().clip(0,255).astype(np.uint8);print('Q mala',n,b)
np.savez('gwiazda4_mala.npz',**MW)
wpng('rs4.png',up(np.hstack([bg(cell(rpng(ST+'/Rus/buttons.png'),212))[:,164:],bg(W['Rus'])[:,164:],bg(W['Rus'])[:,82:123]]),12))
