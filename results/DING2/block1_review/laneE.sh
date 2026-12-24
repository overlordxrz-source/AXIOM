D=/private/tmp/claude-501/s/578582102183/scratchpad/review_block; cd /Users/overlord/Projects/AXIOM
until [ -f $D/laneC.done ]; do sleep 2; done
python3 -c "
import torch,sys; sys.path.insert(0,'experiments/ding2'); from carry import net; torch.save(net('raw_1'),'$D/x_raw.pt')"
python3 $D/var.py $D/varE.txt 5pt scores_frozen,scores_all,mlp_frozen,mlp_all,mlp_all3 x_raw.pt n_3_702.pt n_3_704.pt n_4_702.pt n_4_704.pt
python3 $D/var.py $D/varE.txt 5pt s1d0L,scores_frozen x_3_block1.pt x_3_block2.pt x_3_left509.pt x_3_left601.pt x_4_mid603.pt x_4_left504.pt
echo done > $D/laneE.done
