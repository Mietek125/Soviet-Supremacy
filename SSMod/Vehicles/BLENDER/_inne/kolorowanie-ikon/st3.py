from v1 import *
import sys
W=dict(np.load('gwiazda2.npz'));H=dict(np.load('gwiazda2.npz'));out=[]
for nn in('Amer','Rus','Arab'):
    o=cell(rpng(sys.argv[1]+'/'+nn+'/buttons.png'),212).astype(float);n=W[nn].astype(float);P,Q,s3=o[:,:41],n[:,:41],o[:,123:164]
    e={(dy,dx):np.abs(np.roll(P,(dy,dx),(0,1))[4:37,5:17]-s3[4:37,5:17]).mean() for dy in(-1,0,1) for dx in(-1,0,1,2)};d=min(e,key=e.get)
    Pr,Qr=np.roll(P,d,(0,1)),np.roll(Q,d,(0,1));z=np.abs(Qr-Pr).max(-1)>0;r=s3.copy()
    if nn=='Arab':
        v=np.array([80.,165,22])-Pr[...,:3];a=(((s3-Pr)[...,:3]*v).sum(-1)/(v*v).sum(-1)).clip(0,1);a[(s3[...,1]-s3[...,0])<14]=0
        r[z,:3]=(s3[...,:3]+(1-a[...,None])*(Qr-Pr)[...,:3])[z]
    else:
        zt=(np.abs(s3-Pr).max(-1)>14)&((s3[...,1]>s3[...,0]+12) if nn=='Rus' else True);k=z&~zt;r[k]=Qr[k]
    n[:,123:164]=r.clip(0,255);W[nn]=n.round().astype(np.uint8);print('Q',nn,'przesuniecie stanu 3',d,round(e[d],1),'bez przesuniecia',round(e[(0,0)],1))
    A=rpng('h_'+nn+'.png');B=A.copy();cell(B,212)[:]=W[nn];wpng('i_'+nn+'.png',B);dd=(A!=B).any(-1);print('Q px',int(dd.sum()),'poza 212',int(dd.sum()-cell(dd[...,None],212).sum()))
    out.append(np.hstack([bg(q.astype(np.uint8))[:,123:164] for q in(o,H[nn],W[nn])]))
np.savez('gwiazda3.npz',**W);wpng('st3.png',up(np.vstack(out),8))
