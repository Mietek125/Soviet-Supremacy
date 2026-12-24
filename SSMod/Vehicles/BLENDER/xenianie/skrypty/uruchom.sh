#!/bin/bash
# uruchom.sh <pojazdy.py|bronie.py> <argumenty...>
cd "$(dirname "$0")"; "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python "$@" 2>&1 | grep -iE "error|traceback|line |warn" | head -20
