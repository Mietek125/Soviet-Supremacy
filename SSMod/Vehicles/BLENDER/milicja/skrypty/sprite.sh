#!/bin/bash
# sprite.sh <nazwa>: buduje wersje robocza (z glowa do upadku i cienia) i renderuje do plikow gry (do-gry/<nazwa>*), kazdy kierunek w osobnym procesie
cd "$(dirname "$0")"; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; n=$1; T=$(cygpath -m "${TMPDIR:-/tmp}")/spr_$n; mkdir -p "$T" do-gry
NACJA=${n:0:1} PLEC=${n:2:1} MIL=1 ROB="$T/robocza.blend" WYJ="$T/bez.blend" "$B" -b --factory-startup --python postac.py 2>&1 | grep -v Deprec | grep -i "error\|line "
export NACJA=${n:0:1} PLEC=${n:2:1}
for k in 0,1 2,3 4,5; do "$B" -b "$T/robocza.blend" --python sprite_gry.py -- "$T" $k > "$T/log_$k.txt" 2>&1 & done; wait
grep -h -i "error\|traceback" "$T"/log_*.txt
"$PY" -B pakuj.py "$T" do-gry $n
