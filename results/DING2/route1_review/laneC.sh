#!/bin/bash
# what the reading does not measure; mirrored tasks and abcd checked at every update; untrained starts with probes
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review; N=scratch/route1_net
F=$(for s in 11 12 13 14 15 16 17 18; do for a in ab bc; do printf "$N/r_${a}_$s.pt,"; done; done); F=${F%,}
python3 $O/measure.py $O/measure.txt ${F//,/ }
python3 $O/rmove.py $O/fine.txt abd,bcd,abcd .003 21 1 $F
python3 $O/rmove.py $O/fine.txt abd,bcd .003 22 1 $F
python3 $O/rmove.py $O/fresh.txt dab,dbc .003 21 10 fresh:11,fresh:12,fresh:13,fresh:14,fresh:15,fresh:16,fresh:17,fresh:18
