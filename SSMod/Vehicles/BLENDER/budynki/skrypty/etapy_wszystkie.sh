#!/bin/bash
# etapy_wszystkie.sh <katalog> [budynki] [etapy]: rendery wszystkich etapow, po 6 procesow Blendera naraz
cd "$(dirname "$0")"; OUT="$1"
for b in ${2:-wieza_syberyt hangar wieza_cisnien pieciokat szyby}; do for e in ${3:-B1 B2 B3 M1 M2 M3}; do echo "$b $e"; done; done | xargs -P 6 -L 1 bash -c 'a=""; [ "$1" = wieza_syberyt ] && a="3"; s=$1; case $1 in lab_*) s=lab_chemiczny; a=${1#lab_};; esac; BUD=$1 ETAP=$2 bash uruchom.sh $s.py $a "$0/$1"' "$OUT"
