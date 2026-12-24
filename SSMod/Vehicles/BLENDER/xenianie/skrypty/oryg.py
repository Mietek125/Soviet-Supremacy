"""oryg.py: plansza oryginalow AM/AR do porownania"""
from zloz import *
W='wzor/Vehicles/'; O=(0,0,0); S=dict(W=150,H=160,AX=75,AY=95); K=(6,10,14,20,27,33)
def poj(s,kola,e,c,n,b=None):
    p=wcz(W+'p-'+s); q=p[0][n][0]; po=lambda t:q[2+3*t:5+3*t]; L=[(*p,n,O)]
    for t,k in enumerate(kola):
        w=wcz(W+k); L.append((*w,n if len(w[0])!=576 else n,po(2+t)))
    L+=[(*wcz(W+'e-%s-%s'%(s,e)),n,O),(*wcz(W+'c-%s-%s'%(s,c)),n,O)]
    if b: L.append((*wcz(W+b),n,po(1)))
    return L
R=[('a-lw',['wh-a-lightsmall']+['wh-a-lightbig']*2,'comb','man','w-a-mmb'),('u-mediumw',['wh-u-small','wh-u-big']*2,'comb','comp','w-u-double'),('a-hovercraft',['wh-a-hoverback','wh-a-hoverfront']*2,'comb','man','w-a-lg'),('u-morphling',['wh-u-morphling']*4,'comb','man','w-u-gg'),('a-ht',['wh-a-cylinder']+['wh-a-track']*2,'comb','man','w-a-gg'),('u-heavyt',['wh-u-heavytrack']*2,'comb','comp','w-u-heavy'),('r-heavyt',['wh-r-heavtrack']*2,'comb','man',None)]
if __name__=='__main__':
    write_png('rendery/oryg.png',upscale(np.vstack([np.hstack([rys(poj(s,k,e,c,n,b),**S) for n in K]+[rys(poj(s,k,e,c,20),**S)]) for s,k,e,c,b in R]),2))
    B=['w-u-mg','w-u-lightgun','w-u-double','w-u-gg','w-u-heavy','w-u-las','w-u-dlas','w-u-rocket','w-u-srock','w-a-mmb','w-a-lg','w-a-dmg','w-a-gg','w-a-gun','w-a-flame','w-a-rocket']
    S2=dict(W=120,H=120,AX=60,AY=70); write_png('rendery/oryg_bronie.png',upscale(np.vstack([np.hstack([rys([(*wcz(W+b),n,O)],**S2) for b in B]) for n in (8,20,31)]),2))
