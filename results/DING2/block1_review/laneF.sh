D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
until [ -f $D/laneE.done ]; do sleep 2; done
python3 $D/scratch2.py $D/scratch.txt 5pt 4:704:0:.001:30000 4:710:0:.001:30000 3:704:0:.001:30000 3:702:0:.001:30000
echo done > $D/laneF.done
