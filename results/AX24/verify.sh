#!/bin/sh
set -eu
git diff --exit-code HEAD -- research/preregistrations/AX24.md research/stamps/AX24 experiments/ax24.py experiments/ax24_score.py experiments/ax23.py
git diff --exit-code a15769f -- axiom experiments/ax23.py experiments/h3e2_fit.py experiments/h3e2_orbit.py experiments/h3e2_size.py
sh scripts/verify_stamp.sh research/preregistrations/AX24.md research/stamps/AX24
