import numpy as np, struct, zlib
def rpng(f):
    d=open(f,'rb').read();p=8;z=b'';pl=None;tr=None
    while p<len(d):
        n,t=struct.unpack('>I4s',d[p:p+8]);c=d[p+8:p+8+n];p+=12+n
        if t==b'IHDR':w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',c)
        if t==b'IDAT':z+=c
        if t==b'PLTE':pl=np.frombuffer(c,np.uint8).reshape(-1,3)
        if t==b'tRNS':tr=np.frombuffer(c,np.uint8)
    assert bd==8 and il==0,(bd,il)
    bp={0:1,2:3,3:1,4:2,6:4}[ct];r=np.frombuffer(zlib.decompress(z),np.uint8).reshape(h,w*bp+1)
    o=np.zeros((h+1,w*bp+bp),np.uint8).astype(int)
    for y in range(h):
        f=r[y,0];s=r[y,1:].astype(int);u=o[y]
        if f==0:o[y+1,bp:]=s
        elif f==2:o[y+1,bp:]=(s+u[bp:])&255
        elif f==1:o[y+1,bp:]=(np.cumsum(s.reshape(w,bp),0)&255).ravel()
        else:
            cur=o[y+1].tolist();u=u.tolist();s=s.tolist()
            for i in range(w*bp):
                a=cur[i];b=u[i+bp];c=u[i]
                if f==3:q=(a+b)//2
                else:
                    e=a+b-c;pa=abs(e-a);pb=abs(e-b);pc=abs(e-c);q=a if pa<=pb and pa<=pc else b if pb<=pc else c
                cur[i+bp]=(s[i]+q)&255
            o[y+1]=cur
    a=o[1:,bp:].astype(np.uint8).reshape(h,w,bp)
    if ct==3:
        al=np.full(256,255,np.uint8)
        if tr is not None:al[:len(tr)]=tr
        i=np.minimum(a[...,0],len(pl)-1);a=np.dstack([pl[i],al[a[...,0]]])
    if ct==2:a=np.dstack([a,np.full((h,w),255,np.uint8)])
    return a
def wpng(f,a):
    h,w,c=a.shape;raw=np.hstack([np.zeros((h,1),np.uint8),a.astype(np.uint8).reshape(h,-1)]).tobytes()
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(f,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6 if c==4 else 2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
def unrle(d,p,h,w):
    n=struct.unpack('>%dH'%h,d[p:p+2*h]);p+=2*h;out=bytearray()
    for k in n:
        e=p+k;row=bytearray()
        while p<e:
            b=d[p];p+=1
            if b<128:row+=d[p:p+b+1];p+=b+1
            elif b>128:row+=d[p:p+1]*(257-b);p+=1
        out+=row[:w]
    return np.frombuffer(bytes(out),np.uint8).reshape(h,w)
class L:pass
def rpsd(f):
    d=open(f,'rb').read();P=L();P.d=d
    P.ver,P.nch,P.h,P.w,P.depth,P.mode=struct.unpack('>H6xHIIHH',d[4:26]);p=26
    n,=struct.unpack('>I',d[p:p+4]);p+=4+n
    n,=struct.unpack('>I',d[p:p+4]);P.res=(p+4,p+4+n);p+=4+n
    n,=struct.unpack('>I',d[p:p+4]);P.lm=(p,p+4+n);p+=4
    P.li=p;ln,=struct.unpack('>I',d[p:p+4]);p+=4;P.lend=p+ln
    cnt,=struct.unpack('>h',d[p:p+2]);P.cnt=cnt;p+=2;P.layers=[]
    for i in range(abs(cnt)):
        l=L();l.rs=p;l.t,l.l,l.b,l.r,nc=struct.unpack('>4iH',d[p:p+18]);p+=18;l.ch=[]
        for _ in range(nc):l.ch.append(struct.unpack('>hI',d[p:p+6]));p+=6
        l.blend=d[p+4:p+8];l.op,l.clip,l.fl=d[p+8:p+11];n,=struct.unpack('>I',d[p+12:p+16]);p+=16;e=p+n
        n,=struct.unpack('>I',d[p:p+4]);l.mask=d[p+4:p+4+n];p+=4+n
        n,=struct.unpack('>I',d[p:p+4]);p+=4+n
        n=d[p];l.name=d[p+1:p+1+n].decode('cp1250','replace');p+=(n+4)//4*4;l.tags={}
        while p<e-8:
            k=d[p+4:p+8];n,=struct.unpack('>I',d[p+8:p+12]);l.tags[k]=d[p+12:p+12+n];p+=12+n
        if b'luni' in l.tags:
            u=l.tags[b'luni'];n,=struct.unpack('>I',u[:4]);l.name=u[4:4+2*n].decode('utf-16-be')
        p=e;l.re=p;P.layers.append(l)
    P.ds=p
    for l in P.layers:
        l.cs=p;l.px={}
        for c,n in l.ch:
            h,w=l.b-l.t,l.r-l.l
            if c<-1:p+=n;continue
            cm,=struct.unpack('>H',d[p:p+2])
            if h*w:
                if cm==1:a=unrle(d,p+2,h,w)
                elif cm==0:a=np.frombuffer(d[p+2:p+2+h*w],np.uint8).reshape(h,w)
                else:a=np.frombuffer(zlib.decompress(d[p+2:p+n]),np.uint8).reshape(h,w); 
                if cm==3:a=np.cumsum(a,1,dtype=np.uint8)
                l.px[c]=a
            p+=n
        l.ce=p
    P.de=p
    return P
def full(P,l):
    o=np.zeros((P.h,P.w,4),np.uint8)
    if not l.px:return o
    h,w=l.b-l.t,l.r-l.l;a=np.dstack([l.px.get(c,np.full((h,w),255,np.uint8)) for c in (0,1,2,-1)])
    y0,x0=max(l.t,0),max(l.l,0);y1,x1=min(l.b,P.h),min(l.r,P.w)
    o[y0:y1,x0:x1]=a[y0-l.t:y1-l.t,x0-l.l:x1-l.l];return o
