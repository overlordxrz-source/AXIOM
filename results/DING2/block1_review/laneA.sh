D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
python3 $D/var.py $D/diag.txt 5pt base+t n_3_702.pt n_4_702.pt
python3 $D/var.py $D/diag.txt 6pt base+t n_3_702.pt n_4_702.pt
python3 $D/var.py $D/varA.txt 5pt random,decay0,s3,s1,s3d0,s1d0,layer,layer3,short,short3,scores_frozen,scores_all,scores_all3,fastout n_3_702.pt n_4_702.pt
echo done > $D/laneA.done
