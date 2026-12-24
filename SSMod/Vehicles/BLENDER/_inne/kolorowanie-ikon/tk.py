import tomllib,re,sys
M=sys.argv[1]
d=tomllib.load(open('comm4.toml','rb'));lua=open(M+'/lua/soviet_tech.lua',encoding='utf-8').read()
C=dict((n,int(v)) for n,v in re.findall(r'^(IT_LR_\w+) = (\d+)',lua,re.M))
T={}
for n,b in re.findall(r'TECH = (IT_LR_\w+),\s*BUTTON = (\d+)',lua):T.setdefault(C[n],(n,int(b)))
t=open(M+'/Data/GameInit/technologies.txt',encoding='cp1250',errors='replace').read()
N={int(a):(re.search(r'NAME\s+"([^"]*)',b) or [0,'?'])[1]+' | '+(re.search(r'NATIONS\s+(.*)',b) or [0,'?'])[1].strip() for a,b in re.findall(r'^\s*TECHNOLOGY\s+(\d+)(.*?)(?=^\s*TECHNOLOGY\s|\Z)',t,re.S|re.M)}
used=set(x for p in d['page'] for n in('nature','american','arab','russian') for x in p[n])
B={}
for x in d['button']:
    if x['lab_tech']:B.setdefault(x['lab_tech'],[]).append((x['name'],x['icon'],x['index'] in used))
for k in sorted(set(B)|{i for i in N}|set(T)):
    print(k,N.get(k),B.get(k),'LUA',T.get(k),'' if k<73 else ('OK' if k in T and k in B and T[k][1] in[q[1] for q in B[k]] else '<<<<'))
