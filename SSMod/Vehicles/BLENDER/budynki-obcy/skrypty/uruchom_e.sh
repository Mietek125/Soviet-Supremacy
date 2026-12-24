#!/bin/bash
# uruchom_e.sh <katalog renderow> "<budynki>": rendery budynkow w stylu E, po 6 procesow; KIER ogranicza kierunki, BLEND=1 zapisuje .blend
cd "$(dirname "$0")"; echo $2 | tr ' ' '\n' | xargs -P 6 -L 1 bash -c '"/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python budynki_e.py -- $1 "$0/$1" ${BLEND:+../$1.blend} 2>&1 | grep -iE "error|traceback|line " | head -12' "$1"
