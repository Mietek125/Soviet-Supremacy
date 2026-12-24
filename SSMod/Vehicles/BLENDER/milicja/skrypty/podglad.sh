#!/bin/bash
# podglad.sh <nazwa> : buduje model i robi podglad; nazwa np. r-m-sol albo r-m-sap
cd "$(dirname "$0")"; WIN=$(pwd -W); B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; n=$1; T=${TMPDIR:-/tmp}; T=$(cygpath -m "$T"); mkdir -p rendery ../../../../Vehicles/BLENDER/milicja
S=0; [ ${n:4:3} = sap ] && S=1; Z=0; [ ${n:4:3} = bez ] && Z=1
NACJA=${n:0:1} PLEC=${n:2:1} SAPER=$S BEZ=$Z MIL=1 WYJ="$WIN/../../../../Vehicles/BLENDER/milicja/$n.blend" "$B" -b --factory-startup --python postac.py 2>&1 | grep -v Deprec | grep -i "error\|line\|OBIEKTY"
"$B" -b "../../../../Vehicles/BLENDER/milicja/$n.blend" --python podglad.py -- "$T/$n.npz" 2>&1 | grep -i "error\|line "
"$PY" -B npz_png.py "$T/$n.npz" rendery/$n
