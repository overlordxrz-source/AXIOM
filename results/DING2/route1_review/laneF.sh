#!/bin/bash
# arm bc of route.py with 15,000 updates from the starts of the no-order networks: laneF.sh PART SEED ...
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review; P=$1; shift; mkdir -p $O/short
for s in "$@"; do
  python3 experiments/ding2/route.py train $O/short_nets_$P.txt $O/short bc:$s:5000
  python3 $O/rmove.py $O/short_moves_$P.txt dab,dbc .003 21,22 10 $O/short/r_bc_$s.pt
done
