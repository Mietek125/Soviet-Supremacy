#!/bin/bash
# uruchom.sh <katalog renderow> <pod|gas|comb|siber|tesla|man|comp|calosc> [plik.blend]
cd "$(dirname "$0")"; "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python czolg.py -- "$@" 2>&1 | grep -iE "error|traceback|line |warn" | head -20
