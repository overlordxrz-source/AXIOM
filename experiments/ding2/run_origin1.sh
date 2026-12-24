#!/bin/bash
# registered run ORIGIN1.  run_origin1.sh FIRST LAST STEP
cd ~/Projects/AXIOM; O=results/DING2/origin1; mkdir -p $O
D=21:0; J=""
for a in "s1,s1,keep" "s2,s2,keep" "s1,s2,keep" "s2,s1,keep" "s1,0,keep" "s2,0,keep" "s1,s1,v6" "s2,s2,v6" "s1,0,k30" "s2,0,k30" "s1,0,d4" "s2,0,d4" "n0,0,d4"; do J="$J $a,-,$D"; done
for s in $(seq $1 $3 $2); do python3 experiments/ding2/origin.py $s "$J" $O/o$s.txt 2000 2>> $O/lane$1.err; done
