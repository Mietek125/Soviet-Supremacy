from v1 import *
D='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/Rus/'
b=rpng(D+'buttons.png');s=rpng(D+'Buttons_Small.png');o=b.copy();q=s.copy();P=np.load('rus230.npy')
cell(b,230)[:]=P;s[230*28:231*28]=np.load('rus230s.npy')
wpng(D+'buttons.png',b);wpng(D+'Buttons_Small.png',s);wpng(D+'ikona_usuwanie_min_5_stanow.png',P)
r=rpng(D+'buttons.png');t=rpng(D+'Buttons_Small.png')
print('ZMIANY',[i for i in range(340) if (cell(r,i)!=cell(o,i)).any()],[i for i in range(250) if (t[i*28:i*28+28]!=q[i*28:i*28+28]).any()],(r==b).all(),(t==s).all())
