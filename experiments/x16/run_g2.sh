#!/bin/zsh
# X16 gate 2: the 18 registered trainings in two nice-19 lanes, then the evaluation of seeds 0-5. Logs in results/X16/gate2/.
cd /Users/overlord/Projects/AXIOM; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; unset X16_STANDIN X16_OUT X16_N X16_STEPS
P=/opt/homebrew/bin/python3; G=results/X16/gate2; mkdir -p $G results/X16/net
lane() { for job in "$@"; do s=${job%%:*}; a=${job#*:}; [ -f results/X16/net/${s}_${a}.pt ] && continue; echo "$(date -u +%H:%M:%S) start $s $a"; nice -n 19 $P -W ignore experiments/x16/train16.py $s $a > $G/log_${s}_${a}.txt 2>&1 || { echo "crash $s $a, rerun unchanged"; nice -n 19 $P -W ignore experiments/x16/train16.py $s $a > $G/log_${s}_${a}_rerun.txt 2>&1; }; echo "$(date -u +%H:%M:%S) end $s $a $?"; done; }
lane 0:varied_long 1:varied_long 2:varied_long 0:spec 1:spec 2:spec > $G/laneA.txt 2>&1 &
lane 3:spec 4:spec 5:spec 0:varied 1:varied 2:varied 3:varied 4:varied 5:varied 0:varied_none 1:varied_none 2:varied_none > $G/laneB.txt 2>&1 &
wait
n=$(ls results/X16/net/*.pt | wc -l); echo "$(date -u +%H:%M:%S) trainings done: $n networks" >> $G/laneA.txt
for s in 0 2 4; do nice -n 19 $P -W ignore experiments/x16/g2.py $s > $G/evallog_$s.txt 2>&1; done &
for s in 1 3 5; do nice -n 19 $P -W ignore experiments/x16/g2.py $s > $G/evallog_$s.txt 2>&1; done &
wait; echo "$(date -u +%H:%M:%S) evaluation done" >> $G/laneA.txt
