export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/Users/overlord/Projects/AXIOM:$PWD
P=/Users/overlord/Projects/AXIOM/.venv/bin/python
$P rival.py rival.jsonl 2>rival.err; echo "rival $?" >>status
$P more.py more.jsonl 2>more.err; echo "more $?" >>status
cd /Users/overlord/Projects/AXIOM; $P results/X4a/explore_map.py >$1/explore.out 2>$1/explore.err; echo "explore $?" >>$1/status
