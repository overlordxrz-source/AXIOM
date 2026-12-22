#!/bin/zsh
# X16 gate 2: the 18 registered trainings in two nice-19 lanes, then the evaluation of seeds 0-5. Logs in results/X16/gate2/.
# Resumable: skips finished networks and evaluations. Short trainings first (2026-12-22, after an interruption; every run has its own seed, so the order cannot change a result).
cd /Users/overlord/Projects/AXIOM; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; unset X16_STANDIN X16_OUT X16_N X16_STEPS
P=/opt/homebrew/bin/python3; G=results/X16/gate2; T=$(date -u +%m%dT%H%M); mkdir -p $G results/X16/net
now() { date -u +%m-%dT%H:%M:%S; }
lane() { for job in "$@"; do s=${job%%:*}; a=${job#*:}; [ -f results/X16/net/${s}_${a}.pt ] && continue; echo "$(now) start $s $a"; nice -n 19 $P -W ignore experiments/x16/train16.py $s $a > $G/log_${s}_${a}_$T.txt 2>&1; c=$?; [ $c -ne 0 ] && { echo "$(now) crash $s $a exit $c, rerun unchanged"; nice -n 19 $P -W ignore experiments/x16/train16.py $s $a > $G/log_${s}_${a}_${T}_rerun.txt 2>&1; c=$?; }; echo "$(now) end $s $a exit $c"; done; }
evals() { for s in "$@"; do [ -f $G/eval_$s.json ] && continue; nice -n 19 $P -W ignore experiments/x16/g2.py $s > $G/evallog_${s}_$T.txt 2>&1; echo "$(now) eval $s exit $?"; done; }
lane 0:spec 1:spec 2:spec 0:varied_long 1:varied_long 2:varied_long > $G/laneA_$T.txt 2>&1 &
lane 4:spec 5:spec 3:spec 0:varied 1:varied 2:varied 3:varied 4:varied 5:varied 0:varied_none 1:varied_none 2:varied_none > $G/laneB_$T.txt 2>&1 &
wait
n=$(ls results/X16/net/*.pt | wc -l | tr -d ' '); echo "$(now) trainings done: $n networks" > $G/done_$T.txt
[ "$n" = 18 ] || { echo "$(now) STOP: expected 18 networks" >> $G/done_$T.txt; exit 1; }
evals 0 2 4 >> $G/done_$T.txt 2>&1 &
evals 1 3 5 >> $G/done_$T.txt 2>&1 &
wait; echo "$(now) evaluation done" >> $G/done_$T.txt
