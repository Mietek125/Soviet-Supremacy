from nowe import *
# przeglad 175-216: stan 1 do zakresu oryginalow, stany 2 i 4 z modelu
med=lambda q:np.median(q,0)
lum=np.linspace(0,1,33);RL=RAMP@W
res={};info={}
for i in range(175,217):
    c=st(n,i,1).copy();on=c[...,3]>110;q=c[on][:,:3];L=q@W
    # odcien: ile brakuje do rampy oryginalow przy tej samej jasnosci
    hue=np.abs(q-ramp(np.interp(L,RL,lum))).mean();p=np.percentile(L,[5,50,95])
    zle1=hue>13 or L.mean()>166 or p[2]>206
    r=c.copy();r[...,3]=on*255.
    if zle1:
        LL=c[...,:3]@W;lo,hi=np.percentile(L,3),np.percentile(L,97);hi2=min(hi,198);lo2=min(lo,hi2-60) if lo>120 else lo
        t=np.interp(np.interp(LL,[0,lo,hi],[0,lo2,hi2]),RL,lum);r[...,:3]=ramp(t)
    r[~on]=0
    x2,x4=st(n,i,2),st(n,i,4);s=stany(r)
    e2=np.abs(pre(x2)-pre(s[2])).mean()*255;e4=np.abs(pre(x4)-pre(s[4])).mean()*255
    q0=st(n,i,0);z0=q0[...,3]>110;e0=np.abs(q0[z0][:,:3]-s[0][z0][:,:3]).mean()
    info[i]=(round(float(hue),1),round(float(L.mean())),bool(zle1),round(float(e0),1),round(float(e2),1),round(float(e4),1));res[i]=(r,s);print(i,*info[i])

new=F['new_buttons'].copy();opis={}
def wstaw(i,k,c):new[i%85*41:i%85*41+41,i//85*205+k*41:i//85*205+k*41+41]=np.asarray(c).round().clip(0,255)
BEZ=(187,188,189,213,214,215,216)
for i in res:
    if i in BEZ:opis[i]='bez zmian';continue
    r,s=res[i];h,L,z1,e0,e2,e4=info[i];zm=[]
    if z1:wstaw(i,1,r);zm.append(2)
    if e0>7:
        b=ptak(i);t=st(n,i,3);jest=((t[...,1]>t[...,0]+45)&(t[...,1]>t[...,2]+30)&(t[...,3]>150)).sum()>8 and i not in(178,179)
        wstaw(i,0,s[0]);wstaw(i,3,okejka(s[0],b[1],b[2]) if jest else s[0]);zm+=[1,4];print(i,b[1:] if jest else 'bez ptaszka')
    wstaw(i,2,s[2]);wstaw(i,4,s[4]);zm+=[3,5];opis[i]=sorted(zm)
for i in out:
    for k in range(5):wstaw(i,k,out[i][:,k*41:k*41+41])
for i in(122,274,275,303):print('smieci',i,(cell(n,i)[...,3]>0).sum())
print(opis)
np.save('nowa_warstwa.npy',new)
A=[i for i in range(175,217) if i not in BEZ]
gap=np.full((41,8,3),25,np.uint8)
def kaf(i,p):return np.hstack([num(i),bg(cell(n,i)),gap,bg(cell(new,i)),gap])
wpng('przed_po.png',up(np.vstack([np.hstack([kaf(A[q],0),kaf(A[q+1],0) if q+1<len(A) else np.zeros_like(kaf(175,0))]) for q in range(0,len(A),2)]),3))
O=[138,139,140,57,63,120,99,21];N=list(range(217,224))
def kol(a,ids):return np.vstack([np.hstack([num(i),bg(cell(a,i)),gap]) for i in ids])
wpng('nowe_obok.png',up(np.hstack([kol(n,N),kol(new,N),kol(o,O[:7])]),3))
