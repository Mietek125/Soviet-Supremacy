#!/bin/bash
# plansze.sh: sklada zblizenia z rendery/duze
cd "$(dirname "$0")"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"; R=rendery/duze/duzy_
"$PY" arkusz.py rendery/ark_poj.png 4 $(for p in lw mh morph ht heavyt; do echo ${R}${p}_calosc_przod.png ${R}${p}_calosc_tyl.png; done)
"$PY" arkusz.py rendery/ark_br.png 5 $(for b in qmg dlg dgun dgg tgun dlas dflame rocket radmort art; do echo ${R}w_${b}_przod.png; done)
