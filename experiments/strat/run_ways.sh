#!/bin/bash
# count of section 4 in research/designs/WIPE.md: run_ways.sh LANE(0|1)
cd ~/Projects/AXIOM; D=results/WIPE/ways; mkdir -p "$D"; i=0
for t in 1 4 30 200 1000; do for n in 8 30 100 200 400; do for a in 1 0; do i=$((i+1)); [ $((i%2)) = "$1" ] && scratch/ask/flat $n $t 201 16 $a 1 > "$D/${n}_${t}_$a.txt" 2>&1; done; done; done; true
