#!/bin/zsh
# pipe.sh NAME N SEED [exclude-seed exclude-n] : build tries, find facts the engines cannot take, rebuild, run in two lanes
cd ~/Projects/AXIOM; S=/private/tmp/claude-501/s/973041216138/scratchpad/x18; L=/private/tmp/claude-501/s/973041216138/scratchpad/loop3; X=$1; shift
export LEAN_BACKTRACE=0; export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.38.0-rc1/bin:$PATH
P=(env OMP_NUM_THREADS=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore); N=$1; D=$2; shift 2
$P experiments/loop3/gate_r.py $S/raw.tsv $L/trees2.tsv $N $D $L/r/$X.0 $@; $P experiments/loop3/accept.py $L/names.txt $L/r/$X.0 $L/r/$X.acc
nice -n 19 lean --run experiments/loop3/run_tac.lean $L/r/$X.acc $L/r/$X.rej > $L/r/$X.acclog 2>&1; awk -F'\t' '{split($1,a,":"); n[a[2]]++; s[a[2]]+=($2==1)} END {for (k in n) print k, "takes", s[k], "of", n[k]}' $L/r/$X.rej
REJECT=$L/r/$X.rej $P experiments/loop3/gate_r.py $S/raw.tsv $L/trees2.tsv $N $D $L/r/$X.tsv $@ > /dev/null
for w in 0 1; do awk -v w=$w 'NR%2==w' $L/r/$X.tsv > $L/r/$X.in$w; nice -n 19 lean --run experiments/loop3/run_tac.lean $L/r/$X.in$w $L/r/$X.out$w > $L/r/$X.log$w 2>&1 & done; wait; cat $L/r/$X.out0 $L/r/$X.out1 > $L/r/$X.res; echo "finished $(date -u)"
