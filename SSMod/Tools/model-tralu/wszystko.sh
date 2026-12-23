#!/bin/bash
# wszystko.sh <katalog renderow>: wszystkie klatki, 6 Blenderow naraz
cd "$(dirname "$0")"; R="$1"
for t in pod bron; do for o in 0 36; do OD=$o DO=$((o+36)) bash uruchom.sh "$R" $t & done; done; wait
for g in gasL gasP; do for f in 0 1 2; do for o in 0 36; do FAZA=$f OD=$o DO=$((o+36)) bash uruchom.sh "$R" $g & done; done; wait; done
