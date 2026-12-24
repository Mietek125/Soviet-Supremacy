#!/bin/bash
# etapy.sh <katalog> "<budynki>" ["<etapy>"]: rendery wszystkich klatek, 4 procesy Blendera naraz (karta jest wspolna z innymi pracami)
cd "$(dirname "$0")"; for b in $2; do for e in ${3:-B1 B2 M1 M1W M2 M2W M3}; do echo $b $e; done; done | xargs -P 4 -L 1 bash -c 'ETAP=$2 "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python render.py -- $1 "$0/$1" 2>&1 | grep -iE "error|traceback|line " | sed "s/^/$1 $2: /" | head -8' "$1"
