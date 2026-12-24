#!/bin/bash
# registered run DEPTH1.  run_depth1.sh SEED SEED ...
cd ~/Projects/AXIOM; O=results/DING2/depth/reg; mkdir -p $O
for s in "$@"; do python3 experiments/ding2/depth.py $O/s$s.txt a5:$s:.1:.003:rec:1:256:15000 a5:$s:.1:.003:rec:3:256:15000 a5:$s:.1:.001:ff:3:256:15000 a5:$s:.1:.003:once:3:256:15000 a5:$s:.1:.003:rec:1:768:15000 a5:$s:.1:.003:rec:1:256:45000 a5:$s:.1:.001:sumpos:1:256:15000 a5:$s:.1:.001:sumpos:3:256:15000 a4z5:$s:.1:.003:rec:1:256:15000 a4z5:$s:.1:.003:rec:3:256:15000 2>> $O/lane$1.err; done
