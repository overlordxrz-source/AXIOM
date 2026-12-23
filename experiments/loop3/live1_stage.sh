#!/bin/zsh
# live1_stage.sh DIR FIELD... : build and run the three stages of LIVE1, each stage split over two engine lanes. Nothing is scored here.
cd ~/Projects/AXIOM; d=$1; shift; export LEAN_BACKTRACE=0 PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.38.0-rc1/bin:$PATH
P=(env OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore experiments/loop3/live1.py)
for G in $@; do for k in 1 2 3; do
  [ -f $d/ok${k}_$G ] && continue
  $P build $G $k $d >> $d/build_$G.txt 2>&1 || { echo "field $G stage $k BUILD FAILED" >> $d/done.txt; exit 1; }
  for j in 0 1; do awk -v j=$j 'NR%2==j' $d/in${k}_$G > $d/in${k}_$G.$j; nice -n 19 lean --run experiments/loop3/run_tac_used.lean $d/in${k}_$G.$j $d/out${k}_$G.$j > $d/log${k}_$G.$j 2>&1 & done; wait
  cat $d/out${k}_$G.0 $d/out${k}_$G.1 > $d/out${k}_$G; a=$(wc -l < $d/out${k}_$G); b=$(wc -l < $d/in${k}_$G)
  echo "$(date -u +%m-%dT%H:%M:%S) field $G stage $k lines $a of $b" >> $d/done.txt; [ $a -eq $b ] || { echo "field $G stage $k INCOMPLETE" >> $d/done.txt; exit 1; }; touch $d/ok${k}_$G
done; done; echo "all stages done: $@" >> $d/done.txt
