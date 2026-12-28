#!/bin/bash
# score.sh ANSWERS STATES OUTDIR MODE...   reads the four scored kinds in each mode, two programs at a time; the controls (null lost said) come before real
cd "$(dirname "$0")/../.."; mkdir -p "$3"; A=$1; S=$2; O=$3; shift 3
for m in "$@"; do for k in ratio rest digit count; do echo "$m $k"; done; done | xargs -P 2 -L 1 bash -c 'f='"$O"'/$1_$2; [ -f $f.npz ] || SHARE=.08 SIZE=1.0 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 scratch/heavy.sh lost_$1_$2 python3 -B experiments/lost/inside.py '"$A $S"' $f.npz $1 $2 > $f.log 2>&1' _
for m in "$@"; do python3 -B experiments/lost/inside_rule.py $O/${m}_{ratio,rest,digit,count}.npz > $O/$m.txt; echo "$m: $(tail -1 $O/$m.txt)"; done
