#!/bin/bash
# upadek.sh <nazwa>: renderuje tylko 12 klatek upadku (do-gry/<nazwa>-fal*)
cd "$(dirname "$0")"; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; n=$1; T=$(cygpath -m "${TMPDIR:-/tmp}")/upd_$n; mkdir -p "$T" do-gry
export OF_KL=86,87,88,89,90,91,92,93,94,95,96,97 NACJA=${n:0:1} PLEC=${n:2:1}
for k in 0,1 2,3 4,5; do "$B" -b "modele/$n.blend" --python sprite_gry.py -- "$T" $k > "$T/log_$k.txt" 2>&1 & done; wait
grep -h -i "error\|traceback" "$T"/log_*.txt
"$PY" -B pakuj.py "$T" do-gry $n
