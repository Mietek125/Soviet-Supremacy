#!/bin/bash
# podglad.sh <klasa>-<plec>: buduje model i renderuje rendery/<nazwa>_widoki.png i _pozy.png
cd "$(dirname "$0")"; n=$1; ./model.sh $n; T=C:/Users/miete/AppData/Local/Temp/claude/s/229164684430/scratchpad; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"
"$B" -b "$T/rob-$n.blend" --python podglad.py -- "$T/p-$n.npz" 2>&1 | grep -i "error\|line [0-9]"; "$PY" -B npz_png.py "$T/p-$n.npz" rendery/$n
