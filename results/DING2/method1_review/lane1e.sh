cd /private/tmp/claude-501/s/578582102183/scratchpad/review_method
while pgrep -f 'lane1b.sh' >/dev/null; do sleep 2; done
python3 tr.py mid:512:3 mid:504:2 left:508:2 mid:508:2 mid:509:2 > lane1e.txt 2>&1
python3 t2.py mid_512_3 mid_504_2 left_508_2 mid_508_2 mid_509_2 mid_604_3 left_604_3 mid_605_3 left_605_3 > t2_c.txt 2>&1
python3 both.py ab+bc:611:3 ab+bc:612:3 ab+bc:613:3 ab+bc:614:3 > both.txt 2>&1
