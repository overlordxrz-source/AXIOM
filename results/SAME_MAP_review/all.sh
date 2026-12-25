#!/bin/bash
cd ~/Projects/AXIOM/results/SAME_MAP_review
perl -e 'alarm 175; exec @ARGV' ./gate_copy 3 2000 1 > all_family.txt; echo "exit $?" >> all_family.txt
