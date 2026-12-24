"""Podglad portretow jak w grze: czyta zestaw (cmp, dro) i sklada warstwy 160x200."""
import os, re, shlex, zlib, struct, numpy as np
LAY='POZADI KRKY OBLICEJE TVARE OCI NOSY PUSY USI OBOCI VLASY VOUSY SATY BRYLE POPREDI'.split()
def words(p): return [shlex.split(l.replace('\\','/')) for l in open(p,encoding='latin-1').read().splitlines() if l.strip()]
class Pak:
    def __init__(s,d):
        s.d=d; s.t={}; t=c=None; it=iter(words(d+'/cmp'))
        for w in it:
            k=w[0]
            if k=='TYP': t=s.t[w[1]]=dict(path='',body=[],flags=set(),comp={}); c=None
            elif k=='END_OF_COMP': c=None
            elif k=='COMP': c=t['comp'][w[1]]=dict(pic={},ref={},body=[],orez=set())
            elif c is None and t is not None:
                if k=='PATH': t['path']=w[1]
                elif k=='BODY': t['body']=w[2:]
                elif k=='BITS': t['bits']=int(w[1])
                else: t['flags'].add(k)
            elif c is not None:
                if k=='PICFILE': c['pic'][int(w[1])]=w[2]
                elif k=='REF': c['ref'][int(w[1])]=(int(w[2]),int(w[3]))
                elif k=='OREZAT': c['orez'].add(int(w[1]))
                elif k=='BODY': c['body']=[tuple(map(int,next(it)[:2])) for _ in range(int(w[1]))]
        s.dro=[(w[0][0],w[1],int(w[2])) for w in words(d+'/dro') if len(w)==3]
    def img(s,l,c,n):
        f=s.t[l]['comp'][c]['pic'].get(n)
        if not f: return None
        b=open(f"{s.d}/{s.t[l]['path']}/{f}",'rb').read(); w,h=struct.unpack('<HH',b[1:5])
        return np.frombuffer(b[5:5+w*h*b[0]//8],'<u2' if b[0]==16 else 'u1').reshape(h,w)
def gallery(p):
    out=[];cur=None
    for w in words(p):
        if w[0]=='PORTRET': cur={'n':''}; out.append(cur)
        elif w[0]=='PAK': cur['pak']=re.search('[a-z]+$',w[1]).group()
        elif w[0]=='NAZEV': cur['n']=w[1]
        elif w[0]=='TYP': l=w[1]; cur[l]={'pos':(0,0),'roz':(0,0)}
        elif w[0]=='COMP': cur[l]['c']=w[1]
        elif w[0]=='BARVY': cur[l]['b']=[(int(w[i],16),int(w[i+1])) for i in (1,3,5,7)]
        elif w[0]=='POSUN': cur[l]['pos']=(int(w[1]),int(w[2]))
        elif w[0]=='ROZESUN': cur[l]['roz']=(int(w[1]),int(w[2]))
    return out
def pal(b):
    P=[]
    for c,k in b:
        c=np.array([c&255,c>>8&255,c>>16],float); y=c@[.299,.587,.114]+1; m=min(255,y+k)
        for i in range(64):
            if i<=32: P.append(c*i/32)
            else: t=(i-32)/31*(m-y)/max(255-y,1); P.append(c+(255-c)*t)
    return np.clip(P,0,255)
def render(P,p):
    A={'POZADI':(0,0)}; 
    for l in LAY:
        if l not in A or l not in p: continue
        c=P.t[l]['comp'].get(p[l]['c'])
        if c is None: continue
        A[l]=(A[l][0]+p[l]['pos'][0],A[l][1]+p[l]['pos'][1])
        for t,b in zip(P.t[l]['body'],c['body']): A[t]=(A[l][0]+b[0],A[l][1]+b[1])
    O=np.zeros((200,160,3)); M=np.ones((200,160),bool); inv=False
    for k,l,n in P.dro:
        if l not in A or p.get(l,{}).get('c') not in P.t[l]['comp']:
            continue
        c=P.t[l]['comp'][p[l]['c']]; im=P.img(l,p[l]['c'],n)
        if im is None:
            if k=='M': M[:]=True; inv='INVMSK' in P.t[l]['flags']
            continue
        rx,ry=p[l]['roz'] if 'SROZESUNEM' in P.t[l]['flags'] else (0,0)
        x=A[l][0]+c['ref'][n][0]+(rx if n==1 else -rx); y=A[l][1]+c['ref'][n][1]+ry; h,w=im.shape
        F=np.zeros((200,160),im.dtype); y0,y1,x0,x1=max(y,0),min(y+h,200),max(x,0),min(x+w,160)
        if y1>y0 and x1>x0: F[y0:y1,x0:x1]=im[y0-y:y1-y,x0-x:x1-x]
        if k=='M': M=F>0; inv='INVMSK' in P.t[l]['flags']; continue
        q=F>0
        if im.dtype!=np.uint8:
            O[q]=np.stack([(F>>11)*8.2,(F>>5&63)*4.05,(F&31)*8.2],-1)[q]; continue
        if k=='O' or (k=='C' and n in c['orez']): q&= ~M if inv else M
        C=pal(p[l]['b'])[F]
        O[q]=(np.minimum(O,C) if '%d'%n==str(P.stin.get(l)) else C)[q]
    return O
def png(f,a):
    a=np.clip(np.rint(a),0,255).astype('u1'); h,w=a.shape[:2]; n=a.shape[2]
    r=b''.join(b'\0'+a[y].tobytes() for y in range(h)); ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(f,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2 if n==3 else 6,0,0,0))+ch(b'IDAT',zlib.compress(r))+ch(b'IEND',b''))
Pak.stin={'OBLICEJE':3,'TVARE':1,'NOSY':2}
def sheet(ims,cols,z=2):
    ims=[np.repeat(np.repeat(i,z,0),z,1) for i in ims]; h,w=ims[0].shape[:2]; rows=-(-len(ims)//cols); S=np.full((rows*(h+4),cols*(w+4),3),60.)
    for i,m in enumerate(ims): y,x=i//cols*(h+4),i%cols*(w+4); S[y:y+h,x:x+w]=m
    return S
