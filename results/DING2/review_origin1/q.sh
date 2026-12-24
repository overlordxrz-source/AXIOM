cd /private/tmp/claude-501/s/578582102183/scratchpad/review_origin1
sed -n "$1,$2p" qlist.txt | while read s i k v g; do /usr/bin/lockf -k one.lock python3 lab.py $s "s$i,s$i,q6,-,21:0 s$i,0,k74,-,21:0 s$i,0,k60,-,21:0 s$i,0,k45,-,21:0" q_$s.$i.txt 4000 </dev/null; done
