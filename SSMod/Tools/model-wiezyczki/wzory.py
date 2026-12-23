import sys,os,glob,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ow_sprites import *
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'wzor')
def fr(p,i,side=(190,30,30)):
    f=read_gmz(p+'.gmz'); pal=read_p16(p+'.p16',{0:side}); f=f[min(i,len(f)-1)]; return f[0],rgba(f,pal),len(read_gmz(p+'.gmz'))
def sheet(items,cols,cw,ch,out,k=2):
    rows=-(-len(items)//cols); c=np.full((rows*ch,cols*cw,3),(110,120,90),np.uint8)
    for n,(layers) in enumerate(items):
        ox=(n%cols)*cw+cw//2; oy=(n//cols)*ch+int(ch*.65)
        for pts,im,dx,dy in layers: paste(c,im,ox+pts[0]+dx,oy+pts[1]+dy)
    write_png(out,upscale(c,k))
if __name__=='__main__':
    B=sorted(glob.glob(W+'/Buildings/Ar/*')); it=[]
    for b in B:
        p=os.path.join(b,os.path.basename(b)+'_0')
        if not os.path.exists(p+'.gmz'): continue
        pts,im,n=fr(p,3); print(len(it),os.path.basename(b),n,pts,im.shape); it.append([(pts,im,0,0)])
    sheet(it,7,150,140,W+'/ark_ar.png')
    it=[]
    for q in ('Ar/b-a-bunker','Ru/b-r-bunker','Us/b-u-bunker','Ru/b-r-automaticturret','Us/b-u-automaticturret'):
        d=W+'/Buildings/'+q; n=os.path.basename(d); print(sorted(os.listdir(d))[:30])
        for i in range(6):
            pts,im,N=fr(d+'/'+n+'_0',i); L=[(pts,im,0,0)]
            h=d+'/a'+n[1:]+'_1_0'
            if i==3:
                pt,hi,M=fr(h,0); print(q,N,M,pts,pt); L.append((pt,hi,0,0))
            it.append(L)
    sheet(it,6,150,140,W+'/ark_wiez.png')
    print([os.path.basename(x) for x in glob.glob(W+'/Vehicles/*.gmz')])
