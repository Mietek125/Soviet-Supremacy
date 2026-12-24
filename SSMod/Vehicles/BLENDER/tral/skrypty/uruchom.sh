#!/bin/bash
# uruchom.sh <katalog renderow> <pod|gas|bron|calosc> [plik.blend]
cd "$(dirname "$0")"; "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python tral.py -- "$@" 2>&1 | grep -iE "error|traceback|line |warn" | head -20
