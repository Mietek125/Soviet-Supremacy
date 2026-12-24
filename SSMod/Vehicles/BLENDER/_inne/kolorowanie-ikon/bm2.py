from v1 import *
import sys
from math import erf
G=sys.argv[1]
S_=open('ar4.py').read();exec(S_[:S_.index("NOWE=[")])
def jadro(s):
    F=lambda t:.5*(1+erf(t/s/2**.5));k=np.array([F(d+.5)-F(d-.5) for d in(-2,-1,0,1,2)]);return k/k.sum()
def rozmyj(m,s):
    k=jadro(s);p=np.pad(m.astype(float),2,mode='edge');p=sum(k[j]*p[j:p.shape[0]-4+j] for j in range(5));return sum(k[j]*p[:,j:p.shape[1]-4+j] for j in range(5))
def dopasuj(ids,s):                                        # maska USA vs pokrycie w arabskiej
    r=[]
    for i in ids:
        u=cell(U,i)[:,41:82];m=(u[...,3]>128);q=cell(A,i)[:,s*41:s*41+41,1].astype(float);t=BG[:,s*41:s*41+41,1].astype(float)
        c=np.clip((q-t)/(KOL[s][:,1][:,None]-t+1e-6),-.3,1.4);bst=max(((np.roll(m,(dy,dx),(0,1))[4:37,4:37]*c[4:37,4:37]).sum()/np.sqrt((c[4:37,4:37]**2).sum()*m.sum()),dy,dx) for dy in range(-3,5) for dx in range(-3,5))
        M=np.roll(m,bst[1:],(0,1));b=min((np.sqrt(((rozmyj(M,x)-c)[5:36,5:36]**2).mean()),x) for x in np.arange(.1,1.01,.05));r.append((i,bst[0],b[1],b[0]))
    return r
for s in(0,1,2,4):
    d=[x for x in dopasuj([183,184,185,186,187,188,191,192,193,194,195,199,200,205,206,207,210,211,177,180],s) if x[1]>.9]
    print('Q stan',s,'dopasowanych',len(d),'sigma mediana',np.median([x[2] for x in d]).round(2) if d else None,[(x[0],round(float(x[2]),2),round(float(x[3]),2)) for x in d])
