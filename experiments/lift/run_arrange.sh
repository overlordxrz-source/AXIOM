#!/bin/bash
# registered run ARRANGE1: run_arrange.sh ARM   (0 full, 1 no companions, 2 blind companions)
cd ~/Projects/AXIOM; cat experiments/lift/loops22.txt experiments/lift/controls.txt > scratch/all26_$1.txt; scratch/arrange scratch/all26_$1.txt - 1 $1 > results/ARRANGE/arm$1.txt 2> results/ARRANGE/arm$1.err; echo "exit $?" >> results/ARRANGE/arm$1.err
