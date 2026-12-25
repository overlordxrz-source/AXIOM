#!/bin/bash
# transfers: replay with data seed 21 (main 32), then 22; then the four networks of the METHOD1 reviewer
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review; N=scratch/route1_net; M=scratch/ding2/method1_review_weights
F=$(for s in 11 12 13 14 15 16 17 18; do for a in ab bc; do printf "$N/r_${a}_$s.pt,"; done; done); F=${F%,}
python3 $O/rmove.py $O/main.txt dab,dbc .003 21,22 10 $F
python3 $O/rmove.py $O/old_same.txt dab,dbc .003 21,22 10 $M/w_ab+bc_611_3.pt,$M/w_ab+bc_612_3.pt,$M/w_ab+bc_613_3.pt,$M/w_ab+bc_614_3.pt
