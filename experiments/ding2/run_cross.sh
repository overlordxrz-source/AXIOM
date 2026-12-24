#!/bin/bash
# run_cross.sh OUTDIR "SPLITS" DIRECT CAP "LUCKS" "STATES lane 1" "STATES lane 2"
cd ~/Projects/AXIOM; O=$1; SP=$2; DI=$3; CA=$4; LU=$5
l(){ for s in $1; do for u in $LU; do python3 experiments/ding2/cross.py $s "$SP" $DI $CA $u > "$O/s${s}_l$u.txt" 2>&1; done; done; }
l "$6" & l "$7" & wait; grep -hc CELL "$O"/*.txt | paste -sd+ - | bc
