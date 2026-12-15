#!/bin/zsh
# H2-E1 v2 confirmatory runs: 7 arms x seeds 1-10, at most 2 heavy jobs machine-wide (H3-E1b counts).
# Waits for tuning to finish. Skips runs whose log has a "final" line; refuses to touch partial logs (record them).
cd "${0:A:h}/.."
LOG=results/H2E1v2/driver.log
until grep -q "tune done" $LOG; do sleep 60; done
heavy() { pgrep -f "h2e1_modvec.py run|h3e1b_tp.py run|h3e1_hrlr.py run" | wc -l | tr -d ' '; }
echo "runs start $(date)" >> $LOG
for seed in 1 2 3 4 5 6 7 8 9 10; do
  for arm in B0 B0L B0mv B1 B2 B3 B5; do
    f=results/H2E1v2/run_${arm}_s${seed}.jsonl
    if [ -f $f ]; then
      if grep -q '"final"' $f; then continue; else echo "PARTIAL $f left in place, not rerun $(date)" >> $LOG; continue; fi
    fi
    while [ $(heavy) -ge 2 ]; do sleep 30; done
    .venv/bin/python experiments/h2e1_modvec.py run configs/h2e1v2.json $arm $seed >> results/H2E1v2/runs.log 2>&1 &
    sleep 5
  done
done
while [ $(pgrep -f "h2e1_modvec.py run" | wc -l | tr -d ' ') -gt 0 ]; do sleep 30; done
echo "runs done $(date)" >> $LOG
