#!/bin/bash
# do_gry.sh : kopiuje sprite'y saperow do People i wpisuje je w people.txt (tylko 6 wierszy SYMBOLS w CLASS 30)
cd "$(dirname "$0")"; for v in u-m u-f a-m a-f r-m r-f; do for f in '' -fal; do for e in gmz gms fst p16; do [ -s do-gry/$v-sap$f.$e ] || { echo BRAK $v $f $e; exit 1; }; done; done; done
cp do-gry/*-sap.* do-gry/*-sap-fal.* ../../../../People/; mkdir -p kopie; cp ../../../../Data/GameInit/people.txt kopie/people_przed_saperem.txt
"/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" - <<'P'
import re
p='../../../../Data/GameInit/people.txt'; b=open(p,'rb').read(); a=re.search(rb'^[ \t]*CLASS 30\b',b,re.M).start(); z=re.search(rb'^[ \t]*CLASS 31\b',b,re.M).start()
s,n=re.subn(rb'([uar]-[mf])-sol\b',rb'\1-sap',b[a:z]); assert n==6,n; open(p,'wb').write(b[:a]+s+b[z:]); print('zmieniono',n)
P
diff kopie/people_przed_saperem.txt ../../../../Data/GameInit/people.txt
