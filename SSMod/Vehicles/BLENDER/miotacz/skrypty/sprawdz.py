"""Sprawdza gotowe pliki .gmz wobec w-a-flame i rysuje je na podwoziach (z glebia, takze na zboczach)"""
from ark import *; from katy import *; from functools import lru_cache
TLO=(90,100,80); G=lru_cache(None)(read_gmz)
for k in ('Vehicles','Vehicles_small'):
    a,b='../../../../%s/w-a-sibflame.gmz'%k,'wzor/%s/w-a-flame.gmz'%k; A,B=G(a),G(b); d=np.array([np.array(A[i][0][2:5])-B[i][0][2:5] for i in range(216)]); g=lambda Q:[round(float(np.mean([t(*decode(f)) for f in Q])),1) for t in (lambda i,z:z.max(),lambda i,z:z[i>0].mean())]
    print(k,len(A),len(B),len(A[0][0])==len(B[0][0]),'wylot sr',d.mean(0).round(1),'max',np.abs(d).max(0),'glebia nowa/oryg plasko',g(A[:36]),g(B[:36]),'zbocze',g(A[96:126]),g(B[96:126]),open(a,'rb').read(9),open(b,'rb').read(9))
def zloz(c,czesci,ox,oy):      # rysowanie z buforem glebi; czesc = (plik, klatka, x, y, z)
    Z=np.full(c.shape[:2],-99)
    for p,i,x,y,z in czesci:
        f=G(p+'.gmz')[i]; I,D=decode(f); im=rgba(f,read_p16(p+'.p16',{0:(190,30,30)})); X,Y=ox+x+f[0][0],oy+y+f[0][1]; h,w=I.shape; s=Z[Y:Y+h,X:X+w]; m=(I>0)&(D.astype(int)+z>=s); c[Y:Y+h,X:X+w][m]=im[...,:3][m]; s[m]=(D.astype(int)+z)[m]
def rys(nowa,plik_,maly=False):
    W=130; c=np.full((4*110,7*W,3),TLO,np.uint8); K='Vehicles_small/' if maly else 'Vehicles/'; B='../../../../'+K+'w-a-sibflame' if nowa else 'wzor/'+K+'w-a-flame'
    for r,n in enumerate(('p-a-ht','p-a-hovercraft','p-a-mw','p-a-lw')):
        F=G('wzor/'+K+n+'.gmz')
        for k,i in enumerate((1,6,12,18,27)): h=F[i][0]; zloz(c,[('wzor/'+K+n,i,0,0,0),(B,i,*h[2:5])],k*W+65,r*110+75)
        for k,(p,d) in enumerate(((2,1),(5,1))): h=F[36+p*6+d][0]; zloz(c,[('wzor/'+K+n,36+p*6+d,0,0,0),(B,36+p*30+d*5+2,*h[2:5])],(k+5)*W+65,r*110+75)
    write_png(plik_,upscale(c,2))
rys(True,'rendery/na_pojazdach.png'); rys(False,'rendery/na_pojazdach_oryginal.png'); rys(True,'rendery/na_pojazdach_small.png',True)
