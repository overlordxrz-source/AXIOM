# Reproduction guide

Input archive SHA-256 `77e896bfa115377f58e7fcce44adec73f6757282f0d046c4be207dfea12e358e`. Audit used Python 3.12.16 and NumPy 2.3.5 on Linux. Use a disposable working copy for reruns because the supplied programs compile code and write scratch files. The archive itself is unchanged.

## Independent calculations

Run `python3 check_limit.py` in this folder for the theory checks. Only the standard library is needed. It enumerates distinct surviving states for every feasible sequence of integer budget splits through five rounds in 44 small cases. Counts of sequences include paths merged by identical state. Probability calculations use rational arithmetic, with logs and normal quantiles evaluated in floating point.

The optional argument `python3 check_limit.py /path/to/AXIOM_LIMIT_2026-12-24` reads the regenerated scratch rows and adds the pair, redraw and cost checks. Expected output is in `results.txt`. The original ZIP lacks these intermediate rows. Generate them first with the supplied programs if you need this portion.

## Supplied reruns

The quick driver was run directly. Its summary and every comparison were checked because its exit status alone is insufficient. The additional programs used the following equivalent five-part commands. Run from the extracted export root in Bash. Parallelism is optional. For an economical replay, run the five parts sequentially as below. The package here includes the resulting summaries under `logs/`.

```bash
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 run_checks.py quick
for job in blindcost:bc blindcheck:bk pairs2:p2 pairs3:p3 roomier:rm
do
  name=${job%:*}
  prefix=${job#*:}
  for i in 0 1 2 3 4
  do
    python3 "experiments/never/$name.py" "$i" 5 > "scratch/never/${prefix}_$i.txt"
  done
  python3 "experiments/never/$name.py" read > "scratch/never/$name.out"
  diff -u "results/NEVER/$name.txt" "scratch/never/$name.out"
done
for i in 0 1 2 3 4
do
  python3 experiments/never/redraw.py collect "$i" 5
done
for i in 0 1 2 3 4
do
  python3 experiments/never/redraw.py test "$i" 5 > "scratch/never/rt_$i.txt"
  python3 experiments/never/hardstop.py "$i" 5 > "scratch/never/hs_$i.txt"
done
python3 experiments/never/redraw.py read > scratch/never/redraw.out
diff -u results/NEVER/redraw.txt scratch/never/redraw.out
awk '$3>=0' scratch/never/hs_*.txt
```

The five stopping IDs and step counts were checked against the first line of `results/NEVER/hardstop.txt`. LIVE2 was excluded, as specified by the export. Supplied scripts use some precomputed arrays. Successful reruns do not independently establish the origin or correctness of those inputs.
