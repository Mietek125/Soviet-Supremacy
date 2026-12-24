#!/bin/bash
# cieniowanie.sh m|k : renderuje oficera (m) albo oficerke (k) z cieniowaniem zmierzonym na oryginalnych zolnierzach
cd "$(dirname "$0")"; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; T=$(cygpath -m "${TMPDIR:-/tmp}")/ofi_$1; mkdir -p "$T"
[ $1 = k ] && export OF_PLEC=K && F=../../../../Vehicles/BLENDER/oficer/oficerka.blend && G=kobieta/do-gry N=r-f-ofi || { F=../../../../Vehicles/BLENDER/oficer/oficer.blend; G=do-gry; N=r-m-ofi; }
for k in 0,1 2,3 4,5; do "$B" -b $F --python sprite_gry.py -- "$T" $k > "$T/log_$k.txt" 2>&1 & done; wait; grep -h -i "error" "$T"/log_*.txt; "$PY" -B pakuj.py "$T" $G $N
