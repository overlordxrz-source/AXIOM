#!/bin/bash
# registered run ROUTE1: run_route1.sh PART FIRST LAST
cd ~/Projects/AXIOM; O=results/DING2/route1; D=scratch/route1_net; mkdir -p $O $D
for s in $(seq $2 $3); do
  python3 experiments/ding2/route.py train $O/nets_$1.txt $D ab:$s bc:$s
  python3 experiments/ding2/route.py move $O/moves_$1.txt $D/r_ab_$s.pt,$D/r_bc_$s.pt dab,dbc,dac .003,.001 3000
  python3 experiments/ding2/route.py move $O/fresh_$1.txt fresh:$s dab,dbc,dac .003 3000
done
echo "END $1" >> $O/nets_$1.done
