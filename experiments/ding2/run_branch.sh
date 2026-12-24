#!/bin/bash
# run_branch.sh OUTDIR "UPDATES" COPIES "TRUNKS of lane 1" "TRUNKS of lane 2"
cd ~/Projects/AXIOM
l(){ for s in $1; do for u in $U; do python3 experiments/ding2/branch.py $s $u $C 8000 > "$O/U${u}_$s.txt" 2>&1; done; done; }
O=$1; U=$2; C=$3; l "$4" & l "$5" & wait; ls "$O" | wc -l
