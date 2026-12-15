#!/bin/zsh
# H3-E1 run phase (after A2): waits for tuning to finish, then 25 runs + 2 ceiling runs, at most 2 jobs at once.
cd "${0:A:h}/.."
P=.venv/bin/python; L=results/H3E1/driver.log
while pgrep -f "h3e1_hrlr.py tune" > /dev/null; do sleep 10; done
echo "tuned (runs-phase driver, A2) $(date)" >> $L
jobs_list=()
for s in 1 2 3 4 5; do for a in H T H-TP V V-TP; do jobs_list+=("configs/h3e1.json $a $s"); done; done
jobs_list+=("configs/h3e1_ceiling.json H 1" "configs/h3e1_ceiling.json T 1")
for j in "${jobs_list[@]}"; do
  while [ $(jobs -r | wc -l) -ge 2 ]; do sleep 5; done
  $P experiments/h3e1_hrlr.py run ${=j} >> $L 2>&1 &
  echo "launched $j $(date +%T)" >> $L
done
wait
echo "done $(date)" >> $L
