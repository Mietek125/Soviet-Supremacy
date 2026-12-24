from ark import *
V='wzor/Vehicles/'
def pp(c,p,i,ox,oy,d=(0,0)):
    pt,im,n=kl(p,i); paste(c,im,ox+pt[0]+d[0],oy+pt[1]+d[1]); return pt
for n in ('w-a-flame','w-a-gg','w-a-gun','w-a-lg','w-a-rocket','p-a-ht','p-a-hovercraft','p-a-mw','p-a-lw'):
    F=read_gmz(V+n+'.gmz'); print(n,len(F),[F[i][0] for i in (0,6,15,24)],[F[i][1:3] for i in (0,6,15)], max(int(decode(f)[1].max()) for f in F))
c=np.full((5*90,8*90,3),(90,100,80),np.uint8)
for r,n in enumerate(('w-a-flame','w-a-gun','w-a-lg','w-a-gg','w-a-rocket')):
    for k in range(8): pp(c,V+n,(1,6,10,15,19,24,28,33)[k],k*90+45,r*90+55)
write_png('orig.png',upscale(c,2))
c=np.full((4*120,7*130,3),(90,100,80),np.uint8)
for r,b in enumerate(('p-a-ht','p-a-hovercraft','p-a-mw','p-a-lw')):
    for k,i in enumerate((1,6,12,18,24,27,31)):
        ox,oy=k*130+65,r*120+80; h=pp(c,V+b,i,ox,oy); pp(c,V+'w-a-flame',i,ox,oy,h[2:4])
write_png('orig_poj.png',upscale(c,2))
c=np.full((2*80,4*80,3),(90,100,80),np.uint8)
for k,i in enumerate((1,6,10,15,19,24,28,33)): pp(c,V+'w-a-flame',i,k%4*80+40,k//4*80+48)
write_png('orig_flame.png',upscale(c,5))
