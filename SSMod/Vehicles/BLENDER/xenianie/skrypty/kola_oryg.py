from zloz import *
W='wzor/Vehicles/'; S=dict(W=90,H=70,AX=45,AY=45); O=(0,0,0)
m=wcz(W+'wh-u-morphling'); R=[]
for blok in range(8): R.append(np.hstack([rys([(*m,blok*72+n,O)],**S) for n in (6,14,20,27,36,37,42,48,54,60,66)]))
write_png('rendery/morph.png',upscale(np.vstack(R),3))
R=[]
for k in ('wh-a-hoverfront','wh-a-hoverback','wh-a-cylinder','wh-a-track','wh-u-big'):
    w=wcz(W+k); N=len(w[0]); st=72 if N==216 else 36
    R.append(np.hstack([rys([(*w,f*st+n,O)],**S) for f in range(3) for n in (6,14,20,27)]))
write_png('rendery/kola.png',upscale(np.vstack(R),3))
