#!/bin/bash
# model.sh <klasa>-<plec>, np. x-las-m: buduje ../<klasa>-<plec>.blend i podglad rendery/<klasa>-<plec>*
cd "$(dirname "$0")"; n=$1; k=${n:0:5}; b=${n:0:1}; [ $b = x ] && b=a; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; T=C:/Users/miete/AppData/Local/Temp/claude/s/229164684430/scratchpad
KLASA=$k NACJA=$b PLEC=${n:6:1} ROB="$T/rob-$n.blend" WYJ="$(pwd -W)/../$n.blend" "$B" -b --factory-startup --python postac.py > $T/$n.log 2>&1; grep -v Deprec $T/$n.log | grep -i "error\|line [0-9]\|OBIEKTY" | sed "s/^/$n: /"
