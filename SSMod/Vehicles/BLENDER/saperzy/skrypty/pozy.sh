#!/bin/bash
# pozy.sh <nazwa modelu, np. r-m-sol>: dopasowanie wszystkich 98 klatek, 14 procesow naraz, potem jeden plik pozy/<n-p>.json
cd "$(dirname "$0")"; n=$1; T=$(cygpath -m "${TMPDIR:-/tmp}"); rm -f dopasowanie/${n:0:3}_pozy_*.json
for k in $(seq 0 15); do SEK=${SEK:-5} bash d.sh $n pozy $k 16 $2 > "$T/poz_${n}_$k.txt" 2>&1 & done; SEK=${SEKF:-6} bash d.sh $n pozy upadek $2 > "$T/poz_${n}_upadek.txt" 2>&1 & wait
grep -h -i "error" "$T"/poz_${n}_*.txt | sort | uniq -c | head
"/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" - "$n" "$T" <<'P'
import sys, json, glob, os, re
n = sys.argv[1][:3]; D = {}; [D.update(json.load(open(f))) for f in glob.glob('dopasowanie/%s_pozy_*.json' % n)]; os.makedirs('pozy', exist_ok=True); json.dump(D, open('pozy/%s.json' % n, 'w'))
K = sorted((int(m[0]), float(m[1]), float(m[2])) for f in glob.glob(sys.argv[2]+'/poz_%s_*.txt' % sys.argv[1]) for m in re.findall(r'KL (\d+) ([\d.]+) -> ([\d.]+)', open(f).read()))
print(len(D), 'klatek, koszt', round(sum(k[1] for k in K)/len(K), 3), '->', round(sum(k[2] for k in K)/len(K), 3)); print(' '.join('%d:%.2f' % (k[0], k[2]) for k in K if k[2] > .55))
P
