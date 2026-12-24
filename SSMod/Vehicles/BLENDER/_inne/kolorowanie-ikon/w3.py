src=open('r10b.py').read();exec(src[:src.index("NEW=[170")]);NEW=[170,173,175,176,177]+list(range(180,213))+[230]
exec(src[src.index("st=lambda"):src.index("for k in TL:print")]);yy,xx=np.mgrid[:41,:41]
F={int(k):v for k,v in np.load('rus_final.npz').items()};L4=TL[4][...,:3].mean(-1)*(TL[4][...,3]>200);jas=np.median(L4[12:30,14:30])
tar=L4>.3*jas                                               # sama tarcza, bez czarnego sierpa
lewo=xx<18;rim=(L4<.62*jas)&lewo                            # ciemny brzeg po lewej
def maska(i):
    c=F[i][:,82:123].astype(float);return (np.abs(c[...,:3]-TL[2][...,:3]).max(-1)>14)&(np.hypot(yy-20,xx-20)<17.6)
# oryginaly: ile rysunku wchodzi na ciemny brzeg i jak ciemny jest tam rysunek
o=[]
for i in OLD:
    c=st(i,4);m=(np.abs(c[...,:3]-TL[4][...,:3]).max(-1)>14);o.append((m&rim).sum())
print('Q oryginaly na brzegu: mediana',np.median(o),'p90',np.percentile(o,90))
sh=np.clip(L4/(.92*jas),.35,1);N4={};r=[]
for i in NEW:
    m=maska(i);w=[]
    for dx in range(2,7):
        q=np.roll(m,(1,dx),(0,1));q[:,:dx]=0;w.append((int((q&rim).sum()),int((np.roll(m,(1,dx),(0,1))&~tar&(xx>=18)).sum())))
    dx=2
    while dx<5 and w[dx-2][0]>0 and w[dx-1][1]<=.035*m.sum()+3:dx+=1
    c=F[i][:,82:123,:3].astype(float);q=np.roll(m,(1,dx),(0,1))&tar;col=np.roll(c,(1,dx),(0,1))*sh[...,None]
    n=TL[4].copy();n[q,:3]=col[q];N4[i]=n.round().astype(np.uint8);G=F[i].copy();G[:,164:]=N4[i]
    print('Q',i,'dx',dx,'brzeg przed',w[0][0],'po',w[dx-2][0],'uciete',w[dx-2][1],'z',int(m.sum()))
    r.append(np.hstack([num(i),bg(F[i])[:,82:123],bg(F[i])[:,164:],np.zeros((41,4,3),np.uint8),bg(G)[:,164:]]));F[i]=G
np.savez('rus_final2.npz',**{str(k):v for k,v in F.items()})
r+= [np.hstack([num(i),bg(cell(b,i))[:,82:123],bg(cell(b,i))[:,164:],np.zeros((41,45,3),np.uint8)]) for i in(109,115,84,38,67)]
while len(r)%6:r.append(r[0]*0)
n=len(r)//6;wpng('w1b.png',up(np.hstack([np.vstack(r[k*n:k*n+n]) for k in range(6)]),2))
Z=np.load('rus_final.npz');P=[i for i in NEW if (F[i][:,164:]!=Z[str(i)][:,164:]).any() and maska(i).any()]
q=[np.hstack([num(i),bg(Z[str(i)])[:,82:123],bg(Z[str(i)])[:,164:],np.zeros((41,4,3),np.uint8),bg(F[i])[:,164:]]) for i in(170,173,176,181,186,187,189,190,193,195,197,198,202,203,204,205,207,208,209,210)]+[np.hstack([num(i),bg(cell(b,i))[:,82:123],bg(cell(b,i))[:,164:],np.zeros((41,45,3),np.uint8)]) for i in(109,115,38,67)]
wpng('w3.png',up(np.vstack([np.hstack(q[k:k+3]) for k in range(0,24,3)]),4))
