#!/bin/bash
# gotowe.sh u-m a-m ... : zolnierz i saper kazdej wersji -> .blend, pliki gry, porownanie z oryginalem
cd "$(dirname "$0")"
for v in "$@"; do bash model.sh $v-sol & bash model.sh $v-sap & wait %1 %2; bash sprite.sh $v-sol; bash sprite.sh $v-sap; "/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" -B pomiar.py $v-sol; "/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe" -B porownaj.py $v; done
