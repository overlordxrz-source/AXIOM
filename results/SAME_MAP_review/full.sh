#!/bin/bash
cd ~/Projects/AXIOM/results/SAME_MAP_review
for f in 2 1 0; do ./gate_copy $f 100000 1 > full_$f.txt; done
