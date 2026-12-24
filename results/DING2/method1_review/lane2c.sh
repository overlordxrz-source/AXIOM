cd /private/tmp/claude-501/s/578582102183/scratchpad/review_method
while pgrep -f 'lane2b.sh' >/dev/null; do sleep 2; done
python3 sw.py mid:601:3:only:15000 left:601:3:only:15000 mid:603:3:left:15000 left:603:3:mid:15000 mid:603:3:only:15000 left:603:3:only:15000 > sw_b.txt 2>&1
python3 sw.py mid:501:3:left:15000 left:501:3:mid:15000 mid:501:3:only:15000 left:501:3:only:15000 > sw_c.txt 2>&1
python3 sw.py mid:604:3:left:15000 left:604:3:mid:15000 mid:605:3:left:15000 left:605:3:mid:15000 > sw_d.txt 2>&1
