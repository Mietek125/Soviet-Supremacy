#!/bin/bash
# glowa.sh <m|f>: buduje ../glowa-kaszkiet-<plec>.blend, podglad i klatki do-gry/glowa-kaszkiet-<plec>.gmz + .p16
cd "$(dirname "$0")"; export PLEC=$1; N=glowa-kaszkiet-$1; W=$(pwd -W); B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; T=$(cygpath -m "${TMPDIR:-/tmp}")/$N.npz
e() { grep -v Deprec | grep -i "error\|line \|OBIEKTY"; }
"$B" -b --factory-startup --python glowa_kaszkiet.py 2>&1 | e
"$B" -b ../$N.blend --python glowa_podglad.py -- "$W/rendery/$N.png" 2>&1 | e & "$B" -b ../$N.blend --python glowa_gry.py -- "$T" 2>&1 | e & wait
"$PY" -B glowa_pakuj.py "$T" do-gry/$N $1
