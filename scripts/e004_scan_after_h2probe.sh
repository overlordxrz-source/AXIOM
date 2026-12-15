#!/bin/zsh
# E004 gate-3 size scan, one slot, after the H2-E1 v2 probe.
cd "${0:A:h}/.."
until grep -q "^probe done" scratch/h2e1v2_probe/probe.log 2>/dev/null; do sleep 30; done
mkdir -p results/E004_scan
.venv/bin/python experiments/e004_refusal.py measure configs/e004_scan.json scan 0 1 > results/E004_scan/measure.log 2>&1
echo "scan done $(date)" >> results/E004_scan/measure.log
