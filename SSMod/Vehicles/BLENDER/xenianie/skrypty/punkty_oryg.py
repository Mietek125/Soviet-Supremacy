"""punkty zaczepienia oryginalow w ukladzie modelu (x przod, y lewo, z gora) i obrys"""
from katy import *; from zloz import *; import glob
for s in ('u-lw','u-mediumw','u-mediumt','u-heavyt','u-morphling','a-lw','a-hovercraft','a-mw','a-ht','r-heavyt'):
    f=read_gmz('wzor/Vehicles/p-%s.gmz'%s); o=[]
    for k in range(6):
        A=[];y=[]
        for i in range(36):
            t=math.radians(60-10*i);c,q=math.cos(t),math.sin(t); A+=[[c,-q,0],[-q*KY,-c*KY,-KZ],[0,0,GLEB]]; y+=f[i][0][2+3*k:5+3*k]
        W,r,_,_=np.linalg.lstsq(np.array(A),np.array(y,float),rcond=None); o.append(tuple(float(v) for v in W.round(1)))
    b=f[6]; b2=f[15]; print(s,'glowa',o[0],'bron',o[1],'kola',o[2:],'bok w/h',f[6][1:3],'od',f[6][0][:2],'przod',f[15][1:3])
for b in ('w-u-heavy','w-u-gg','w-a-flame','w-a-dmg','w-u-rocket','w-u-las','w-u-srock'):
    f=read_gmz('wzor/Vehicles/%s.gmz'%b); d=decode(f[6])[1]; print(b,f[6][0][:2],f[6][1:3],'glebia',d[d>0].min(),d.max())
S=dict(W=60,H=60,AX=30,AY=38); m=wcz('wzor/Vehicles/wh-u-morphling')
write_png('rendery/morph2.png',upscale(np.hstack([rys([(*m,360+36*b+6,(0,0,0))],**S) for b in range(6)]),5))
