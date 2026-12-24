A='/Users/overlord/Projects/AXIOM'; O=/private/tmp/claude-501/s/578582102183/scratchpad/review_method; cd $O
while [ ! -s w_left_501_3.pt ]; do sleep 1; done; sleep 1; kill $1
(cd $A && python3 experiments/ding2/joins.py $O/replay501.txt once-mid:501:2:30000)
grep 'once-mid loops 2' $A/results/DING2/method1/s501.txt | diff - $O/replay501.txt > replay.diff && echo IDENTICAL >> replay.diff
python3 tr.py mid:501:2 mid:502:2 mid:505:2 > lane1c.txt 2>&1
python3 t3.py mid_501_2 mid_502_2 mid_505_2 mid_501_3 left_501_3 > t3_b.txt 2>&1
python3 t2.py mid_501_2 mid_502_2 mid_505_2 mid_501_3 left_501_3 > t2_b.txt 2>&1
python3 tr.py mid:604:3 left:604:3 mid:605:3 left:605:3 > lane1d.txt 2>&1
