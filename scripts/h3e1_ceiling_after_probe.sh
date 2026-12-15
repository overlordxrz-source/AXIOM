#!/bin/zsh
# Rerun the two H3-E1 ceiling runs (A1.2/A2.5) that crashed on a missing folder; one slot, after the H2-E1 probe.
cd "${0:A:h}/.."
P=.venv/bin/python; L=results/H3E1/driver.log
until grep -q "^probe done" scratch/h2e1_probe/probe.log 2>/dev/null; do sleep 30; done
for a in H T; do
  echo "ceiling rerun launched $a 1 $(date +%T)" >> $L
  $P experiments/h3e1_hrlr.py run configs/h3e1_ceiling.json $a 1 >> $L 2>&1
done
echo "ceiling done $(date)" >> $L
