#!/bin/sh
set -eu
git diff --exit-code 39789eb -- research/preregistrations/AX19.md research/stamps/AX19
git diff --exit-code 8b3b69d -- experiments/ax17_hrlr.py experiments/ax13_dose.py experiments/h3e* axiom configs research/stamps/AX17_manifest.sha256 research/stamps/AX17_close
sh scripts/verify_stamp.sh research/preregistrations/AX19.md research/stamps/AX19
sh scripts/verify_stamp.sh research/stamps/AX17_manifest.sha256 research/stamps/AX17_close
shasum -a 256 -c research/stamps/AX17_manifest.sha256
