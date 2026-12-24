"""Mundur oficera (SATY "Ruofi") = rysowane ubranie Rusol + dorysowane patki, galon na pagonach, baretki i order.
python -B dorysuj.py          tylko podglad/
python -B dorysuj.py zapisz   takze sat/Ruofi_s01, Ruofi_s02 i REF w cmp
Wspolrzedne sa w ukladzie portretu 160x200; OFF przelicza je na obrazek Rusol_s02."""
import sys,os,re; HE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HE); from xr import *
R=HE+'/../../../..'; CLO,ZLO,TAN,RED=0,64,128,192
B=[(0x2F4643,85),(0x53748A,100),(0x6F8DB0,85),(0x202D77,85)]
D={'male':dict(off=(-37,135),
     patki=[[(36.5,162),(50.5,169.5),(46.5,184),(40.5,175)],[(106,171.5),(113.5,163),(119,167),(115.5,181)]],gw=[(44,173),(113.5,171.5)],
     galon=[[(9,167),(18,164),(28,160)],[(124,164),(130,165.5)],[(137,167.5),(149,172)]],
     baretki=((122,183),(1,.13)),order=(22,187.5)),
   'female':dict(off=(-33,141),
     patki=[[(41,165.5),(56.5,176.5),(53,188.5),(46.5,180.5)],[(102,172),(108,163.5),(115,165),(113,181)]],gw=[(49.5,177.5),(109.5,171.5)],
     galon=[[(9,182),(18,175),(29,169)],[(118,168.5),(124,171),(130,174)]],
     baretki=((122,186),(1,.16)),order=(24,190))}
STAR=['..#..','#####','.###.','.#.#.']
def inside(poly,X,Y):
    r=np.zeros(X.shape,bool); n=len(poly)
    for i in range(n):
        (x0,y0),(x1,y1)=poly[i],poly[(i+1)%n]
        if y0!=y1: r^=((y0>Y)!=(y1>Y))&(X<(x1-x0)*(Y-y0)/(y1-y0)+x0)
    return r
def erode(m): return m&np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1)
def grow(m): return m|np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1)
def draw(sx,P):
    d=D[sx]; a=P.img('SATY','Rusol',2).astype(int).copy(); h,w=a.shape; ox,oy=d['off']
    Y,X=np.mgrid[0:h,0:w]; X=X+ox+.5; Y=Y+oy+.5; org=a.copy(); sol=org>0; lum=(org&63)*1.
    s=np.zeros((h,w)); n=np.zeros((h,w))
    for dy in range(-3,4):
        for dx in range(-3,4): s+=np.roll(lum*sol,(dy,dx),(0,1)); n+=np.roll(sol,(dy,dx),(0,1))
    soft=s/np.maximum(n,1); tex=np.clip(lum-soft,-4,4); rng=np.random.default_rng(4); tex=tex*.35+rng.normal(size=a.shape)*.9     # faktura kreski z oryginalu
    def pen(m,ch,v): m=m&sol; a[m]=ch+np.clip(np.rint((v+tex*.8) if np.isscalar(v) else v+tex*.8),2,56)[m].astype(int)
    def ink(m,k=.4): m=m&sol; a[m]=(a[m]&192)+np.maximum((a[m]&63)*k,2).astype(int)
    def star(cx,cy,v=38):
        for j,l in enumerate(STAR):
            for i,c in enumerate(l):
                if c=='#':
                    x,y=int(cx-ox)-2+i,int(cy-oy)-2+j
                    if 0<=x<w and 0<=y<h and sol[y,x]: a[y,x]=ZLO+v-3*j
    for p,(gx,gy) in zip(d['patki'],d['gw']):
        m=inside(p,X,Y); e=erode(m); x0,y0=min(q[0] for q in p),min(q[1] for q in p)
        ink(grow(m)&~m,.45); sw=np.clip(soft/soft[m].mean(),.6,1.35); pen(m,ZLO,(27-(Y-y0)*.4)*sw); pen(e,RED,(28-(Y-y0)*.5)*sw); star(gx,gy)
    for g in d['galon']:                                   # waski galon srodkiem pagonu
        for (x0,y0),(x1,y1) in zip(g,g[1:]):
            m=(X>=x0)&(X<=x1)&(abs(Y-(y0+(y1-y0)*(X-x0)/(x1-x0)))<.75)&((org>>6)==3); pen(m,ZLO,26.)
    (bx,by),(ux,uy)=d['baretki']; U=X-bx; V=Y-by-U*uy        # dwa rzedy baretek, pochylone jak material
    al=(U>=0)&(U<21)&(V>=0)&(V<8); ink(grow(al)&~al,.4)
    pat=[[(RED,25),(ZLO,32),(RED,25)],[(ZLO,29),(RED,23),(ZLO,29)],[(RED,24),(RED,30),(RED,24)],[(CLO,36),(RED,24),(CLO,36)],[(RED,24),(CLO,38),(RED,24)],[(ZLO,24),(ZLO,33),(ZLO,24)]]
    for i in range(6):
        c,r=i%3,i//3
        for k,(ch,v) in enumerate(pat[i]):
            m=(U>=c*7+k*2)&(U<c*7+k*2+2)&(V>=r*4)&(V<r*4+3); pen(m,ch,v-(V-r*4)*2.)
        ink(al&(U>=c*7+6)&(U<c*7+7),.6)
    ink(al&(((V>=3)&(V<4))|(V>=7)),.5)
    cx,cy=d['order']; t=np.arctan2(X-cx,-(Y-cy)); q=np.hypot(X-cx,Y-cy); u=abs((t/(2*np.pi/5)+.5)%1-.5)*2      # order: czerwona gwiazda w zlotej obwodce
    rad=lambda R_: R_*(1-.52*np.minimum(u*1.15,1)); m=q<rad(6.4); e=q<rad(4.9)
    ink(grow(m)&~m,.4); pen(m,ZLO,np.where(X+Y<cx+cy,32,22)); pen(e,RED,np.where(((t/(2*np.pi/5)+.5)%1)>.5,31,22))
    return a.astype('u1')
def inst(sx,P):
    f=draw(sx,P); b=P.img('SATY','Rusol',1); ref=P.t['SATY']['comp']['Rusol']['ref']
    if 'zapisz' in sys.argv:
        for n,i in((1,b),(2,f)): open(f'{R}/{sx}/sat/Ruofi_s0{n}','wb').write(struct.pack('<BHH',8,i.shape[1],i.shape[0])+i.tobytes())
        p=f'{R}/{sx}/cmp'; t=open(p,encoding='latin-1',newline='').read(); i=t.index('    COMP Ruofi\r\n'); j=t.index('END_OF_COMP',i); e=t[i:j]
        for n in(1,2): e=re.sub(rf'REF {n} .*?\r',f'REF {n}   {ref[n][0]} {ref[n][1]}\r',e)
        open(p,'w',encoding='latin-1',newline='').write(t[:i]+e+t[j:]); return Pak(f'{R}/{sx}')
    c=P.t['SATY']['comp']['Ruofi']; c['ref']=dict(ref); old=P.img; P.img=lambda l,k,n:(old('SATY','Rusol',1) if n==1 else f if n==2 else None) if (l,k)==('SATY','Ruofi') else old(l,k,n); return P
if __name__=='__main__':
    al=[]
    for sx in D:
        P=inst(sx,Pak(f'{R}/{sx}')); G=[q for q in gallery(R+'/Gallery/ru.xgl') if q['pak']==sx]; G=(G[:3]+G[4:])[:4]
        o=[render(P,dict(q,SATY=dict(q['SATY'],c='Ruofi',b=B))) for q in G]; al+=o; png(f'{HE}/podglad/{sx}.png',sheet(o,4,3)); png(f'{HE}/podglad/{sx}_zblizenie.png',sheet([o[i][120:] for i in(1,2)],2,6))
    png(HE+'/podglad/razem.png',sheet(al,4,2)); png(HE+'/podglad/jak_w_grze.png',sheet([i.reshape(100,2,80,2,3).mean((1,3)) for i in al],4,2))
