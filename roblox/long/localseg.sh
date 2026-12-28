#!/bin/bash
# render segments locally with 4 processes: ./localseg.sh 13 17 ...
cd "$(dirname "$0")"; N=11990
N=$(node -e "console.log(Math.floor(JSON.parse(require('fs').readFileSync('timing.json')).total*30))")
for s in "$@"; do a=$((N*s/18)); b=$((N*(s+1)/18)); for k in 0 1 2 3; do node render.js range $a $b $k 4 out/L$s & done; wait; echo seg $s $a $b $(ls out/L$s | wc -l) $(date -u +%T); done
