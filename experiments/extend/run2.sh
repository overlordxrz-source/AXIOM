#!/bin/bash
# EXTEND2 as registered. At most two jobs. Never overwrites.
cd "$(dirname "$0")/../.."; O=results/EXTEND/helper_or_order/run; mkdir -p $O; X=scratch/ask/decomp2; c++ -O3 -march=native -std=c++17 -o $X experiments/extend/decomp.cpp || exit 1
r(){ [ -e $O/$1_$4_$5_$2.txt ] || $X $1 $2 $3 $4 $5 12 > $O/$1_$4_$5_$2.txt; echo "$(date +%T) $*" >> $O/log.txt; }
(r 11 3000 100 300000 80; r 0 3000 60 300000 80; r 11 3000 100 100000 80) & (r 11 3100 100 300000 80; r 11 3100 100 100000 80; r 11 3000 100 1000000 80) & wait; echo "$(date +%T) done" >> $O/log.txt
