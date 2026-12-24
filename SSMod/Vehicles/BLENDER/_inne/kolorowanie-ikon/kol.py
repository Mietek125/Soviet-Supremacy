from model import *
import os
if not os.path.exists('m.npz'):
    import model
    src=open('model.py').read().replace('return lambda c:','np.savez("m.npz",R=R,b=b,w=w)\n    return lambda c:')
    exec(src[src.index('KS=('):src.index('def post(')]);train()
Z=np.load('m.npz')
def stany(c1):
    x=feat(c1).astype(np.float32);y=np.hstack([np.maximum(x@Z['R']+Z['b'],0),x,np.ones((len(x),1),np.float32)])@Z['w'];r={}
    for j,k in enumerate(KS):
        q=y[:,j*4:j*4+4].reshape(41,41,4).clip(0,1);al=q[...,3];rgb=(q[...,:3]/np.maximum(q[...,3:],.05)).clip(0,1)*255
        if k==0:al=(c1[...,3]>0)*1.
        else:
            al=((al>.45)|(c1[...,3]>0))*1.
            ink=c1[...,3]>0;nb=np.stack([sh(al,a,b) for a in(-1,0,1) for b in(-1,0,1)]);al=np.where(ink|(nb.mean(0)>.5),1.,0.)
            Lm=rgb@W;md=np.median(np.stack([sh(Lm,a,b) for a in(-1,0,1) for b in(-1,0,1)]),0);blisko=np.stack([sh(ink*1.,a,b) for a in(-1,0,1) for b in(-1,0,1)]).max(0)>0
            lim=np.where(blisko,1e9,md*1.1+4);rgb=np.where(ink[...,None],rgb,rgb*np.minimum(1,lim/np.maximum(Lm,1))[...,None])
            hi=np.array([239,239,239.]);rgb=np.minimum(rgb,hi)
        r[k]=np.dstack([rgb*al[...,None],al*255])
    return r
_p=np.vstack([st(o,i,1)[st(o,i,1)[...,3]>250][:,:3] for i in use]);_p=_p[np.argsort(_p@W)]
RAMP=np.array([_p[int(len(_p)*a):int(len(_p)*a)+len(_p)//25].mean(0) for a in np.linspace(0,.96,33)])
def ramp(t):t=t.clip(0,1)*32;i=np.minimum(t.astype(int),31);f=(t-i)[...,None];return RAMP[i]*(1-f)+RAMP[i+1]*f
def stan1(m,g=None,prog=.45):
    y,x=np.mgrid[:41,:41];on=m>prog;ys,xs=np.nonzero(on)
    d=((x-xs.min())/max(np.ptp(xs),1)+(y-ys.min())/max(np.ptp(ys),1))/2
    p=np.pad(gb(m,.7),1);rel=(p[1:-1,1:-1]-p[:-2,:-2])-(p[2:,2:]-p[1:-1,1:-1])
    t=(.95-.6*d+.35*rel) if g is None else g
    t=t.clip(.12,1)*np.where(m>.85,1,(m/.95)**1.0)
    return np.dstack([ramp(t)*on[...,None],on*255.])
ok=[l for l in P.layers if l.name=='Okejka'][0];OK=full(P,ok)[ok.t:ok.b,ok.l:ok.r].astype(float)
def okejka(c,y,x):
    c=c.copy();s=c[y:y+14,x:x+14];q=OK[:s.shape[0],:s.shape[1]];a=q[...,3:]/255
    al=a+s[...,3:]/255*(1-a);s[...,:3]=(q[...,:3]*a+s[...,:3]*s[...,3:]/255*(1-a))/np.maximum(al,1e-6);s[...,3:]=al*255;return c
def pasek(c1,yx=None):
    r=stany(c1);s3=okejka(r[0],*yx) if yx else r[0];return np.hstack([r[0],c1,r[2],s3,r[4]]).round().clip(0,255)
