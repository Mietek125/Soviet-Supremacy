exec(open('pila.py').read().split("def ikona")[0])
def ik(cx,cy,r1,r2,n,ex,ey,s):
    z=pila(cx,cy,r1,r2,n);R=[(a,r*s) for a,r in R0];W=[(a,max(r*s*.72-1.4,.8)) for a,r in R]
    g=ob(ex,ey,R);z&=~ob(ex,ey,[(a,r+1.1) for a,r in R]);z|=g&~ob(ex,ey,W)
    z&=~((Y>ey-.6)&(Y<ey+1.6));z|=(Y>ey+.2)&(Y<ey+1.2)&(X>9)&(X<33)
    return z.reshape(41,Q,41,Q).mean((1,3))
m=ik(17,18.5,8,10.4,11,28.9,29.8,.76);np.save('pila_rus.npy',m)
yy,xx=np.mgrid[:41,:41];r=np.hypot(yy+.5-20.5,xx+.5-20.5);print('R max promien',r[m>.2].max(),'po przesunieciu',np.hypot(yy+1-20,xx+2-20)[m>.2].max())
ys,xs=np.nonzero(m>.2);print('R srodek x,y',(xs.min()+xs.max())/2,(ys.min()+ys.max())/2,'zakres',xs.min(),xs.max(),ys.min(),ys.max())
