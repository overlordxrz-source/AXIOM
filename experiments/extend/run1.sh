#!/bin/bash
# EXTEND1 as registered. Two jobs at once. Output only into results/EXTEND/run1 (never overwritten).
cd "$(dirname "$0")/../.."; O=results/EXTEND/run1; mkdir -p $O; X=scratch/ask/extend1; c++ -O3 -march=native -std=c++17 -o $X experiments/extend/extend.cpp || exit 1
r(){ [ -e $O/$1_$2_$3.txt ] || $X $1 $2 $3 $4 1000000 > $O/$1_$2_$3.txt; echo "$(date +%T) $*" >> $O/log.txt; }
(r 2 11 1000 100; r 2 0 1000 60; r 2 7 1000 60; r 1 0 1000 60; r 1 5 1000 60; r 1 10 1000 60; r 3 5 1000 60; r 3 11 1000 60) &
(r 2 11 1100 100; r 2 9 1000 60; r 2 13 1000 60; r 2 5 1000 60; r 1 3 1000 60; r 1 7 1000 60; r 3 7 1000 60) & wait; echo "$(date +%T) done" >> $O/log.txt
