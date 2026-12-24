from v1 import *
s=rpng('s.png').copy();old=s.copy();A0,A1=rpng('src.png'),rpng('nowe_buttons.png');W=np.array([.3,.59,.11])
def sc(a,i):return a[i*28:i*28+28]
P2=rpsd('s.psd');K=np.zeros(s.shape)
for l in P2.layers:f=full(P2,l)/255.;a=f[...,3:];al=a+K[...,3:]*(1-a);K=np.dstack([(f[...,:3]*a+K[...,:3]*K[...,3:]*(1-a))/np.maximum(al,1e-6),al])
z=np.abs(bg(old).astype(int)-bg((K*255).round())).sum(-1)>12;print('png rozni sie od psd w:',[i for i in range(250) if sc(z,i).any()])
# 1) ikony ze zmienionym stanem jasnym: te same zamiany kolorow co w duzych
zm=[]
for i in range(175,213):
    a,b=cell(A0,i)[:,41:82].astype(float),cell(A1,i)[:,41:82].astype(float);m=(a[...,3]>110)&(b[...,3]>0)
    if np.abs(a[m]-b[m])[:,:3].mean()<1:continue
    zm.append(i);p,q=a[m][:,:3],b[m][:,:3];c=sc(s,i);y,x=np.nonzero(c[...,3])
    for yy,xx in zip(y,x):
        d=np.abs(p-c[yy,xx,:3]).sum(1);k=np.argsort(d)[:5];c[yy,xx,:3]=q[k].mean(0).round()
print('przekolorowane',zm)
# 2) male wersje z SoS na wlasciwe pola
for a,b in((230,213),(231,214),(232,216)):sc(s,b)[:]=sc(old,a);sc(s,a)[:]=0
# 3) nowe: zmniejszenie stanu jasnego
def male(i,duzy=28):
    c=cell(A1,i)[:,41:82].astype(float);on=c[...,3]>0;ys,xs=np.nonzero(on);c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=c.shape[:2];k=min(1,duzy/max(h,w));H,V=round(h*k),round(w*k)
    def R(n,m):                                             # usrednianie po polu
        r=np.zeros((m,n))
        for j in range(m):
            a,b=j*n/m,(j+1)*n/m
            for q in range(n):r[j,q]=max(0,min(b,q+1)-max(a,q))
        return r/r.sum(1,keepdims=True)
    pr=np.dstack([c[...,:3]*c[...,3:]/255,c[...,3]/255]);o=np.einsum('ab,bcz,dc->adz',R(h,H),pr,R(w,V))
    al=o[...,3];rgb=o[...,:3]/np.maximum(al[...,None],.01);t=al>.42;rgb*=(.55+.45*np.clip(al/.85,0,1))[...,None]
    r=np.zeros((28,28,4));y,x=(28-H)//2,(28-V)//2;r[y:y+H,x:x+V]=np.dstack([rgb*t[...,None],t*255.]);return r.round()
N=[215]+list(range(217,224))+[230]
for i in N:sc(s,i)[:]=male(i)
wpng('nowe_small.png',s)
D=[i for i in range(250) if (sc(s,i)!=sc(old,i)).any()];print('zmienione',D)
r=[np.hstack([num(i),bg(cell(A1,i)[:,41:82])]+[np.pad(bg(sc(q,i)),((6,7),(6,7),(0,0))) for q in(old,s)]) for i in D]
while len(r)%4:r.append(r[0]*0)
wpng('z_sm.png',up(np.vstack([np.hstack(r[q:q+4]) for q in range(0,len(r),4)]),3))
