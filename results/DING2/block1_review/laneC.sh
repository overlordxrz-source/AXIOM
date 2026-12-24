D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
until [ -f $D/laneA.done ]; do sleep 2; done
python3 $D/scratch2.py $D/scratch.txt 5pt 3:702:1:.001:10000 4:702:1:.001:10000 3:704:1:.001:10000 4:704:1:.001:10000 3:702:0:.001:10000 4:702:0:.001:10000 3:702:1:.003:10000 4:702:1:.003:10000 3:704:1:.003:10000 4:704:1:.003:10000 3:702:1:.0003:10000 4:702:1:.0003:10000
echo done > $D/laneC.done
