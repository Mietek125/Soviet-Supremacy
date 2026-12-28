#!/bin/bash
# pokaz_upadek.sh <nazwa>: buduje model i renderuje duze podglady 12 klatek upadku do $TMPDIR/upadek_<nazwa>.png (gora: z boku, dol: skos)
cd "$(dirname "$0")"; n=$1; B="/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; T=$(cygpath -m "${TMPDIR:-/tmp}"); bash model.sh $n
"$B" -b modele/$n.blend --python sprite_gry.py -- "$T/pu_$n" 0 pozy $n u0 u1 u2 u3 u4 u6 u7 u8 u9 u10 u11 2>&1 | grep -i "error\|line "
"$PY" -B - "$T/pu_$n/pozy_$n.npz" "$T/upadek_$n.png" <<'P'
import sys, numpy as np; sys.path.insert(0, '.'); from ow_sprites import *
a = np.load(sys.argv[1])['a']; a = a[..., :3]*a[..., 3:]+np.array([.36, .41, .32])*(1-a[..., 3:]); r = [np.hstack(list(a[k:k+6])+[np.zeros_like(a[0])]*(6-len(a[k:k+6]))) for k in (0, 6)]; write_png(sys.argv[2], np.clip(np.vstack(r)*255, 0, 255)[::1, ::1])
P
