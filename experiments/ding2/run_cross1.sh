#!/bin/bash
# registered run CROSS1. run_cross1.sh PRACTICE(0/1) FIRST LAST
cd ~/Projects/AXIOM; O=results/DING2/cross1/p$1; mkdir -p "$O" scratch/ding2/states
for s in $(seq $2 $3); do for u in 0 1; do python3 experiments/ding2/cross.py $s "11 12 13" 2000 8000 $u $1 scratch/ding2/states > "$O/s${s}_l$u.txt" 2>&1; done; done
