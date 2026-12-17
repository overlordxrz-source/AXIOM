until grep -q explore status; do sleep 2; done
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/Users/overlord/Projects/AXIOM:$PWD
/Users/overlord/Projects/AXIOM/.venv/bin/python extra.py extra.jsonl 2>extra.err; echo "extra $?" >>status
