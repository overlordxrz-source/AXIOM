#!/bin/bash
# networks without an order of practice, 15,000 updates each
cd ~/Projects/AXIOM; export PYTHONDONTWRITEBYTECODE=1; O=results/DING2/route1_review
python3 $O/train_same.py $O/same.txt $O/net 15000 31 32 33 34 35 36 37 38 39 40
