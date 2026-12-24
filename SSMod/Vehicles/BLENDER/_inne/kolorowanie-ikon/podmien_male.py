# podmiana jednego przycisku w podanej (mojej) warstwie psd: SRC DST WARSTWA duze|male PLIK.npz KLUCZ PNG_DO_POROWNANIA
from v1 import *
import sys
SRC,DST,NAZ,TYP,NPZ,KL,CMP=sys.argv[1:8]
src=open('male_psd.py').read();exec(src[src.index("def rle(a):"):src.index("ch=[(q,")])
P=rpsd(SRC);d=P.d;j=[k for k,l in enumerate(P.layers) if l.name==NAZ];assert len(j)==1;j=j[0];l=P.layers[j]
new=full(P,l).copy();v=np.load(NPZ)[KL]
ROW=[175,176,177]+list(range(180,213))+[215]+list(range(217,224))+[230]
if TYP=='wiele':
    z=np.load(NPZ)
    for t in z.files:cell(new,int(t))[:]=z[t]
elif TYP=='duze':cell(new,212)[:]=v
else:
    for t in ROW:new[t*28:t*28+28]=v[t*28:t*28+28]
ys,xs=np.nonzero(new[...,3]);t,b,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=new[t:b,x0:x1]
assert sorted(q for q,_ in l.ch)==[-1,0,1,2] and len(l.mask)==0
ch=[(q,b'\0\1'+b''.join(rle(c[...,k]))) for q,k in((-1,3),(0,0),(1,1),(2,2))]
r0=d[l.rs:l.re];rec=struct.pack('>4iH',t,x0,b,x1,4)+b''.join(struct.pack('>hI',q,len(z)) for q,z in ch)+r0[18+6*len(l.ch):]
recs=d[P.layers[0].rs:l.rs]+rec+d[l.re:P.layers[-1].re];dane=d[P.ds:l.cs]+b''.join(z for _,z in ch)+d[l.ce:P.de]
li=struct.pack('>h',P.cnt)+recs+dane;li+=b'\0'*(-len(li)%4);lm=struct.pack('>I',len(li))+li+d[P.lend:P.lm[1]]
A=np.zeros((P.h,P.w,4))
for q in P.layers:
    if q.fl&2 or not q.px:continue
    f=(new if q is l else full(P,q))/255.;a=f[...,3:]*q.op/255;al=a+A[...,3:]*(1-a);A=np.dstack([(f[...,:3]*a+A[...,:3]*A[...,3:]*(1-a))/np.maximum(al,1e-6),al])
K=A[...,:3]*A[...,3:]+1-A[...,3:];K=(np.dstack([K,A[...,3:]])*255).round().astype(np.uint8)
r=[rle(K[...,k]) for k in range(4)];img=b'\0\1'+b''.join(q[0] for q in r)+b''.join(q[1] for q in r)
open(DST,'wb').write(d[:P.lm[0]]+struct.pack('>I',len(lm))+lm+img)
R=rpsd(DST);assert len(R.layers)==len(P.layers) and (full(R,R.layers[j])==new)[new[...,3]>0].all()
for a,b in zip(P.layers,R.layers):assert a.name==b.name and a.fl==b.fl and (a is l or all((a.px[k]==b.px[k]).all() for k in a.px))
S=rpng(CMP);D=np.abs(bg((A*255).round().astype(np.uint8)).astype(int)-bg(S)).sum(-1)>12
print('Q',DST,'psd rozne od png:',[i for i in range(340) if cell(D[...,None],i).any()] if TYP!='male' else np.unique(np.nonzero(D)[0]//28).tolist())
