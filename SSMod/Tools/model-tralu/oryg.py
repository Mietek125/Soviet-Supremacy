"""oryg.py <wynik.png>: oryginalne pojazdy rosyjskie w powiekszeniu"""
import sys; from podglad import *
def vz(sym,kolo): return [wcz('wzor/Vehicles/'+x) for x in ('p-r-'+sym,kolo,'e-r-%s-comb'%sym,'c-r-%s-man'%sym)]
def poj2(z,n,bron=None):
    p,k,e,c=z; q=p[0][n][0]; nk=6 if sys.modules[__name__].KOL.get(id(z))==6 else 2
    L=[(*p,n,(0,0,0))]+[(*k,n,q[2+3*t:5+3*t]) for t in range(2,2+KOL[id(z)])]+[(*e,n,(0,0,0)),(*c,n,(0,0,0))]
    if bron: L.append((*bron,n,q[5:8]))
    return L
KOL={}
def zestaw():
    r=[]
    for s,k,n in (('heavyt','wh-r-heavtrack',2),('heavyw','wh-r-heavy',6),('mediumt','wh-r-medtrack',2)): z=vz(s,k); KOL[id(z)]=n; r.append(z)
    return r
if __name__=='__main__':
    S=dict(W=150,H=140,AX=75,AY=80); write_png(sys.argv[1],upscale(np.vstack([np.hstack([rys(poj2(z,n),**S) for n in (6,14,20,33)]) for z in zestaw()]),3))
