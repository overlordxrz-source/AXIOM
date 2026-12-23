#!/bin/zsh
# own5.sh FIELD NAMES ENGINE_FILES... : count first, then the arms with equal numbers remembered
cd ~/Projects/AXIOM; P=(env OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore experiments/loop3/own5.py); g=$1; shift
r=$(COUNT=1 $P $g 64 $@ | grep SHARES); echo $r; SHARES=$(echo $r | awk '{print $2","$3}') $P $g 64 $@
