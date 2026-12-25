#!/bin/bash
# transfers and second joins of the networks without an order of practice: laneE.sh SEED ...
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review; F=$(for s in "$@"; do echo $O/net/r_same_$s.pt; done)
python3 $O/measure.py $O/measure_same.txt $F
python3 $O/rmove.py $O/same_moves.txt dab,dbc .003 21,22 10 $(echo $F | tr ' ' ',')
