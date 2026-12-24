#!/bin/bash
# uruchom_etapy.sh <katalog> "<budynki>" ["<etapy>"]: rendery etapow budowy, pracy i uszkodzen (domyslnie wszystkie klatki danego budynku), 8 procesow; KIER ogranicza kierunki
cd "$(dirname "$0")"; PY="/d/Platformy do gier/Steam/steamapps/common/Blender/5.3/python/bin/python.exe"
kl() { case $1 in rozb_*|most_*) echo B1 B2 M1 M2 M3;; el_*|szyb_*|kopalnia_*|umocnienie|bunkier|wiezyczka_*) echo B1 B2 B3 M1 M2 M3;; *) echo B1 B2 M1 M1W M2 M2W M3;; esac; }
for b in $2; do for e in ${3:-$(kl $b)}; do echo $b $e; done; done | xargs -P 8 -L 1 bash -c 'ETAP=$2 "/d/Platformy do gier/Steam/steamapps/common/Blender/blender.exe" -b --factory-startup --python budynki_e.py -- $1 "$0/$1" 2>&1 | grep -iE "error|traceback|line " | sed "s/^/$1 $2: /" | head -8' "$1"
