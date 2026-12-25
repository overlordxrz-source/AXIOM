#!/bin/bash
# all longer programs of this review, one after the other, each through heavy.sh, each cut off after 175 s
cd ~/Projects/AXIOM; D=results/SAME_MAP_review; H=scratch/heavy.sh; A="perl -e 'alarm 175; exec @ARGV'"
run(){ n=$1; shift; $H "$n" perl -e 'alarm 175; exec @ARGV' "$@"; echo "$n exit $? $(date +%H:%M:%S)" >> $D/chain.log; }
run ode .venv/bin/python -B $D/ode_own.py $D/ode_raw.jsonl > $D/ode_own.err 2>&1
run map3 $D/map_own 3 100000 11 > $D/map3.txt
run own0 $D/lift_own 0 0 > $D/lift_own_00.txt
run own2 $D/lift_own 2 0 > $D/lift_own_20.txt
run own1 $D/lift_own 1 0 > $D/lift_own_10.txt
run all $D/gate_copy 3 8000 2 > $D/all_family_8000.txt
run own21 $D/lift_own 2 1 > $D/lift_own_21.txt
run own01 $D/lift_own 0 1 > $D/lift_own_01.txt
run map4 $D/map_own 4 20000 12 > $D/map4.txt
