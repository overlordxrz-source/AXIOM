#!/bin/zsh
# After the H3-E1 grid: slot A = H3-E1b runs (48); slot B = H3-E1 mechanism checks, then the H2-E1 sizing probe.
cd "${0:A:h}/.."
P=.venv/bin/python
until grep -q "^done" results/H3E1/driver.log; do sleep 30; done
mkdir -p results/H3E1b scratch/h2e1_probe
(
  for s in 11 12 13 14 15 16; do for c in C0 C1 C2 C3 C4 C5 C6 C7; do
    $P experiments/h3e1b_tp.py run configs/h3e1b.json $c $s >> results/H3E1b/driver.log 2>&1
  done; done
  echo "done $(date)" >> results/H3E1b/driver.log
) &
(
  $P experiments/h3e1_mechanism.py configs/h3e1.json > results/H3E1/mechanism.log 2>&1
  echo "mechanism done $(date)" >> results/H3E1/driver.log
  $P experiments/h2e1_structure.py probe configs/h2e1.json B0,B1,B3,B5 > scratch/h2e1_probe/probe.log 2>&1
  echo "probe done $(date)" >> scratch/h2e1_probe/probe.log
) &
wait
