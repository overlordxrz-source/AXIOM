"""Check the held-out families H1-H6.
Positive control: for 5 instances per family at n = 6, the MILP optimum (proven by HiGHS) equals the brute-force
optimum, where brute force enumerates every solution of the family's sol_type and scores it with the family's own
cost(). H3 also gets an independent brute force over all n! sequences (counting late jobs directly), which checks the
'on-time set' representation against the plain scheduling definition. H4 also solves the general F2 MILP (separate
order on each machine), which must equal the permutation optimum.
Negative controls, per family:
  (a) a deliberately wrong MILP must disagree with brute force on at least one of the 5 instances;
  (b) a deliberately infeasible solution must cost inf.
Exit code 0 only if every check passes. Run: /opt/homebrew/bin/python3 check_heldout.py > check_heldout.log"""
import itertools, sys, numpy as np
from heldout_families import HELDOUT, INF, _disj_tard, _f2_disj, _overlap
from train_families import _solve

N, K, TL, TOL = 6, 5, 60, 1e-4   # optima are integers or rationals with denominator <= 29, so distinct values differ by > 1e-3;
#                                  1e-4 absorbs HiGHS's 1e-6 feasibility tolerance scaled by big-M coefficients
DESC = dict(H1='fractional knapsack', H2='interval partitioning', H3='1||sum U_j', H4='F2||Cmax', H5='1||sum T_j', H6='0-1 knapsack')


def set_partitions(n):            # restricted-growth strings
    def rec(i, cur, k):
        if i == n: yield list(cur); return
        for b in range(k + 1):
            cur.append(b); yield from rec(i + 1, cur, max(k, b + 1)); cur.pop()
    yield from rec(0, [], 0)


def brute(fid, F, I):
    n = I['n']; best = INF
    if fid == 'H1':   # LP vertices: a set S taken fully plus at most one item k taken fractionally
        c = I['_c']
        for bits in itertools.product((0, 1), repeat=n):
            ws = sum(c['w'][j] for j in range(n) if bits[j])
            for k in [None] + [j for j in range(n) if not bits[j]]:
                x = [float(b) for b in bits]
                if k is not None: x[k] = min(1.0, max(0.0, (I['m'] - ws) / c['w'][k]))
                best = min(best, F.cost(I, x))
    elif fid == 'H2':
        for g in set_partitions(n):
            s = [[j for j in range(n) if g[j] == r] for r in range(I['m'])]
            best = min(best, F.cost(I, s))
    elif F.sol_type == 'subset':
        for bits in itertools.product((0, 1), repeat=n): best = min(best, F.cost(I, list(bits)))
    else:
        for p in itertools.permutations(range(n)): best = min(best, F.cost(I, list(p)))
    return best


def brute_H3_perm(I):             # number of late jobs over all sequences, from the definition
    c = I['_c']; n = I['n']; best = INF
    for q in itertools.permutations(range(n)):
        t = late = 0
        for j in q:
            t += c['p'][j]; late += t > c['d'][j]
        best = min(best, late)
    return float(best)


def wrong_milp(fid, I):
    c = I['_c']; n = I['n']
    if fid == 'H1':   # integrality imposed (this is the 0-1 knapsack, not the fractional one)
        return _solve(-c['v'].astype(float), [{j: float(c['w'][j]) for j in range(n)}], [-INF], [I['m']], np.ones(n), np.zeros(n), np.ones(n), TL)
    if fid == 'H2':   # overlap rows dropped: every interval may share room 0
        R = I['m']; nv = n * R + R; cc = np.zeros(nv); cc[n * R:] = 1; rows, lo, hi = [], [], []
        for j in range(n): rows.append({j * R + r: 1 for r in range(R)}); lo.append(1); hi.append(1)
        for j in range(n):
            for r in range(R): rows.append({j * R + r: 1, n * R + r: -1}); lo.append(-INF); hi.append(0)
        return _solve(cc, rows, lo, hi, np.ones(nv), np.zeros(nv), np.ones(nv), TL)
    if fid == 'H3':   # only the last due date constrains the on-time set (cumulative EDD rows dropped)
        t = int(c['d'].max())
        r = _solve(-np.ones(n), [{j: float(c['p'][j]) for j in range(n)}], [-INF], [t], np.ones(n), np.zeros(n), np.ones(n), TL)
        if r['obj'] is not None: r['obj'] += n
        return r
    if fid == 'H4': return _f2_disj(c['p1'], c['p2'], TL, link=False)   # machine-1-before-machine-2 rows dropped
    if fid == 'H5': return _disj_tard(c['p'], c['d'], TL, lateness=True)  # T_j >= 0 dropped (total lateness)
    if fid == 'H6':   # LP relaxation
        return _solve(-c['v'].astype(float), [{j: float(c['w'][j]) for j in range(n)}], [-INF], [I['m']], np.zeros(n), np.zeros(n), np.ones(n), TL)


def infeasible_solution(fid, I):
    """A solution that violates the family's constraints on this instance, or None if the instance admits no such
    solution of this simple kind (then the control is skipped for that instance and reported)."""
    c = I['_c']; n = I['n']
    if fid == 'H1': return [1.0] * n if c['w'].sum() > I['m'] else None          # everything, over capacity
    if fid == 'H6': return [1] * n if c['w'].sum() > I['m'] else None
    if fid == 'H2':                                                               # all intervals in room 0
        if not any(_overlap(c['a'], c['b'], x, y) for x in range(n) for y in range(x + 1, n)): return None
        return [list(range(n))] + [[] for _ in range(I['m'] - 1)]
    if fid == 'H3':                                                               # all jobs declared on time
        order = np.argsort(c['d'], kind='stable'); C = np.cumsum(c['p'][order])
        return [1] * n if np.any(C > c['d'][order]) else None
    return [0] * (n - 1) + [1]                                                    # perm with a repeated job


def main():
    fails = 0
    print(f'check_heldout: n={N}, {K} instances per family, HiGHS time limit {TL}s, tolerance {TOL}')
    for fi, (fid, F) in enumerate(HELDOUT.items()):
        rng = np.random.default_rng(7000 + fi)
        insts = [F.gen(N, rng) for _ in range(K)]
        I0 = insts[0]
        print(f'\n== {fid} ({DESC[fid]}) sol_type={F.sol_type} attrs={list(I0["attrs"])} m={I0["m"]}')
        nmis = 0; ok_pos = 0; ok_inf = 0; n_inf = 0
        for k, I in enumerate(insts):
            assert I['sol_type'] == F.sol_type and I['n'] == N
            canon = {key: v.tolist() for key, v in I['_c'].items()}
            r = F.milp(I, TL); b = brute(fid, F, I)
            pos = r['proven'] and r['obj'] is not None and abs(r['obj'] - b) <= TOL
            extra = ''
            if fid == 'H3':
                bp = brute_H3_perm(I); extra = f' perm-brute={bp:g}'; pos = pos and abs(bp - b) <= TOL
            if fid == 'H4':   # general F2 (separate order per machine) must equal the permutation optimum
                g = _f2_disj(I['_c']['p1'], I['_c']['p2'], TL, shared=False); extra = f' general-F2-MILP={g["obj"]:.6g} proven={g["proven"]}'
                pos = pos and g['proven'] and abs(g['obj'] - b) <= TOL
            ok_pos += pos
            w = wrong_milp(fid, I); wmis = w['obj'] is None or abs(w['obj'] - b) > TOL; nmis += wmis
            bad = infeasible_solution(fid, I)
            if bad is not None:
                n_inf += 1; v = F.cost(I, bad); ok_inf += v == INF; inf_txt = f'infeasible-sol cost={v}'
            else: inf_txt = 'infeasible-sol: none of the simple kind (skipped)'
            print(f'  inst {k}: m={I["m"]} canon={canon}')
            print(f'     MILP obj={r["obj"]} proven={r["proven"]} nodes={r["nodes"]} | brute={b:g}{extra} -> {"MATCH" if pos else "MISMATCH"}'
                  f' | wrong-model obj={w["obj"]} -> {"mismatch (good)" if wmis else "match"} | {inf_txt}')
        neg_ok = nmis >= 1; inf_ok = ok_inf == n_inf and n_inf >= 1
        print(f'  SUMMARY {fid}: positive {ok_pos}/{K} | wrong-model mismatches {nmis}/{K} (need >=1) | infeasible solutions scored inf {ok_inf}/{n_inf}'
              f' -> {"PASS" if ok_pos == K and neg_ok and inf_ok else "FAIL"}')
        fails += (ok_pos != K) + (not neg_ok) + (not inf_ok)
    print(f'\nOVERALL: {"PASS" if fails == 0 else f"FAIL ({fails} failed checks)"}')
    return fails


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
