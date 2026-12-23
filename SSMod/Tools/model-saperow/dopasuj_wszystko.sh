#!/bin/bash
# dopasuj_wszystko.sh u-m a-m ... : pelne dopasowanie wskazanych wersji od zera
cd "$(dirname "$0")"
for v in "$@"; do n=$v-sol; echo "== $v"; rm -f dopasowanie/${v}_*; "/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" -c "import json; d = json.load(open('pozy/r-m.json')); json.dump({k: w for k, w in d.items() if int(k) < 86}, open('pozy/$v.json', 'w'))"; bash model.sh $n; bash d.sh $n sylwetka | tail -1; bash model.sh $n; SEK=5 bash pozy.sh $n; bash model.sh $n; bash d.sh $n sylwetka | tail -1; bash model.sh $n; SEK=6 bash pozy.sh $n; bash model.sh $n; done
