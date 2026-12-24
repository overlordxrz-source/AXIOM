D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
python3 $D/measure.py $D/n_3_702.pt $D/n_3_704.pt $D/n_3_710.pt $D/n_4_702.pt $D/n_4_704.pt scratch/ding2/block_5_3_30000.pt scratch/ding2/method1_review_weights/w_ab+bc_611_3.pt > $D/measure.txt 2>&1
python3 $D/var.py $D/varB.txt 5pt s3,s1,s3d0,s1d0,decay0,layer3,short,short3,random,scores_frozen,scores_all3 n_3_704.pt n_4_704.pt n_3_710.pt
echo done > $D/laneB.done
