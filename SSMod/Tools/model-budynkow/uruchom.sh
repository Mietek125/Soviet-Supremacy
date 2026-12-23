#!/bin/bash
# uruchom.sh <skrypt.py> <argumenty skryptu...>
cd "$(dirname "$0")"; "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python "$1" -- "${@:2}" 2>&1 | grep -iE "error|traceback|line |warn" | head -20
