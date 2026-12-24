#!/bin/bash
# registered run BLOCK1.  run_block1.sh SEED SEED ...
cd ~/Projects/AXIOM; O=results/DING2/block1; mkdir -p $O
for s in "$@"; do python3 experiments/ding2/block1.py $O/s$s.txt 3:$s 4:$s 5:$s 2>> $O/lane$1.err; done
