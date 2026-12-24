D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
until [ -f $D/laneB.done ]; do sleep 2; done
python3 $D/trans.py $D/trans.txt n_4_702.pt n_3_702.pt
python3 $D/trans.py $D/trans.txt n_3_704.pt n_3_702.pt
python3 $D/trans.py $D/trans.txt raw_1 n_3_702.pt
echo done > $D/laneD.done
