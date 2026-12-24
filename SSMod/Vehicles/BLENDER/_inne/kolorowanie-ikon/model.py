from v1 import *
o,n=F['old_buttons'].astype(float),F['new_buttons'].astype(float)
W=np.array([.3,.59,.11])
def st(a,i,k):return cell(a,i)[:,k*41:k*41+41]
KM={}
def gb(a,s):
    if s not in KM:
        d=np.arange(41);k=np.exp(-.5*((d[:,None]-d)/s)**2);KM[s]=k/np.exp(-.5*(np.arange(-40,41)/s)**2).sum()
    return KM[s]@a@KM[s]
def sh(a,dy,dx):p=np.pad(a,2);return p[2+dy:43+dy,2+dx:43+dx]
def feat(c1):
    a=c1[...,3]/255;L=a*(c1[...,:3]@W)/255*1.4
    f=[]
    for m in(a,L):
        f+=[sh(m,dy,dx) for dy in(-1,0,1) for dx in(-1,0,1)]+[sh(m,*q) for q in((-2,0),(2,0),(0,-2),(0,2))]
        f+=[gb(m,s)*2 for s in(1,1.6,2.4,3.4)]
    return np.stack(f,-1).reshape(1681,-1)
def pre(c):q=c.copy();q[...,:3]*=q[...,3:]/255;return q.reshape(1681,4)/255
use=[i for i in range(170) if st(o,i,1)[...,3].max()>0 and st(o,i,2)[...,3].max()>0]
KS=(0,2,4)
def train(skip=()):
    rs=np.random.RandomState(1);X=[];Y=[]
    for i in use:
        if i in skip:continue
        x=feat(st(o,i,1));y=np.hstack([pre(st(o,i,k)) for k in KS]);z=(x[:,-1]>.002)|(rs.rand(1681)<.05);z&=rs.rand(1681)<.6;X.append(x[z]);Y.append(y[z])
    X=np.vstack(X).astype(np.float32);Y=np.vstack(Y).astype(np.float32);N=220
    R=(rs.randn(X.shape[1],N)*.55).astype(np.float32);b=rs.uniform(-1.5,1.5,N).astype(np.float32)
    H=lambda x:np.hstack([np.maximum(x@R+b,0),x,np.ones((len(x),1),np.float32)])
    A=0;B=0
    for q in range(0,len(X),20000):h=H(X[q:q+20000]);A=A+(h.T@h).astype(float);B=B+(h.T@Y[q:q+20000]).astype(float)
    w=np.linalg.solve(A+np.eye(len(A))*3,B)
    return lambda c:dict((k,(H(feat(c).astype(np.float32))@w)[:,j*4:j*4+4]) for j,k in enumerate(KS))
def post(y):
    y=y.reshape(41,41,4).clip(0,1);al=y[...,3].copy();al[al<.12]=0;al=np.where(al>.8,1,al)
    rgb=np.where(al[...,None]>0,y[...,:3]/np.maximum(y[...,3:],.05),0).clip(0,1);return np.dstack([rgb,al])*255
if __name__=='__main__':
    T=[21,57,63,120,138,99,72,39];rows=[]
    m=train(T)
    for i in T:
        g=[st(o,i,k) for k in(0,2,4)];r=m(st(o,i,1));p=[post(r[k]) for k in(0,2,4)]
        print(i,[round(float(np.abs(pre(a)-pre(b)).mean()*255),2) for a,b in zip(g,p)])
        rows.append(np.hstack([bg(x) for z in zip(g,p) for x in z]))
    wpng('val.png',up(np.vstack(rows),5))
