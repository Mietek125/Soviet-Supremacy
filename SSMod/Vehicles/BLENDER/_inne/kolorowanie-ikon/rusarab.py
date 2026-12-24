from v1 import *
D='D:/Platformy do gier/Steam/steamapps/common/Original War/Mods/SSMod/Interface/SGUI/'
for n in('Rus','Arab'):
    o=rpng(D+n+'/Buttons_Small.png');s=o.copy();c=lambda a,i:a[i*28:i*28+28]
    P=((213,218),(214,219),(218,217),(230,213),(231,214),(232,216))
    for a,b in P:assert c(o,a)[...,3].any(),(n,a)
    for a in(230,231,232,215):c(s,a)[:]=0
    c(s,220)[:]=c(o,215)
    for a,b in P:c(s,b)[:]=c(o,a)
    wpng('small_'+n+'.png',s);assert(rpng('small_'+n+'.png')==s).all();print(n,s.shape,[i for i in range(250) if (c(s,i)!=c(o,i)).any()])
