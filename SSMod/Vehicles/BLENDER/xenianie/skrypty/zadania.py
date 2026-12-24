"""zadania.py [krok]: lista polecen renderu wszystkich klatek do rendery/klatki (dla xargs)"""
import sys; from opisy import *; from opisy_broni import *; from katy import ILE
co=int(sys.argv[1]) if len(sys.argv)>1 else 1; o=[]
def d(sk,arg,n,blok=0,dz=36):
    for a in range(0,n,dz if co==1 else 999): o.append((n if co>1 else min(dz,n-a),'BLOK=%d CO=%d OD=%d DO=%d bash uruchom.sh %s -- rendery/klatki %s'%(blok,co,a,min(n,a+(dz if co==1 else 999)),sk,arg)))
for p in KOLA:
    for t in ('pod',)+SILNIKI[p]+('man','comp'): d('pojazdy.py',p+' '+t,72)
for k in ('x-small','x-big','x-med','x-fan','x-prop','x-halftrack','x-heavytrack'):
    for b in range(3): d('pojazdy.py','lw '+k,36 if k in ('x-small','x-big','x-med') else 72,b,72)
for b in range(11): d('pojazdy.py','lw x-morph',72 if b<5 else 36,b,72)
d('pojazdy.py','lw x-rem',36,0,72)
for b,r in RODZAJ.items(): d('bronie.py',b,ILE[r],0,72)
print('\n'.join(x for _,x in sorted(o,key=lambda q:-q[0])))
