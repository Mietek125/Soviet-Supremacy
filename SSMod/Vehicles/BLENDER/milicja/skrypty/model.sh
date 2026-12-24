#!/bin/bash
# model.sh <nazwa>: tylko buduje ../../../../Vehicles/BLENDER/milicja/<nazwa>.blend
cd "$(dirname "$0")"; n=$1; S=0; [ ${n:4:3} = sap ] && S=1; Z=0; [ ${n:4:3} = bez ] && Z=1; mkdir -p ../../../../Vehicles/BLENDER/milicja
NACJA=${n:0:1} PLEC=${n:2:1} SAPER=$S BEZ=$Z MIL=1 WYJ="$(pwd -W)/../../../../Vehicles/BLENDER/milicja/$n.blend" "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python postac.py 2>&1 | grep -v Deprec | grep -i "error\|line\|OBIEKTY"
