#!/bin/bash
cd /private/tmp/claude-501/s/578582102183/scratchpad/review_origin1
DS="d2 d4 d8 d4r2 d1r3 d2r3 d4r3 d1r6 d2r6 d4r6 d1r10 d2r10"
J=""; for w in "n0,0" "s1,0"; do for d in $DS; do J="$J $w,$d,-,31:0"; done; done
/usr/bin/lockf -k one.lock python3 lab.py $1 "$J" dev$1.txt 2000 25
J=""; for d in d4 d1r3 d2r3 d4r3 d1r6 d2r6; do J="$J s1,0,$d,-,31:0"; done
PLR=3 /usr/bin/lockf -k one.lock python3 lab.py $1 "$J" devp3_$1.txt 2000 25
