#!/bin/bash
# registered run METHOD1.  run_method1.sh SEED SEED ...
cd ~/Projects/AXIOM; O=results/DING2/method1; mkdir -p $O
for s in "$@"; do python3 experiments/ding2/joins.py $O/s$s.txt once-left:$s:3:30000 once-mid:$s:3:30000 once-left:$s:2:30000 once-mid:$s:2:30000 2>> $O/lane$1.err; done
