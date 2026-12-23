#!/bin/bash
# model.sh <nazwa>: tylko buduje modele/<nazwa>.blend
cd "$(dirname "$0")"; n=$1; S=0; [ ${n:4:3} = sap ] && S=1; Z=0; [ ${n:4:3} = bez ] && Z=1; mkdir -p modele
NACJA=${n:0:1} PLEC=${n:2:1} SAPER=$S BEZ=$Z WYJ="$(pwd -W)/modele/$n.blend" "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python postac.py 2>&1 | grep -v Deprec | grep -i "error\|line\|OBIEKTY"
