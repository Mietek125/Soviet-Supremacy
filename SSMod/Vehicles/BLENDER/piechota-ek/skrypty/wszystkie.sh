#!/bin/bash
# wszystkie.sh: wszystkie klasy, trzy modele naraz
cd "$(dirname "$0")"; export PYTHONIOENCODING=utf8 PYTHONUTF8=1
for k in ${@:-x-rak x-las x-lsn x-ogn x-cyw u-las u-lsn u-ogn u-cyw r-ogn r-cyw r-uzb}; do echo $k-m; echo $k-f; done | xargs -P 3 -n 1 ./sprite.sh 2>&1 | grep -v "punkt glowy"
