#!/bin/zsh
# live1_stage.sh DIR FIELD : build and run the three stages of LIVE1 for one field, one engine lane. Nothing is scored here.
cd ~/Projects/AXIOM; d=$1; G=$2; export LEAN_BACKTRACE=0 PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.38.0-rc1/bin:$PATH
P=(env OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore experiments/loop3/live1.py)
for k in 1 2 3; do
  $P build $G $k $d >> $d/build_$G.txt 2>&1 || { echo "field $G stage $k BUILD FAILED" >> $d/done.txt; exit 1; }
  nice -n 19 lean --run experiments/loop3/run_tac_used.lean $d/in${k}_$G $d/out${k}_$G > $d/log${k}_$G.txt 2>&1; e=$?
  echo "$(date -u +%m-%dT%H:%M:%S) field $G stage $k exit $e lines $(wc -l < $d/out${k}_$G) of $(wc -l < $d/in${k}_$G)" >> $d/done.txt
done
