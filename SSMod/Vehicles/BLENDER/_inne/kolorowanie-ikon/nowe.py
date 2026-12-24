from kol import *
import pickle
bi=lambda c:c[...,3]/255
def biel(c): return bi(c)*(c[...,0]>150)                     # biale czesci nowej ikony
def ptak(i):                                                 # gdzie stoi ptaszek na stanie 3
    a,b=st(n,i,3),st(n,i,0);d=np.abs(a-b).sum(-1)>40
    # dopasowanie do warstwy Okejka
    best=None;g=(a[...,1]>a[...,0]+25)&(a[...,1]>a[...,2]+12)&(a[...,3]>60);s=OK[...,3]>60
    for y in range(28):
        for x in range(28):
            v=(g[y:y+14,x:x+14]&s).sum()-(g.sum()-g[y:y+14,x:x+14].sum())*.5+(d[y:y+14,x:x+14]&s).sum()
            if best is None or v>best[0]:best=(v,y,x)
    return best
S1={}
for i in range(217,224):
    c=st(n,i,1);m=biel(c);r=stan1(m)
    if i==218:                                               # piorun bierze kolory z oryginalnej ikony 63
        k=(bi(c)>.6)&(c[...,0]<=150);L=(c[...,:3]@W);r[k]=np.dstack([ramp(np.interp(L,RAMP@W,np.linspace(0,1,33))),np.full((41,41),255.)])[k]
    if i>220:
        k=(bi(c)>.6)&(c[...,0]<=150);q=np.array([[28,231,187,255.]]);r[k]=q
    S1[i]=r
out={}
for i,r in S1.items():
    b=ptak(i);print(i,b);out[i]=pasek(r,b[1:])
pickle.dump((S1,out),open('nowe.pkl','wb'))
wpng('z_n.png',up(np.vstack([bg(out[i]) for i in out]+[bg(cell(o,i)) for i in(138,57)]),5))
