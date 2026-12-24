"""Rebuilds the small programs and compares every result with the stored output. Run from the top folder of the export: python3 run_checks.py [quick]"""
import subprocess as P, sys, os, difflib
env = dict(os.environ, OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1'); bad = 0
def show(name, out, stored):
    global bad; a, b = out.strip().splitlines(), open(stored, encoding='utf8').read().strip().splitlines(); same = a == b; bad += not same; print(f'{"same     " if same else "DIFFERENT"} {name}  against {stored}', flush=True)
    if not same: print('\n'.join(list(difflib.unified_diff(b, a, 'stored', 'now', lineterm='', n=0))[:12]))
def run(*a): q = P.run([sys.executable, '-W', 'ignore', *a], capture_output=True, text=True, env=env); return q.stdout + (q.stderr if q.returncode else '')
for s, o in (('experiments/ladder/ceiling.py', 'results/LADDER/ceiling.txt'), ('experiments/ladder/after_review.py', 'results/LADDER/after_review.txt'), ('experiments/ladder/unseen.py', 'results/LADDER/unseen.txt'), ('experiments/ladder/observed.py', 'results/LADDER/observed.txt'), ('experiments/ladder/after_review2.py', 'results/LADDER/after_review2.txt'), ('experiments/x17_cost.py', 'results/X17/cost_counts.txt'), ('experiments/never/k0c.py', 'results/NEVER/k0c.txt')): show(s, run(s), o)
if 'quick' not in sys.argv:
    print('random descriptions on the 254 hard machines, five programs side by side, about two minutes', flush=True)
    j = [P.Popen([sys.executable, '-W', 'ignore', 'experiments/never/blindcost.py', str(i), '5'], stdout=open(f'scratch/never/bc_{i}.txt', 'w'), env=env) for i in range(5)]; [q.wait() for q in j]
    show('experiments/never/blindcost.py', run('experiments/never/blindcost.py', 'read'), 'results/NEVER/blindcost.txt')
    j = [P.Popen([sys.executable, '-W', 'ignore', 'experiments/never/blindcheck.py', str(i), '5'], stdout=open(f'scratch/never/bk_{i}.txt', 'w'), env=env) for i in range(5)]; [q.wait() for q in j]
    show('experiments/never/blindcheck.py', run('experiments/never/blindcheck.py', 'read'), 'results/NEVER/blindcheck.txt')
print('all the same' if not bad else f'{bad} differ (last digits can differ between numpy versions; anything else is worth reporting)')
