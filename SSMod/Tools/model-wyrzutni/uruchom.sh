#!/bin/bash
# uruchom.sh <katalog renderow> [plik.blend]
cd "$(dirname "$0")"; "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python wyrzutnia.py -- "$@" 2>&1 | grep -iE "error|traceback|line |warn" | head -20
