#!/bin/zsh
# two lanes, then evaluation; nothing is scored here
cd ~/Projects/AXIOM; P=(env OMP_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore experiments/x16/rescue.py); D=results/X16/rescue; mkdir -p $D
lane() { for j in $@; do a=(${(s:-:)j}); [ -f results/X16/net/${a[1]}_${a[2]}.pt ] || $P train ${a[1]} ${a[2]} > $D/log_${a[1]}_${a[2]}.txt 2>&1; echo "$(date -u +%m-%dT%H:%M:%S) $j exit $?" >> $D/done.txt; done }
lane 0-warm 1-warm 2-warm 3-warm 4-warm 5-warm & lane 0-cont 1-cont 2-cont 3-cont 4-cont 5-cont & wait
[ $(ls results/X16/net/*_warm.pt results/X16/net/*_cont.pt | wc -l) -eq 12 ] || { echo STOP: not 12 networks >> $D/done.txt; exit 1; }
for s in 0 2 4; do $P eval $s > $D/evallog_$s.txt 2>&1 & $P eval $((s+1)) > $D/evallog_$((s+1)).txt 2>&1 & wait; done; echo "evaluation done" >> $D/done.txt
