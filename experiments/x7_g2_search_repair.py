"""X7 G2: the two baselines X7 G1 said must come before any learned-knowledge gate.

(1) Search uniqueness, by SMT (experiments/x7_smt.py, z3 CLI): is the group table consistent with the
    givens unique? Outcome per instance: 'unique', 'multiple', 'timeout' (undetermined, SMT_TIMEOUT s).
    The true table T always satisfies the givens, so 'unsat' would be a bug and is recorded as such.
    (count_tables, a backtracking search on G1's rules, is kept but NOT used: in smoke tests it hit its
    node cap without finding any table on 10 of 12 sparse instances.)
(2) Repair (sample-and-complete). For givens with a fraction of wrong entries: repeatedly draw a random
    subset of the givens, run deduction; a 'complete' result is accepted only if it is associative and
    agrees with at least `agree` of all givens. Outcome: 'recovered' (equals T), 'wrong' (a different
    accepted table), 'failed' (no accepted table within the sample budget).

Usage: python experiments/x7_g2_search_repair.py OUT.jsonl [--smoke]
Protocol: research/preregistrations/X7_G2.md. Imports the G1 engine unchanged.
"""
import json, sys, time
SMT_TIMEOUT = 240
import numpy as np
sys.path.insert(0, 'experiments')
from x7_smt import solve as smt_solve  # noqa: E402
from x7_g1_forcing import cube_group, cyclic, z2_z12, relabel, is_associative, deduce, givens  # noqa: E402


def candidates(G, a, b, n):
    used = set(G[a][G[a] >= 0].tolist()) | set(G[:, b][G[:, b] >= 0].tolist())
    return [s for s in range(n) if s not in used]


def identity_of(G):
    aa, bb = np.nonzero(G >= 0)
    for a, b in zip(aa, bb):
        if G[a, b] == b:
            return int(a)
        if G[a, b] == a:
            return int(b)
    return None


def identity_candidates(G, n):
    """Elements that can still be the identity: no known e*x != x or x*e != x."""
    out = []
    for c in range(n):
        row, col = G[c], G[:, c]
        if ((row >= 0) & (row != np.arange(n))).any() or ((col >= 0) & (col != np.arange(n))).any():
            continue
        out.append(c)
    return out


def count_tables(G0, n, limit=2, node_cap=300):
    """Return (count_found, exhausted, nodes, first_solution)."""
    state = dict(nodes=0, found=[], capped=False)

    def rec(G):
        if len(state['found']) >= limit or state['capped']:
            return
        if state['nodes'] >= node_cap:
            state['capped'] = True
            return
        state['nodes'] += 1
        G, st = deduce(G, n)
        if st == 'refused':
            return
        if st == 'complete':
            if is_associative(G):
                state['found'].append(G)
            return
        e = identity_of(G)
        if e is None:
            # branch on which element is the identity (setting e*e = e lets deduction detect it)
            for c in identity_candidates(G, n):
                H = G.copy(); H[c, c] = c
                rec(H)
                if len(state['found']) >= limit or state['capped']:
                    return
            return
        # fill one row at a time: the incomplete row (not e's) with most known entries,
        # and in it the unknown cell with fewest Latin candidates
        known = (G >= 0).sum(axis=1)
        rows = [r for r in range(n) if known[r] < n]
        r = max(rows, key=lambda r: known[r])
        best, bc = None, None
        for b in np.nonzero(G[r] < 0)[0]:
            c = candidates(G, r, b, n)
            if best is None or len(c) < len(bc):
                best, bc = (r, b), c
        if not bc:
            return
        for v in bc:
            H = G.copy(); H[best] = v
            rec(H)
            if len(state['found']) >= limit or state['capped']:
                return

    rec(G0)
    exhausted = not state['capped'] and len(state['found']) < limit
    return len(state['found']), exhausted, state['nodes'], (state['found'][0] if state['found'] else None)


def repair(G, n, rng, sample_frac, agree, max_samples):
    known = np.argwhere(G >= 0)
    k = round(sample_frac * n * n)
    for t in range(1, max_samples + 1):
        pick = known[rng.permutation(len(known))[:k]]
        H = -np.ones((n, n), dtype=int)
        H[pick[:, 0], pick[:, 1]] = G[pick[:, 0], pick[:, 1]]
        R, st = deduce(H, n)
        if st != 'complete' or not is_associative(R):
            continue
        agreement = float((R[known[:, 0], known[:, 1]] == G[known[:, 0], known[:, 1]]).mean())
        if agreement >= agree:
            return R, t, agreement
    return None, max_samples, None


def main():
    smoke = '--smoke' in sys.argv
    out = open(sys.argv[1], 'x')
    seed = 7712 if smoke else 7720             # practice seeds (G1 used 7710/7711)
    rng = np.random.default_rng(seed)
    O = cube_group()
    tables = {'O': O} if not smoke else {'O': O, 'Z24': cyclic(24), 'Z2xZ12': z2_z12()}
    n = 24
    fracs = [.04, .05, .06, .075, .10] if not smoke else [.03, .05]
    draws = 10 if not smoke else 2
    for name, T0 in tables.items():
        for f in fracs:
            for k in range(draws):
                T = relabel(T0, rng)
                t0 = time.time()
                G = givens(T, f, rng)
                _, deduced = deduce(G, n)            # G1's engine on the same givens, for comparison
                status, sol, secs = smt_solve(G, n, timeout_s=SMT_TIMEOUT)
                if status == 'unsat':
                    status = 'BUG_unsat'           # T itself satisfies the givens
                ok = None
                if sol is not None:
                    ok = dict(equals_T=bool((sol == T).all()), associative=is_associative(sol),
                              latin=all(len(set(r)) == n for r in sol) and all(len(set(c)) == n for c in sol.T),
                              agrees_givens=bool((sol[G >= 0] == G[G >= 0]).all()))
                rec = dict(part='search', table=name, frac=f, draw=k, status=status, deduced=deduced, check=ok,
                           secs=round(secs, 2))
                out.write(json.dumps(rec) + '\n'); out.flush()
    # repair: O at 40% givens with 10% and 20% wrong
    for wrong in ([.10, .20] if not smoke else [.10]):
        for k in range(draws):
            T = relabel(O, rng)
            G = givens(T, .40, rng, wrong=wrong)
            t0 = time.time()
            R, used, agr = repair(G, n, rng, sample_frac=.075, agree=1 - wrong - .05, max_samples=1500)
            status = 'failed' if R is None else ('recovered' if (R == T).all() else 'wrong')
            out.write(json.dumps(dict(part='repair', table='O', frac=.40, wrong=wrong, draw=k, status=status,
                                      samples=used, agreement=agr, secs=round(time.time() - t0, 2))) + '\n')
            out.flush()
    out.close()


if __name__ == '__main__':
    main()
