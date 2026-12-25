#!/bin/bash
O=/Users/overlord/Projects/AXIOM/results/ARRANGE_review
$O/arr $O/all26.txt - 1 2 > $O/replay_arm2.txt 2>&1
$O/arr $O/all26.txt - 1 0 > $O/replay_arm0.txt 2>&1
