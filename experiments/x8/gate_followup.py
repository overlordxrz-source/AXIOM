"""Gate follow-up. (a) H3 and H6: draw 20 independent 5-instance validation sets (n = 7); how often does S-train's
try-and-verify accept a rule, and does each accepted rule stay exact on 30 fresh test instances (n = 8..12, MILP)?
(b) Writer's claim: greedy_add(p ascending) is never worse than Moore-Hodgson on 1||sum U_j, 2000 instances (n = 5..30)."""
import sys, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import specialists, specialists_full
from heldout_families import HELDOUT
rng = np.random.default_rng(777)
for fid in ('H3', 'H6'):
    F = HELDOUT[fid]; test = [F.gen(int(n), rng) for n in rng.integers(8, 13, 30)]; topt = [F.milp(I, 60)['obj'] for I in test]
    acc_n = 0; stays = 0; rules = {}
    for trial in range(20):
        val = [F.gen(7, rng) for _ in range(5)]; vopt = [F.milp(I, 60)['obj'] for I in val]
        acc, tries, _ = specialists.recognise(F, val, vopt, 0.0)
        if acc is None: continue
        acc_n += 1; ex = sum(F.cost(I, specialists.run(acc, I, F.cost)) <= o + 1e-9 for I, o in zip(test, topt))
        stays += ex == 30; rules[str(acc)] = f'{ex}/30'
    print(fid, f'S-train accepted a rule on {acc_n}/20 validation sets; accepted rule exact on all 30 test instances in {stays}/{acc_n}; rules -> test exact: {rules}', flush=True)
F = HELDOUT['H3']; worse = better = 0
for k in range(2000):
    I = F.gen(int(rng.integers(5, 31)), rng)
    p_name = next(a for a, v in I['attrs'].items() if np.array_equal(v, I['_c']['p']))
    g = F.cost(I, specialists.run(('greedy_add', p_name, 0), I, F.cost))
    m = min(F.cost(I, specialists_full.run_full(c, I, F.cost)) for c in specialists_full.candidates_full(I, F.cost) if c[0] == 'moore')
    worse += g > m; better += g < m
print(f'H3: greedy_add(p asc) worse than Moore-Hodgson on {worse}/2000, better on {better}/2000', flush=True)
