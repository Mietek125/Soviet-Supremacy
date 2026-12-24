#!/bin/bash
# sprite.sh <klasa>-<plec>: renderuje model do plikow gry (do-gry/<nazwa>*), po dwa kierunki w osobnym procesie
cd "$(dirname "$0")"; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; n=$1; S=C:/Users/miete/AppData/Local/Temp/claude/s/229164684430/scratchpad; T=$S/spr_$n; mkdir -p "$T" do-gry; b=${n:0:1}; [ $b = x ] && b=a
./model.sh $n | grep -v OBIEKTY; export NACJA=$b PLEC=${n:6:1}
for k in 0,1 2,3 4,5; do "$B" -b "$S/rob-$n.blend" --python sprite_gry.py -- "$T" $k > "$T/log_$k.txt" 2>&1 & done; wait
grep -h -i "error\|traceback" "$T"/log_*.txt; "$PY" -B pakuj.py "$T" do-gry $n
