#!/bin/sh
set -eu
git diff --exit-code de61515 -- research/preregistrations/AX23.md research/stamps/AX23 axiom experiments/h3e2_fit.py
sh scripts/verify_stamp.sh research/preregistrations/AX23.md research/stamps/AX23
