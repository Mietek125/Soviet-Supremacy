"""podglad.py <katalog z Vehicles*> <wynik.png>: nowy pojazd zlozony jak w grze, obok oryginal ze spychaczem"""
import sys; from zloz import *
T=sys.argv[1]; O=(0,0,0)
def zest(b,s,k,d,e='comb',c='man',k2=None): return [wcz(b+x) for x in ('p-'+s,k,'e-%s-%s'%(s,e),'c-%s-%s'%(s,c),d,k2 or k)]
def poj(Z,n,faza=0,co='pkecd'):
    p,k,e,c,d,k2=Z; q=p[0][n][0]; po=lambda t:q[2+3*t:5+3*t]; L=[]
    if 'p' in co: L.append((*p,n,O))
    if 'k' in co: L+=[(*k,n+72*faza,po(2)),(*k2,n+72*faza,po(3))]
    for z,w in ((e,'e'),(c,'c'),(d,'d')):
        if w in co: L.append((*z,n,O))
    return L
if __name__=='__main__':
    S=dict(W=170,H=150,AX=85,AY=82); st=zest('wzor/Vehicles/','r-heavyt','wh-r-heavtrack','n-doze-r-heavyt'); nw=zest(T+'/Vehicles/','r-minesweep','wh-r-minesweepl','n-trawl-r-minesweep',k2='wh-r-minesweepr'); ns=zest(T+'/Vehicles/','r-minesweep','wh-r-minesweepl','n-trawl-r-minesweep','siber','comp','wh-r-minesweepr')
    r=[np.hstack([rys(poj(z,n),**S) for n in K]) for K in ((6,1,14,18),(33,27,37,57)) for z in (st,nw)]; r.append(np.hstack([rys(poj(nw,14,0,'p'),**S),rys(poj(nw,14,0,'k'),**S),rys(poj(nw,14,0,'d'),**S),rys(poj(ns,15),**S)]))
    write_png(sys.argv[2],upscale(np.vstack(r),2))
    for t in range(5):
        for nm,z in (('stary',st),('nowy',nw)):
            F,P=z[t]; a=np.concatenate([decode(F[i])[0].ravel() for i in range(0,36,3)]); a=a[a>0]; l=P[a[a>24]]@np.array([.3,.59,.11]); print('pkecd'[t],nm,P[a[a>24]].mean(0).round(),np.percentile(l,[2,10,25,50,75,90,98]).round(),'strona %.2f'%(a<25).mean(), 'z',max(decode(F[i])[1].max() for i in range(0,72,3)))
