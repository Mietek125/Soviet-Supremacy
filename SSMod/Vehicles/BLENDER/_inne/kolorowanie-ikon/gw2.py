# 212: gorne ramie gwiazdki wezsze i 2 px wyzsze; reszta przycisku bez zmian
src=open('q7.py').read();src=src[:src.index("for s,q in M2.items()")];exec(src)       # TL (czyste tarcze Rus), bz (szare tlo Rus)
import sys
ST='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Vehicles/BLENDER/_inne/kolorowanie-ikon/kopie/2026-12-24_przed_gwiazdka_212'
G='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI'
S_=open('ar4.py').read();S_=S_[:S_.index("NOWE=[")].replace("sys.argv[1]","G").replace("from v1 import *","");ns=dict(globals());exec(S_,ns);ABG=ns['BG'].astype(float)
def skladowa(m,y,x):
    o=np.zeros_like(m);st_=[(y,x)]
    while st_:
        a,b_=st_.pop()
        if 0<=a<m.shape[0] and 0<=b_<m.shape[1] and m[a,b_] and not o[a,b_]:o[a,b_]=1;st_+=[(a+1,b_),(a-1,b_),(a,b_+1),(a,b_-1)]
    return o
def profil(o,gora=0,koniec=0):                             # tylko zdejmowanie pikseli z bokow gornego ramienia; wysokosc bez zmian
    ys=np.nonzero(o.any(1))[0];w=o.sum(1);T=ys[0];S=int(np.argmax(w));src_={};m=o.copy();m[T:S]=0;sz=[]
    for y in range(T,S):
        r=np.nonzero(o[y])[0];a,b_=r[0],r[-1];j=y-T;n=S-T;st=int(b_-a+1);cel={1:1,3:3,5:3,7:5 if any(q[0]==7 for q in sz) else 3,9:5,11:7,17:13}.get(st,st);z=(st-cel)//2
        A_,B_=a+z,b_-z;sz.append((int(b_-a+1),int(B_-A_+1)))
        for x in range(A_,B_+1):
            if not o[y,x]:continue
            sx=int(round(a+(x-A_)*(b_-a)/max(B_-A_,1)));src_[(y,x)]=(y,sx if o[y,sx] else x);m[y,x]=1
    print('Q szer',sz);return m,src_,T,S,0
def odl(m):
    p=np.argwhere(m);return np.sqrt(((yy[...,None]-p[:,0])**2+(xx[...,None]-p[:,1])**2).min(-1))
def nowy(img,tlo,o):
    m,sr,T,S,cx=profil(o);r=img.copy();z=o&~m
    if n!='Amer':                                          # razem z polcieniem po starym brzegu, bez ruszania postaci
        p=np.pad(z,1);f=np.zeros_like(p)
        for a in(-1,0,1):
            for b_ in(-1,0,1):f|=np.roll(p,(a,b_),(0,1))
        f=f[1:-1,1:-1]&~m&~o&(yy<S)&(yy>=T-1);inne=d&~o;p=np.pad(inne,1);g=np.zeros_like(p)
        for a in(-1,0,1):
            for b_ in(-1,0,1):g|=np.roll(p,(a,b_),(0,1))
        z=z|(f&~g[1:-1,1:-1])
    r[z]=tlo[z]
    for k,v in sr.items():r[k]=img[v]
    return r,m,(int(T),S,cx,int(o.sum()),int(m.sum()))
W={}
for n in('Amer','Rus','Arab'):
    c=cell(rpng(ST+'/'+n+'/buttons.png'),212).astype(float);q=c.copy();P=[c[:,k*41:k*41+41] for k in range(5)];info=[]
    for k in(0,1,2,4):
        i=P[k]
        if n=='Amer':d=P[1][...,3]>128;t=np.zeros((41,41,4))
        elif n=='Rus':
            t=(bz if k==0 else TL[k]).copy();dd=np.abs(i[...,:3]-t[...,:3]).max(-1);d=(dd>30)&(np.hypot(yy-20-(k==4),xx-20-2*(k==4))<17.5)
        else:t=ABG[:,k*41:k*41+41];d=np.abs(i[...,:3]-t[...,:3]).max(-1)>(75 if k==2 else 70 if k==0 else 35)
        o=skladowa(d,22+(k==4 and n!='Amer'),26+(k==4 and n!='Amer'))
        r,m,inf=nowy(i,t,o);info.append(inf)
        if n=='Amer' and k in(2,4):                         # poswiata liczona od nowa z odleglosci
            a=d;b2=(d&~o)|m;D0,D1=odl(a),odl(b2);tab={}
            for v in np.unique(D0[~a].round(2)):tab[v]=np.median(i[(D0.round(2)==v)&~a],0)
            kl=np.array(sorted(tab));zm=(D0.round(2)!=D1.round(2))&~b2
            for y,x in np.argwhere(zm):r[y,x]=tab[kl[np.abs(kl-D1[y,x]).argmin()]]
        q[:,k*41:k*41+41]=r
    if n=='Arab':
        J=np.array([.0,.1333,.7334,.1333,.0]);roz=lambda v:sum(J[j]*np.pad(v,2,mode='edge')[j:41+j,2:43] for j in range(5));roz2=lambda v:roz(roz(v).T).T
        for k in(0,1,2,4):
            i=q[:,k*41:k*41+41].copy();z=np.abs(i[...,:3]-P[k][...,:3]).max(-1)>0;p=np.pad(z,1);dd=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]|z)
            bl=np.dstack([roz2(i[...,j]) for j in range(3)]);i[dd,:3]=bl[dd];q[:,k*41:k*41+41]=i
    s3=P[3];zt=(np.abs(s3-P[0]).max(-1)>14)
    zt&=(s3[...,1]>s3[...,0]+12)&(s3[...,1]>s3[...,2]+4) if n!='Amer' else True
    n3=s3.copy();z0=(np.abs(q[:,:41]-P[0]).max(-1)>0)&~zt;n3[z0]=q[:,:41][z0];q[:,123:164]=n3
    W[n]=q.round().clip(0,255).astype(np.uint8);print('Q',n,'(gora,ramiona,srodek,px przed,px po)',info,'inne pola stanu 3 niz przed poza gwiazda',int((np.abs(n3-s3).max(-1)>14)[:, :15].sum()))
np.savez('gwiazda2.npz',**W)
for n in W:                                                 # kontrola: zadnego nowego piksela poza starym rysunkiem
    c=cell(rpng(ST+'/'+n+'/buttons.png'),212).astype(int);d=(np.abs(W[n].astype(int)-c).max(-1)>0);print('Q zakres zmian',n,[(int(np.nonzero(d[:,k*41:k*41+41].any(1))[0].min()),int(np.nonzero(d[:,k*41:k*41+41].any(1))[0].max())) for k in range(5)])

wpng('gw2.png',up(np.vstack([bg(z) for n in W for z in(cell(rpng(ST+'/'+n+'/buttons.png'),212),W[n])]),6))

MW={}
for n in('Amer','Rus','Arab'):
    c=rpng(ST+'/'+n+'/Buttons_Small.png')[212*28:213*28].astype(float);best=None
    for pr in(60,120,180,230,250):
        o=skladowa(c[...,3]>pr,17,17)
        if o.any() and not o[:,:8].any():best=(pr,o);break
    pr,o=best;m,sr,T,S,cx=profil(o,1,3.6 if n=='Amer' else 4.8);r=c.copy();z=np.zeros((28,28),bool);z|=o&~m
    if pr>60:                                               # polprzezroczysty brzeg starego ksztaltu
        inne=(c[...,3]>pr)&~o
        for y in range(max(T-1,0),S):
            for x in range(8,28):
                if 0<c[y,x,3]<=pr and not m[y,x] and not inne[max(y-1,0):y+2,max(x-1,0):x+2].any():z[y,x]=1
    r[z]=0
    for k,v in sr.items():r[k]=c[v]
    if n!='Amer':
        s4=lambda q:(lambda p:p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])(np.pad(q,1))
        wn=o&~s4(~o)&(c[...,:3].max(-1)>0);kon=o&s4(~o);ciemny=np.median(c[kon&(yy[:28,:28]<S)],0);wnetrze=np.median(c[wn&(yy[:28,:28]<S)],0)
        mk=c[s4(o)&~o&(yy[:28,:28]<S)&(xx[:28,:28]>19)];mk=mk[mk[:,3]>20];miekki=np.median(mk,0);gora=yy[:28,:28]<=S
        br=m&s4(~m)&gora;r[br]=ciemny;sro=m&~br&(yy[:28,:28]<S+1)&(r[...,:3].max(-1)<=ciemny[:3].max()+4);r[sro]=wnetrze
        zew=s4(m)&~m&gora&(r[...,3]<miekki[3]);r[zew]=miekki
    MW[n]=r.round().clip(0,255).astype(np.uint8);print('Q mala',n,'prog',pr,T,S,cx,int(o.sum()),int(m.sum()))
np.savez('gwiazda2_mala.npz',**MW)
wpng('gwm2.png',up(np.vstack([np.hstack([bg(rpng(ST+'/'+n+'/Buttons_Small.png')[212*28:213*28],(130,130,130)) for n in MW]),np.hstack([bg(MW[n],(130,130,130)) for n in MW])]),12))
