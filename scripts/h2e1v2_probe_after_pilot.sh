#!/bin/zsh
# H2-E1 v2 sizing probe (val + train subset only, no test split), one slot, after the E004 pilot.
cd "${0:A:h}/.."
until grep -q "^pilot done" results/E004_pilot/measure.log 2>/dev/null; do sleep 30; done
.venv/bin/python experiments/h2e1_modvec.py probe configs/h2e1v2.json B0,B5 > scratch/h2e1v2_probe/probe.log 2>&1
echo "probe done $(date)" >> scratch/h2e1v2_probe/probe.log
