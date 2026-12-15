#!/bin/zsh
# E004 gate-2 pilot (V=40), one slot, after the H3-E1 ceiling reruns finish.
cd "${0:A:h}/.."
until grep -q "^ceiling done" results/H3E1/driver.log; do sleep 30; done
mkdir -p results/E004_pilot
.venv/bin/python experiments/e004_refusal.py measure configs/e004_pilot.json pilot 0 1 > results/E004_pilot/measure.log 2>&1
echo "pilot done $(date)" >> results/E004_pilot/measure.log
