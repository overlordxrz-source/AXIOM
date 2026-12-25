#!/bin/bash
# second join in the pilot networks and the four older ones; ask twice on all 16; replay of one training run
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review; N=scratch/route/net; M=scratch/ding2/method1_review_weights
python3 $O/measure.py $O/measure_pilot.txt $N/r_ab_1.pt $N/r_bc_1.pt $N/r_ab_2.pt $N/r_bc_2.pt $N/r_ab_3.pt $N/r_bc_3.pt $N/r_ab_4.pt $N/r_bc_4.pt
python3 $O/measure.py $O/measure_old.txt $M/w_ab+bc_611_3.pt $M/w_ab+bc_612_3.pt $M/w_ab+bc_613_3.pt $M/w_ab+bc_614_3.pt
python3 $O/twice.py $(for s in 11 12 13 14 15 16 17 18; do for a in ab bc; do echo scratch/route1_net/r_${a}_$s.pt; done; done) > $O/twice.txt
python3 experiments/ding2/route.py train $O/replay/nets.txt $O/replay bc:12
