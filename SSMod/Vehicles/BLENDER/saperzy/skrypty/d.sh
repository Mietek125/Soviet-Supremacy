B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; "$B" -b ../../../../Vehicles/BLENDER/saperzy/$1.blend --python dopasuj.py -- "${@:2}" 2>&1 | grep -v "^Blender\|Read\|^$"
