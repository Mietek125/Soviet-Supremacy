from v1 import *
import sys
G=sys.argv[1];sh=[]
VAN=[i for i in range(20,160) if i not in(86,87,88,134,135)]
def ostrosc(a):                                            # jak bardzo piksel odstaje od sredniej sasiadow, wzgledem kontrastu: ostry rysunek=duzo
    a=a[5:36,5:36].astype(float);h=a[1:-1,1:-1];s=(a[:-2,1:-1]+a[2:,1:-1]+a[1:-1,:-2]+a[1:-1,2:])/4;g=np.abs(np.diff(a,axis=1))[:-1,:].ravel()
    rg=np.quantile(a,.97)-np.quantile(a,.03)+1e-6
    n=np.abs(np.diff(a,axis=1));k=n[n>.12*rg]/rg;return np.mean(k>.6) if len(k)>20 else np.nan      # udzial krawedzi pokonywanych jednym skokiem
for n in('Amer','Rus','Arab'):
    b=rpng(G+'/'+n+'/buttons.png')
    for k in(1,2):
        f=lambda i:ostrosc(cell(b,i)[:,k*41:k*41+41,3] if n=='Amer' and k==1 else cell(b,i)[:,k*41:k*41+41,1])
        e={i:f(i) for i in range(20,231) if cell(b,i)[...,3].max()>30};v=[e[i] for i in VAN if i in e];q=np.nanquantile(v,[.1,.5,.9]).round(2)
        print('Q',n,'stan',k,'oryginaly p10/50/90',q,'| 173-212 mediana',np.nanmedian([e[i] for i in range(173,213) if i in e]).round(2),'| 213-230',{i:round(float(e[i]),2) for i in range(212,231) if i in e})
    r=[bg(cell(b,i))[:,41:123] for i in(60,84,109,115,140,181,200,212)+((217,219,220,230) if n!='Rus' else (190,196,203,230))];sh.append(np.hstack(r[:6]));sh.append(np.hstack(r[6:]))
wpng('bm1.png',up(np.vstack(sh),4))
