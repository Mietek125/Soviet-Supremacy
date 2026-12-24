import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wzory import *
def P(q): return W+'/'+q
def comp(base,head,weap,hi,ang_off=0,side=(190,30,30)):
    b=fr(P(base),3,side); L=[(b[0],b[1],0,0)]
    f=read_gmz(P(head)+'.gmz')[hi]; pal=read_p16(P(head)+'.p16',{0:side}); L.append((f[0],rgba(f,pal),0,0))
    if weap:
        w=read_gmz(P(weap)+'.gmz')[(hi+ang_off)%36]; wp=read_p16(P(weap)+'.p16',{0:side}); L.append((w[0],rgba(w,wp),f[0][2]+4,f[0][3]+4))
    return L
def stats(name,im,idx=None):
    m=im[...,3]>0; rgb=im[...,:3][m].astype(float); l=rgb@[.3,.59,.11]
    g=(im[...,:3].astype(float)@[.3,.59,.11]); mm=m[:,1:]&m[:,:-1]; loc=np.abs(np.diff(g,axis=1))[mm].mean()
    print('%-28s sr %5.1f odch %5.1f p5 %3d p50 %3d p95 %3d lokalny %4.1f rgb %s'%(name,l.mean(),l.std(),*np.percentile(l,[5,50,95]),loc,rgb.mean(0).round()))
if __name__=='__main__':
    A='Buildings/Ar/b-a-bunker/'
    it=[comp(A+'b-a-bunker_0',A+'a-a-bunker_1_0',w,h) for w in (None,'Vehicles/w-a-gun','Vehicles/w-a-rocket') for h in (0,6,12,18,24,30)]
    sheet(it,6,100,100,W+'/bunkier_zoom.png',4)
    f=read_gmz(P(A+'a-a-bunker_1_0.gmz')); print([x[0] for x in f[::6]]); print('bron',[x[0] for x in read_gmz(P('Vehicles/w-a-gun.gmz'))[:36:6]])
    for q in ('b-a-bunker/b-a-bunker_0','b-a-bunker/a-a-bunker_1_0','b-a-siberiumpower/b-a-siberiumpower_0','b-a-solarpower/b-a-solarpower_0','b-a-oilpower/b-a-oilpower_0','b-a-breastworks/b-a-breastworks_0','b-a-depot/b-a-depot_0','b-a-warehouse/b-a-warehouse_0'):
        p=P('Buildings/Ar/'+q); n=len(read_gmz(p+'.gmz')); f=read_gmz(p+'.gmz')[3]; i,d=decode(f); im=rgba(f,read_p16(p+'.p16')); im[(i<25)]=0; stats(os.path.basename(q),im); print('   kolor strony %.1f%%'%(100*((i>0)&(i<25)).sum()/(i>0).sum()),'glebia max',d.max())
    q=P(A+'b-a-bunker_0'); print('p16 1-24 oryg',read_p16(q+'.p16')[1:25:6].tolist())
