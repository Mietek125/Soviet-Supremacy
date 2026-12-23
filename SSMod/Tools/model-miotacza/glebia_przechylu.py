from katy import *; from ow_sprites import *
for n,m in (('w-a-flame',(26.5,0,11.5)),('w-a-gg',(28.5,0,17))):
    F=read_gmz('wzor/Vehicles/%s.gmz'%n)
    for p,a in enumerate((-5,-10,-15,5,10,15)):
        A=[];B=[]
        for i in range(36+30*p,66+30*p):
            h,s,_=opis(i); w=obrot(h,s,a)@np.array(m); hr=math.radians(h); A.append((w[0]*math.cos(hr)+w[1]*math.sin(hr),w[2],1)); B.append(F[i][0][4]); 
        # srednia glebia wg kierunku kadluba
        B=np.array(B); print(n,p,a,'z',round(np.mean([q[1] for q in A]),1),'glebia sr',B.mean().round(2),'wg kier.',B.reshape(6,5).mean(1).round(1), 'max mapy',np.mean([decode(F[i])[1].max() for i in range(36+30*p,66+30*p)]).round(1), 'sr mapy', np.mean([ (lambda q:q[1][q[0]>0].mean())(decode(F[i])) for i in range(36+30*p,66+30*p)]).round(1))
F=read_gmz('wzor/Vehicles/w-a-flame.gmz'); print('plasko', np.mean([decode(F[i])[1].max() for i in range(36)]),np.mean([ (lambda q:q[1][q[0]>0].mean())(decode(F[i])) for i in range(36)]))
P=read_gmz('wzor/Vehicles/p-a-ht.gmz')
for k in range(6): print([P[36+k*6+d][0][-4:-1] for d in range(6)],[P[d*6][0][-4:-1] for d in range(6)] if k==0 else '')
