import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from xr import *
import math
K=6
CH={'of_plaszcz':(0,25,1.15,42),'of_kolnierz':(0,15,1.0,30),'of_bluza':(1,25,1.0,33),'of_podszyjnik':(2,44,.8,54),'of_galon':(1,33,.8,41),'of_mosiadz':(1,41,.35,50),'of_skora_pasy':(1,14,1.0,24),'of_skora_kabura':(1,14,1.1,26),'ow_side':(3,29,.7,36),'of_czerwien':(3,30,.8,38)}
def blur(a,k):
    k=np.asarray(k,float)/np.sum(k); r=len(k)//2
    for ax in (0,1): a=sum(w*np.roll(a,i-r,ax) for i,w in enumerate(k))
    return a
def make(npz,az,el,ny=.03,nz=1.46):
    z=np.load(npz); names=['']+list(z['names']); I=z['id']; L=z['light']; D=z['depth']; H,W=I.shape; h,w=H//K,W//K
    a,e=math.radians(az),math.radians(el); d=(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)); th=d[1]*ny+d[2]*nz
    B=lambda x:x.reshape(h,K,w,K).swapaxes(1,2).reshape(h,w,K*K)
    ih,lh,dh=B(I),B(L),B(D); cnt=np.stack([(ih==k).sum(2) for k in range(len(names))],2)
    wgt=np.ones(len(names)); 
    for k,n in enumerate(names):
        if n in('of_mosiadz','of_galon'): wgt[k]=1.35
        if n=='ow_side': wgt[k]=1.25
    solid=cnt[...,1:].sum(2)>=K*K//2; k=(cnt[...,1:]*wgt[1:]).argmax(2)+1; sel=ih==k[...,None]
    l=(lh*sel).sum(2)/np.maximum(sel.sum(2),1); dep=(dh*sel).sum(2)/np.maximum(sel.sum(2),1)
    out=np.zeros((h,w),int); rng=np.random.default_rng(5)
    # kreskowanie jak na oryginalnych ubraniach: szum rozmyty po skosie
    n=rng.normal(size=(h,w)); n=sum(np.roll(n,(i,-i//2),(0,1)) for i in range(-3,4))/7**.5; n+= .6*rng.normal(size=(h,w))
    med=np.median(l[solid]); s=l/med; s=s+.9*(s-blur(s*solid,[1,4,6,4,1])/np.maximum(blur(solid*1.,[1,4,6,4,1]),.2))
    s=np.clip(s,.05,2.2)
    ink=np.zeros((h,w))
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        q=np.roll(dep,(dy,dx),(0,1))-dep; o=np.roll(solid,(dy,dx),(0,1)); ink=np.maximum(ink,np.where(solid&o,np.clip((q-.006)/.02,0,1),0)); ink=np.maximum(ink,np.where(solid&~o,.55,0))
    for i,nm in enumerate(names):
        if nm not in CH: continue
        c,b,g,mx=CH[nm]; q=solid&(k==i); v=b*np.clip(s,.05,1.0)**(g*1.35)+(mx-b)*np.clip((s-1)/.6,0,1.2)
        v=v+n*(1.7 if c==0 or 'skora' in nm else .8)*np.clip(v/22,.4,1.2)
        v=v*(1-.55*ink); out=np.where(q,c*64+np.clip(np.rint(v),2,58).astype(int),out)
    back=solid&(dep<th)&np.isin(k,[names.index('of_kolnierz'),names.index('of_podszyjnik'),names.index('of_bluza'),names.index('ow_side'),names.index('of_plaszcz')])
    back&=(np.arange(h)[:,None]<h*.45)&(abs(np.arange(w)-w/2)<w*.2)
    f=np.where(back,0,out); g=np.where(back,out,0)
    for _ in range(4):                      # tyl wchodzi pod przod i pod szyje
        for dy,dx in((1,0),(0,1),(0,-1)): r=np.roll(g,(dy,dx),(0,1)); g=np.where((g==0)&(f>0),r,g)
    return f,g
def crop(a):
    y,x=np.nonzero(a); return a[y.min():y.max()+1,x.min():x.max()+1],(int(x.min()),int(y.min()))
def save(p,a): h,w=a.shape; open(p,'wb').write(struct.pack('<BHH',8,w,h)+a.astype('u1').tobytes())
def put(P,name,f,g,ox,oy,wys=88):
    """ox,oy: przesuniecie srodka renderu wzgledem punktu zaczepienia SATY"""
    h,w=f.shape; T=P.t['SATY']['comp']; c=T[name]=dict(pic={},ref={},body=[],orez=set())
    im=P.__dict__.setdefault('mem',{})
    for n,a in((1,g),(2,f)):
        q,(x,y)=crop(a); im[name,n]=q.astype('u1'); c['pic'][n]=f'{name}_s0{n}'; c['ref'][n]=(x-w//2+ox,y-h//2+oy)
old=Pak.img
def img(s,l,c,n): return s.__dict__.get('mem',{}).get((c,n)) if l=='SATY' and (c,n) in s.__dict__.get('mem',{}) else old(s,l,c,n)
Pak.img=img
