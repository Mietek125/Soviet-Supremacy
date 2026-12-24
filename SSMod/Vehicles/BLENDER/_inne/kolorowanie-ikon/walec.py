from kol import *
Q=8;g=(np.arange(41*Q)+.5)/Q;X,Y=np.meshgrid(g,g)
def pol(p):
    c=np.zeros(X.shape,bool);p=list(p)
    for (x0,y0),(x1,y1) in zip(p,p[1:]+p[:1]):
        if y0!=y1:c^=((y0>Y)!=(y1>Y))&(X<(x1-x0)*(Y-y0)/(y1-y0)+x0)
    return c
el=lambda cx,cy,a,b:((X-cx)/a)**2+((Y-cy)/b)**2<1
import math
B=lambda x0,y0,x1,y1:(X>x0)&(X<x1)&(Y>y0)&(Y<y1)
z=B(4,17,24,31)&~(B(4,17,5,18)|B(23,17,24,18)|B(4,30,5,31)|B(23,30,24,31))   # walec z przodu
for x in(6.5,11.5,16.5,21.5):                                                 # kolce gora i dol
    for w,h in((1.5,1),(.5,4)): pass
    z|=pol([(x-2,17.5),(x-.5,11),(x+.5,11),(x+2,17.5)])|pol([(x-2,30.5),(x-.5,35.6),(x+.5,35.6),(x+2,30.5)])
for r,X0 in((19,(8,13,18)),(23,(5.5,10.5,15.5,20.5)),(27,(8,13,18))):          # kolce na plaszczu
    for x in X0:
        x=round(x)
        z&=~(B(x,r+1,x+3,r+2)|B(x+1,r,x+2,r+1))
z|=B(1,23,4,25)|B(24,23,27,25)|B(1,7,2.99,25)|B(25,7,27,25)|B(1,6,27,8)        # os i rama
cx,cyb=33,35.2;R=[(-180,7.6),(-163,4.6),(-146,9.4),(-122,6),(-96,13.6),(-72,6.4),(-48,11.6),(-24,5),(0,7.6)]
gw=pol([(cx+r*math.cos(math.radians(a)),cyb+r*math.sin(math.radians(a))) for a,r in R])
wn=pol([(cx+max(r*.72-1.6,1)*math.cos(math.radians(a)),cyb+max(r*.72-1.6,1)*math.sin(math.radians(a))) for a,r in R])
wn&=~((X>30)&(X<33)&(Y>33)&(Y<34))
ot=np.zeros(X.shape,bool)
for px,py in():ot|=(X>px)&(X<px+1)&(Y>py)&(Y<py+1)
z&=~((X-cx)**2+(Y-cyb)**2<0)
z|=gw&~wn|ot|((Y>36)&(Y<37)&(X>3)&(X<39))
m=z.reshape(41,Q,41,Q).mean((1,3))
np.save('walec.npy',m)
w=np.dstack([np.full((41,41,3),255.),np.where(m<.12,0,m*255)]);wpng('walec_bialy.png',w)
k=pasek(stan1(m),(22,18));wpng('walec_pasek.png',k)
wpng('z_w.png',up(np.vstack([np.hstack([bg(w),bg(k)]),np.hstack([bg(cell(o,99)),np.zeros((41,41,3),np.uint8)])]),6))
wpng('walec_podglad.png',up(np.vstack([np.hstack([bg(w),bg(k)])]),6))
D='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Amer/'
