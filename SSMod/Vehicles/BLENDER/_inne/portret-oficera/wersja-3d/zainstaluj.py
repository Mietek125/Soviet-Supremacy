"""Mundur oficera (czesc SATY "Ruofi") do zestawow male i female.
1. blender -b oficer.blend --python renderuj_portret.py -- <kat>/m_ -20 7 .545 0 1.40     (kobieta: <kat>/k_ ... .47)
2. python -B zainstaluj.py <kat>       zapisuje sat/Ruofi_s01, Ruofi_s02, wpis w cmp (raz) i podglad/"""
import sys,os; HE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HE); from comp import *
R=HE+'/../../../../..'; B=[(0x2F4643,85),(0x53748A,100),(0x6F8DB0,85),(0x202D77,85)]
for sx,l,ox,oy in(('male','m',-1,17),('female','k',-1,8)):
    f,g=make(f'{sys.argv[1]}/{l}_r.npz',-20,7); ref={}
    for n,a in((1,g),(2,f)):
        q,(x,y)=crop(a); ref[n]=(x-a.shape[1]//2+ox,y-a.shape[0]//2+oy); q=q[:max(24,19+15-ref[n][1])]    # ponizej dolu portretu tylko zapas
        assert not((q>0)&(q&63==0)).any(); save(f'{R}/{sx}/sat/Ruofi_s0{n}',q)
    e='\r\n'.join(['    COMP Ruofi','      SOURCE Tools\\portret-oficera\\','      CETNOST 10','      PICFILE 1 Ruofi_s01','      PICFILE 2 Ruofi_s02']+[f'      REF {n}   {x} {y}' for n,(x,y) in ref.items()]+['      VL 1 0','      VL 2 0','      VL 3 100','    END_OF_COMP',''])
    p=f'{R}/{sx}/cmp'; t=open(p,encoding='latin-1',newline='').read()
    i=t.index('  TYP SATY'); j=t.index('  END_OF_TYP',i); s=t[i:j]
    if '    COMP Ruofi\r\n' in s: s=s[:s.index('    COMP Ruofi\r\n')]     # zawsze ostatnia, numery innych ubran bez zmian
    open(p,'w',encoding='latin-1',newline='').write(t[:i]+s+e+t[j:])
    P=Pak(f'{R}/{sx}'); G=[q for q in gallery(R+'/Gallery/ru.xgl') if q['pak']==sx]; G=(G[:3]+G[4:])[:6]; o=[]
    N=list(P.t['KRKY']['comp']); print(sx,ref,[P.img('SATY','Ruofi',n).shape for n in(1,2)])
    for i,q in enumerate(G): o.append(render(P,dict(q,SATY=dict(q['SATY'],c='Ruofi',b=B))))
    png(f'{HE}/podglad/{sx}.png',sheet(o,3,3)); png(f'{HE}/podglad/{sx}_jak_w_grze.png',sheet([o_.reshape(100,2,80,2,3).mean((1,3)) for o_ in o],6,1))
