# Jednorazowo: przywraca Calliope z kopii i zostawia bron 108 pod technologia 71.
import os, re, hashlib
K='Vehicles/BLENDER/wyrzutnia/skrypty/kopie/'; K2='Vehicles/BLENDER/wyrzutnia/skrypty/kopie2/'
rd=lambda p:open(p,'rb').read()
out={}
def z_kopii(p): out[p]=rd(K+p)
for p in ['Data/GameInit/custom_upgrades.txt','Data/GameInit/tech-knowledge.txt','Data/GameInit/technologies.txt',
 'Data/GameInit/TechNames.wri','Data/GameInit/#POL/TechNames.wri','Texts/LangEng.wri','Texts/LangPOL.wri',
 'campaigns/Hints.wri','campaigns/#pol/Hints.wri','Libraries/Soviet_HintSystem.src','lua/soviet_ranges.lua','lua/soviet_tech.lua']: z_kopii(p)
def raz(b,a,c):
    assert b.count(a)==1,(a,b.count(a)); return b.replace(a,c)
# vehicles: caly blok 102 z kopii + blok 108 z obecnego pliku
v='Data/GameInit/vehicles.txt'; now=rd(v); old=rd(K+v)
s=now.index(b'      WEAPON_TYPE  108'); e=now.index(b'\tEND_OF_WEAPONS',s); blok=raz(now[s:e],b'TECHNOLOGY 92',b'TECHNOLOGY 71')
out[v]=raz(old,b'\tEND_OF_WEAPONS',blok+b'\tEND_OF_WEAPONS')
# technologia 71 takze dla USA
t='Data/GameInit/technologies.txt'; i=out[t].index(b'NAME "Advanced rocketry"'); j=out[t].index(b'NATIONS 0 0 1',i); assert j-i<60
out[t]=out[t][:j]+b'NATIONS 1 0 1'+out[t][j+13:]
c='lua/CommPanel/commpanel.lua'; out[c]=raz(rd(c),b'[272] = { [1] = {40,92},   ',b'[272] = { [1] = {40,92,71},')
# zmienne SAIL
g='Libraries/Soviet_GlobalVars.src'; b=rd(K+g)
b=raz(b,b'us_calliope_rocketry, us_siberite_gun',b'us_calliope_rocketry, us_long_rocket, us_siberite_gun')
l=re.search(rb'us_long_rocket +:= 108;\r\n',rd(g)).group(0); n=rd(g).split(b'\r\n'); k=n.index(l[:-2]); prev=n[k-1]+b'\r\n'
out[g]=raz(b,prev,prev+l)
# nazwy broni: linia 108 dopisana do kopii
for p in ['Data/GameInit/VehicleNames.wri','Data/GameInit/#POL/VehicleNames.wri']:
    o=rd(K+p); w=rd(p); assert o[:2]==w[:2]==b'\xff\xfe'
    ol=o[2:].decode('utf-16-le').split('\r\n'); wl=w[2:].decode('utf-16-le').split('\r\n')
    d=[x for x in wl if x not in ol]; assert len(d)==1; k=wl.index(d[0]); q=ol.index(wl[k-1]); ol.insert(q+1,d[0])
    out[p]=b'\xff\xfe'+'\r\n'.join(ol).encode('utf-16-le')
for p,b in out.items():
    os.makedirs(os.path.dirname(K2+p),exist_ok=True)
    if not os.path.exists(K2+p): open(K2+p,'wb').write(rd(p))
for p,b in out.items(): open(p,'wb').write(b); print('ok',p)
