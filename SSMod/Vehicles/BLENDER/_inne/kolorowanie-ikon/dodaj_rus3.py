from v1 import *
import sys
SRC,DST=sys.argv[1:3]
P=rpsd(SRC);d=P.d;new=np.zeros((P.h,P.w,4),np.uint8);FN=np.load('rus_final3.npz')
LV=rpng('D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Rus/buttons.png')
for t in(171,172,178,179):cell(new,t)[:]=cell(LV,t)
for t in FN.files:cell(new,int(t))[:]=FN[t]
HID=('new_icons','sos_old_buttons','Warstwa 34')
j=len(P.layers)-1;l=P.layers[j]
ys,xs=np.nonzero(new[...,3]);t,b,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=new[t:b,x0:x1]
def rle(a):
    n=[];o=bytearray()
    for r in a:
        r=r.tobytes();q=bytearray();i=0;L=len(r)
        while i<L:
            k=i+1
            while k<L and k-i<128 and r[k]==r[i]:k+=1
            if k-i>=3:q+=bytes([257-(k-i),r[i]]);i=k;continue
            k=i
            while k<L and k-i<128 and not(k+2<L and r[k]==r[k+1]==r[k+2]):k+=1
            q+=bytes([k-i-1])+r[i:k];i=k
        n.append(len(q));o+=q
    return struct.pack('>%dH'%len(n),*n),bytes(o)
ch=[(q,b'\0\1'+b''.join(rle(c[...,k]))) for q,k in((-1,3),(0,0),(1,1),(2,2))]
name='new_icons_poprawione';u=name.encode('utf-16-be')
ids=[struct.unpack('>I',q.tags[b'lyid'])[0] for q in P.layers]
tags=dict(l.tags);tags[b'luni']=struct.pack('>I',len(name))+u;tags[b'lyid']=struct.pack('>I',max(ids)+1)
if len(tags[b'luni'])%4:tags[b'luni']+=b'\0'*(4-len(tags[b'luni'])%4)
pn=bytes([len(name)])+name.encode();pn+=b'\0'*(-len(pn)%4)
ex=struct.pack('>II',0,0)+pn+b''.join(b'8BIM'+k+struct.pack('>I',len(v))+v for k,v in tags.items())
rec=struct.pack('>4iH',t,x0,b,x1,4)+b''.join(struct.pack('>hI',q,len(v)) for q,v in ch)+b'8BIMnorm'+bytes([255,0,P.layers[0].fl&~2,0])+struct.pack('>I',len(ex))+ex
o=bytearray(d[l.rs:l.re]);nc=len(l.ch);pos=18+6*nc+10;assert o[pos]==l.fl;pass     # oryginal: ukryty, piksele bez zmian
recs=b''
for q in P.layers:
    v=bytearray(d[q.rs:q.re])
    if q.name in HID:v[18+6*len(q.ch)+10]|=2
    recs+=bytes(v)
recs+=rec
dane=d[P.ds:l.ce]+b''.join(v for _,v in ch)+d[l.ce:P.de]
li=struct.pack('>h',P.cnt-1 if P.cnt<0 else P.cnt+1)+recs+dane;li+=b'\0'*(-len(li)%4)
lm=struct.pack('>I',len(li))+li+d[P.lend:P.lm[1]]
A=np.zeros((P.h,P.w,4))                                            # obraz zlozony
for q in P.layers[:j+1]+[None]+P.layers[j+1:]:
    if q and(q.name in HID or q.fl&2 or not q.px):continue
    f=(full(P,q) if q else new)/255.;a=f[...,3:]*(q.op if q else 255)/255;al=a+A[...,3:]*(1-a);A=np.dstack([(f[...,:3]*a+A[...,:3]*A[...,3:]*(1-a))/np.maximum(al,1e-6),al])
A8=(A*255).round().astype(np.uint8);wpng('zlozone_rus.png',A8)
K=A[...,:3]*A[...,3:]+1-A[...,3:];K=(np.dstack([K,A[...,3:]])*255).round().astype(np.uint8)
r=[rle(K[...,k]) for k in range(4)];img=b'\0\1'+b''.join(q[0] for q in r)+b''.join(q[1] for q in r)
open(DST,'wb').write(d[:P.lm[0]]+struct.pack('>I',len(lm))+lm+img)
R=rpsd(DST);print([(q.name,'ukr' if q.fl&2 else 'wid') for q in R.layers])
assert (full(R,R.layers[j+1])==new)[new[...,3]>0].all()
for a,b in zip(P.layers,R.layers[:j+1]+R.layers[j+2:]):assert a.name==b.name and all((a.px[k]==b.px[k]).all() for k in a.px)
