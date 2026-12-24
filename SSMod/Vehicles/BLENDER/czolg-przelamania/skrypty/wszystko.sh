#!/bin/bash
# wszystko.sh <katalog renderow>: wszystkie klatki, 4 Blendery naraz
cd "$(dirname "$0")"; { for t in pod comb siber tesla man comp; do echo "$t 0 0 36"; echo "$t 0 36 72"; done; for f in 0 1 2; do echo "gas $f 0 36"; echo "gas $f 36 72"; done; } | xargs -P 4 -L1 bash -c 'FAZA=$2 OD=$3 DO=$4 bash uruchom.sh "$0" $1' "$1"
