s=open('zm.py').read();exec(s[:s.index("O={n:S[n].copy() for n in S}")])
# L (skala jasnosci), vA, KW, PR, CK - te same co przy nowych ikonach
SM=[i for i in range(250) if i not in LISTA and max((c(S[n],i)[...,3]>128).sum() for n in S)>8]
print('Q wiersze z rysunkiem poza nowymi',SM)
mk=lambda i:(lambda b:(b,(b[...,3]>128)&(b[...,:3].max(-1)>60)))(cell(U,i)[:,41:82].astype(float))
FIT={};ZLE=[]
for i in SM:
    a=c(S['Amer'],i);ms=a[...,3]>128;b,m=mk(i) if i<340 else (None,None)
    if ms.sum()<8 or m.sum()<8:ZLE.append((i,'pusta',int(ms.sum()),int(m.sum())));continue
    y,x=np.nonzero(m);Y,X_=np.nonzero(ms);f0=max(np.ptp(Y)+1,np.ptp(X_)+1)/max(np.ptp(y)+1,np.ptp(x)+1);bst=(-1,)
    for f in(f0*.94,f0,f0*1.06):
        for dy in(-1,-.5,0,.5,1):
            for dx in(-1,-.5,0,.5,1):
                t=((Y.min()+Y.max())/2+dy,(X_.min()+X_.max())/2+dx);q=pom(m[...,None].astype(float),f,(y.min()+y.max())/2,(x.min()+x.max())/2,*t,n=4)[...,0];r=np.corrcoef(q.ravel(),ms.ravel())[0,1]
                if r>bst[0]:bst=(r,f,t)
    FIT[i]=bst
    if bst[0]<.75:ZLE.append((i,round(float(bst[0]),2)))
print('Q slabe',ZLE);print('Q mediana dopasowania',np.median([v[0] for v in FIT.values()]).round(3),'skala',np.percentile([v[1] for v in FIT.values()],[10,50,90]).round(2))
import pickle;pickle.dump(FIT,open('fit.pkl','wb'))
wpng('va.png',up(np.vstack([np.hstack([num(z[0])]+[np.vstack([bg(c(S[n],z[0]),(100,100,100)),np.zeros((13,28,3),np.uint8)]) for n in S]+[bg(cell(U,z[0]))[:,41:82]]) for z in ZLE[:24]] or [np.zeros((4,4,3),np.uint8)]),3))
