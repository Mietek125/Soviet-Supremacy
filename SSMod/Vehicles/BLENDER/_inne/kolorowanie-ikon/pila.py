exec(open('walec.py').read().split("z=B(4,17")[0])
def ob(cx,cy,R):return pol([(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a,r in R])
def pila(cx,cy,r1,r2,n):
    p=[]
    for k in range(n):
        a=360/n*k-90;p+=[(a,r1),(a+360/n*.12,r2),(a+360/n*.95,r1)]
    d=(X-cx)**2+(Y-cy)**2;z=ob(cx,cy,p)
    z&=~((d<3.6**2)&(d>1.9**2))                                    # kolnierz
    z&=~((d<(r1-1.6)**2)&(d>(r1-2.6)**2))                          # rowek przy zebach
    return z
R0=[(-180,7.6),(-163,4.6),(-146,9.4),(-122,6),(-96,13.6),(-72,6.4),(-48,11.6),(-24,5),(0,7.6)]
def ikona(cx,cy,r1,r2,n,ex,ey,s):
    z=pila(cx,cy,r1,r2,n);R=[(a,r*s) for a,r in R0];W=[(a,max(r*s*.72-1.6,1)) for a,r in R]
    g=ob(ex,ey,R);z&=~ob(ex,ey,[(a,r+1.2) for a,r in R]);z|=g&~ob(ex,ey,W)
    z&=~((Y>34.6)&(Y<37)&(X>3)&(X<38));z|=(Y>35.4)&(Y<36.4)&(X>4)&(X<38)
    return z.reshape(41,Q,41,Q).mean((1,3))
V=[(15.5,20.5,10.3,13,12,31,35.2,.85),(16,21,9.3,12.4,10,31,35.2,.8),(15,22,9,11.6,12,30.5,35.2,.95)]
rr=[]
for k,v in enumerate(V):
    m=ikona(*v);np.save('pila%d.npy'%k,m);w=np.dstack([np.full((41,41,3),255.),np.where(m<.12,0,m*255)]);p=pasek(stan1(m),(22,24));wpng('pila%d.png'%k,p);wpng('pila%d_biala.png'%k,w);rr.append(np.hstack([bg(w),bg(p)]))
A=rpng('nowe_buttons.png')
rr.append(np.hstack([bg(cell(A,99)),np.zeros((41,41,3),np.uint8)]))
wpng('z_pi.png',up(np.vstack(rr),5))
