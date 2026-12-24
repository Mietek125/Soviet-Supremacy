#!/bin/bash
# uruchom.sh <katalog> [style] [budynki]: rendery wariantow stylu, rownolegle; KIER=0 ogranicza kierunki
cd "$(dirname "$0")"; for s in ${2:-A B C}; do for b in ${3:-magazyn fabryka}; do echo "$s $b"; done; done | xargs -P 3 -L 1 bash -c '"/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python style.py -- $1 $2 "$0/$1_$2" ${BLEND:+../styl_$1_$2.blend} 2>&1 | grep -iE "error|traceback|line " | head -12' "$1"
