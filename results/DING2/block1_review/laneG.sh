D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
python3 $D/pure.py > $D/pure.txt 2>&1
python3 $D/var.py $D/varG.txt 5pt mlp_frozen,mlp_all,mlp_all3 n_3_710.pt
python3 $D/trans2.py $D/trans2.txt n_3_702.pt n_4_702.pt
python3 $D/trans2.py $D/trans2.txt x_3_left509.pt x_4_mid603.pt
python3 $D/trans2.py $D/trans2.txt x_3_left509.pt x_3p_left501.pt
echo done > $D/laneG.done
