#!/bin/bash
cd /private/tmp/claude-501/s/578582102183/scratchpad/review_origin1
for s in $*; do
J=""; for d in d3 d6 d2r10 d4r10 d1r20 d2r20 d1r30; do J="$J n0,0,$d,-,31:0"; done
/usr/bin/lockf -k one.lock python3 lab.py $s "$J" e0_$s.txt 2000 10
J=""; for d in d3 d6 ; do J="$J s1,0,$d,-,31:0"; done; /usr/bin/lockf -k one.lock python3 lab.py $s "$J" e1_$s.txt 2000 10
J=""; for d in d2r6 d2r10 d1r20 d2r20 d1r30; do J="$J s1,0,$d,-,31:0"; done
for p in 3 10; do PEV=20 PLR=$p /usr/bin/lockf -k one.lock python3 lab.py $s "$J" e${p}_$s.txt 2000 10; done; done
