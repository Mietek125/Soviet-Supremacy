#!/bin/bash
# uruchom_glowice.sh <katalog>: obrotowe glowice bunkra i wiezyczek, 3 stany po 36 katow (GLOW 0-5 x 6 kierunkow)
cd "$(dirname "$0")"; for b in bunkier wiezyczka_auto wiezyczka_zdalna; do for e in M1 M2 M3; do for j in 0 1 2 3 4 5; do echo $b $e $j; done; done; done | xargs -P 8 -L 1 bash -c 'GLOW=$3 ETAP=$2 "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python budynki_e.py -- $1 "$0/$1/g$3" 2>&1 | grep -iE "error|traceback|line " | sed "s/^/$1 $2 $3: /" | head -8' "$1"
