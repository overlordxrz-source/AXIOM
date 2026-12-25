#!/bin/bash
cd /Users/overlord/Projects/AXIOM/results/ARRANGE_review
PAIRS=1 perl -e 'alarm 150; exec @ARGV' ./abl all26.txt - 1 0 mss > pairs_mss.txt 2>&1
