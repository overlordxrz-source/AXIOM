cd /private/tmp/claude-501/s/578582102183/scratchpad/review_origin1
for s in $(seq $1 $2); do /usr/bin/lockf -k one.lock python3 lab.py $s "n0,0,d6,-,21:0" sec_$s.txt 2000 50; done
