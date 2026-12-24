#!/bin/bash
# two lanes; output folder must not exist yet
cd ~/Projects/AXIOM; D=results/STRAT/run1; mkdir "$D" || exit 1
a(){ for s in $1; do scratch/ask/flat 200 4 $s 16 1 2 > "$D/A_200_4_$s.txt"; scratch/ask/flat 30 200 $s 16 1 2 > "$D/A_30_200_$s.txt"; scratch/ask/flat 8 1 $s 16 1 2 > "$D/A_8_1_$s.txt"; p=$(grep '^  size' "$D/A_200_4_$s.txt" | tail -1 | sed 's/.*costs \([0-9]*\) .*/\1/'); [ -n "$p" ] && scratch/ask/flat 200 4 $s 16 1 1 5 0 1 $p > "$D/T_200_4_$s.txt"; done; }
b(){ for s in $1; do for o in 5 3 0 -1; do scratch/ask/boot2 11 $o $s 10 > "$D/B_${o}_$s.txt"; done; done; }
(a "101 102 103 104 105"; b "101 102") & (a "106 107 108 109 110"; b "103 104") & wait; echo done > "$D/done.txt"
