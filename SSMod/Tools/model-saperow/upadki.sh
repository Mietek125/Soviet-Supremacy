#!/bin/bash
# upadki.sh u-m a-m ... : dokladniejsze dopasowanie klatek upadku (dwa starty na klatke), wersje rownolegle
cd "$(dirname "$0")"; for v in "$@"; do SEK=9 bash d.sh $v-sol pozy upadek > dopasowanie/upadek_$v.txt 2>&1 & done; wait
for v in "$@"; do "/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" -c "
import json; p = 'pozy/$v.json'; d = json.load(open(p)); d.update(json.load(open('dopasowanie/${v}_pozy_upadek.json'))); json.dump(d, open(p, 'w'))"; tail -3 dopasowanie/upadek_$v.txt; done
