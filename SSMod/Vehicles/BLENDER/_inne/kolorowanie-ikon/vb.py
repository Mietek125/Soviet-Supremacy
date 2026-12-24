s=open('zm.py').read();exec(s[:s.index("O={n:S[n].copy() for n in S}")])
import pickle;FIT=pickle.load(open('fit.pkl','rb'));KB=sys.argv[3];LR=list(LISTA)
L=np.load('skala_L.npy') if 0 else L
O={n:S[n].copy() for n in S};SAME=(47,171,172,178,179);KR={}
for i in FIT:
    a0=c(S['Amer'],i);nieb=None
    if i in SAME:M=a0[...,3]>128;l=lum(a0)
    else:
        b=cell(U,i)[:,41:82].astype(float);m=(b[...,3]>128)&(b[...,:3].max(-1)>(20 if i==47 else 60));y,x=np.nonzero(m);_,f,t=FIT[i];t=(12.5,t[1]) if i==173 else t
        q=pom(np.dstack([b[...,:3]*m[...,None],m]),f,(y.min()+y.max())/2,(x.min()+x.max())/2,*t);a=q[...,3];r=q[...,:3]/np.maximum(a,1e-6)[...,None];M=a>.34;l=lum(r)+60*(a-.7);nieb=(r[...,2]>r[...,1]+15)&M
    if 165<=i<=169:                                         # okruchy sasiednich pol przy brzegu
        for y0,x0 in np.argwhere(M):
            if M[y0,x0] and(x0<2 or x0>25):
                k=np.zeros((28,28),bool);st_=[(y0,x0)]
                while st_:
                    p_,q_=st_.pop()
                    if 0<=p_<28 and 0<=q_<28 and M[p_,q_] and not k[p_,q_]:k[p_,q_]=1;st_+=[(p_+u,q_+v) for u in(-1,0,1) for v in(-1,0,1)]
                if k.sum()<9:M[k]=0
    if i in(138,139,140) or 144<=i<=161:                    # kreski I, II, III przepisane z ikony z gry, z przerwami
        N_=i-137 if i<141 else (i-144)%3+1;v=lum(a0)*(a0[...,3]>200);v=np.pad(v,((0,0),(0,2)));P_=lambda x,g=None:v[g:g+8,x]
        def oc(x,g):
            k=v[g:g+8,x:x+2*N_-1:2];z=v[g:g+8,x+1:x+2*N_-2:2] if N_>1 else np.zeros((8,1));pz=np.r_[v[g:g+8,x-1],v[g:g+8,x+2*N_-1]].mean();return min(k.mean(0))+.3*k.mean()-.4*z.mean()-.5*pz
        x0,e0=max(((x,g) for x in range(15,28-2*N_+2) for g in range(2,8)),key=lambda q_:oc(*q_));K_=list(range(x0,x0+2*N_-1,2));KR[i]=(e0,K_);e1=e0+7
        M[:e1+4,x0-1:]=0
        for x in K_:M[e0:e1+1,x]=1;l[e0:e1+1,x]=np.percentile(l[M],85)
    r_=np.searchsorted(L,l)/len(L);ri=np.searchsorted(np.sort(l[M]),l)/M.sum();r2=.5*r_+.5*ri;r2=(r2+(.56-np.median(r2[M]))).clip(.04,.97)
    o=c(O['Amer'],i);o[:]=0;o[M,:3]=vA[(r2*(len(vA)-1)).astype(int).clip(0,len(vA)-1)][M];o[M,3]=255
    if nieb is not None and nieb.any():o[nieb,:3]=r[nieb]
    for n in('Rus','Arab'):
        d=PR[n]
        if 0:                              # polowkowe: wlasne polozenie kazdej nacji
            w=c(S[n],i);M2=(w[...,3]>200)&(lum(w)>(32 if n=='Arab' else 0));
            if i>177:M2=(w[...,3]>230)&(w[...,1]>50)
            k=lum(w);rr=np.zeros((28,28));rr[M2]=.35+.5*np.searchsorted(np.sort(k[M2]),k[M2])/max(M2.sum(),1)
        else:M2=np.roll(M,d,(0,1));rr=np.roll(r2,d,(0,1));M2[:d[0]]=0;M2[:,:d[1]]=0
        o=c(O[n],i);o[:]=0;w=KW[n];o[M2,:3]=w[(rr*(len(w)-1)).astype(int).clip(0,len(w)-1)][M2];o[M2,3]=255
        if n=='Arab':p=np.pad(M2,1);e=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~M2;o[e]=CK
for n in O:
    O[n]=O[n].round().clip(0,255).astype(np.uint8);wpng('vz_'+n+'.png',O[n]);print('Q',n,'zmienionych',sum((c(O[n],i)!=c(S[n],i)).any() for i in range(250)),'puste',[i for i in FIT if (c(O[n],i)[...,3]>128).sum()<8],'nowe nietkniete',all((c(O[n],i)==c(S[n],i)).all() for i in LISTA))
print('Q kreski',KR)
np.savez('male_vz.npz',**O)
def ark(f,n,ids):wpng(f,up(np.vstack([np.vstack([np.hstack([bg(c(q[n],i),(60,56,50)) if i in FIT or i in LISTA else np.zeros((28,28,3),np.uint8) for i in ids[k:k+22]]) for q in(S,O)]+[np.zeros((6,28*22,3),np.uint8)]) for k in range(0,len(ids)//22*22,22)]),3))

Z=[47,138,139,140,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161]+[170,171,172,173,174,178,179,213,214,216,217,220,223,181,190,199,20,21,100,122,60,115]
for n,f in(('Amer','vz1.png'),('Rus','vz2.png'),('Arab','vz3.png')):ark(f,n,Z)
wpng('vz.png',np.vstack([rpng(f)[...,:3] if 0 else rpng(f)[...,:3] for f in('vz1.png','vz2.png','vz3.png')]))
