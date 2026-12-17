#!/bin/sh
set -eu
git diff --exit-code HEAD -- research/preregistrations/AX25.md research/stamps/AX25 experiments/ax25.py experiments/ax25_score.py experiments/ax25_design.py results/AX25/design experiments/ax24.py
git diff --exit-code a15769f -- axiom experiments/ax23.py experiments/h3e2_fit.py
sh scripts/verify_stamp.sh research/preregistrations/AX25.md research/stamps/AX25
