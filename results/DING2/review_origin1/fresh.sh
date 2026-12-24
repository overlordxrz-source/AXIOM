#!/bin/bash
cd /private/tmp/claude-501/s/578582102183/scratchpad/review_origin1; L="/usr/bin/lockf -k one.lock python3 lab.py"; D="-,31:0"
for s in $*; do
$L $s "n0,0,d4,$D n0,0,d6,$D n0,0,d2r20,$D s1,0,d4,$D s1,0,d2r10,$D" f1_$s.txt 2000 10
PEV=20 PLR=10 $L $s "s1,0,d1r20,$D" f10_$s.txt 2000 10
$L $s "n0,0,keep,$D s1,s1,keep,$D" fk_$s.txt 8000 10
done
