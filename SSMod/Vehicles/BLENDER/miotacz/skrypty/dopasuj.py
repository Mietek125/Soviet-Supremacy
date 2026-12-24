from katy import *; from ow_sprites import *
for n,m0 in (('w-a-flame',(27,0,12)),('w-a-gg',None),):
    F=read_gmz('wzor/Vehicles/%s.gmz'%n)
    best=min(((sum(np.abs(ekran(obrot(*opis(i)[:2],0)@np.array((x,0,z)))-F[i][0][2:5])[:2].sum() for i in range(36)),x,z) for x in np.arange(24,32,.5) for z in np.arange(8,18,.5))); print(n,'wylot',best)
    x,z=best[1:]
    for p in range(6):
        e=min((np.mean([np.abs(ekran(obrot(*opis(i)[:2],a)@np.array((x,0,z)))-F[i][0][2:5])[:2].sum() for i in range(36+p*30,66+p*30)]),a) for a in np.arange(-40,40.5,.5)); print(' przechyl',p,'kat',e[1],'blad',round(e[0],2))
