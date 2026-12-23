#!/bin/zsh
# live1_pack.sh DIR : copy LIVE1's raw inputs, outcomes and bundles into the repository, compressed, and check them. Scores nothing.
cd ~/Projects/AXIOM; d=$1; o=results/LOOP3/live1; mkdir -p $o; grep -q "all stages done" $d/done.txt || { echo "NOT FINISHED"; exit 1; }
for G in 0 1 2; do for k in 1 2 3; do for x in out in; do [ -e $o/${x}${k}_$G.gz ] || gzip -9nc $d/${x}${k}_$G > $o/${x}${k}_$G.gz; gzip -dc $o/${x}${k}_$G.gz | cmp - $d/${x}${k}_$G || { echo "BAD COPY ${x}${k}_$G"; exit 1; }; done; cp -n $d/bun${k}_$G.npz $o/; cmp $o/bun${k}_$G.npz $d/bun${k}_$G.npz || exit 1; done; done
cp -n $d/done.txt $d/build_0.txt $d/build_1.txt $d/build_2.txt $o/; cat $d/log*_?.[01] | sort | uniq -c > $o/engine_messages.txt; du -sh $o; wc -l $o/engine_messages.txt; echo PACKED
