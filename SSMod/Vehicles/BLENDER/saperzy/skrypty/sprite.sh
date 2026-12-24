#!/bin/bash
# sprite.sh <nazwa> [prob]: renderuje model do plikow gry (do-gry/<nazwa>*), po 2 kierunki w 3 procesach
cd "$(dirname "$0")"; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; n=$1; T=$(cygpath -m "${TMPDIR:-/tmp}")/spr_$n; mkdir -p "$T" do-gry
export NACJA=${n:0:1} PLEC=${n:2:1}
for k in 0,1 2,3 4,5; do "$B" -b "../../../../Vehicles/BLENDER/saperzy/$n.blend" --python sprite_gry.py -- "$T" $k > "$T/log_$k.txt" 2>&1 & done; wait
grep -h -i "error\|traceback" "$T"/log_*.txt
"$PY" -B pakuj.py "$T" do-gry $n
