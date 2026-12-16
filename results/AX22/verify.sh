#!/bin/sh
set -eu
git diff --exit-code de61515 -- research/preregistrations/AX22.md research/stamps/AX22 research/stamps/AX20_manifest.sha256 research/stamps/AX20_close results/AX20 results/AX21 experiments/ax20.py
git diff --exit-code 8b3b69d -- experiments/ax17_hrlr.py experiments/ax13_dose.py experiments/h3e* axiom configs
sh scripts/verify_stamp.sh research/preregistrations/AX22.md research/stamps/AX22
sh scripts/verify_stamp.sh research/stamps/AX20_manifest.sha256 research/stamps/AX20_close
shasum -a 256 -c research/stamps/AX20_manifest.sha256
