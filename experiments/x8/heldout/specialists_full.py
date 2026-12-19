"""X8 specialist baselines, full version: the S-train portfolio of specialists.py (imported unchanged) plus textbook
rules for the held-out families H1-H6, in the same style: each rule is generic over 'role bindings' (which exposed
attribute plays which role) and is recognised by try-and-verify. A rule sees only inst['attrs'], inst['n'], inst['m']
and inst['sol_type']; it never reads inst['_c'] or a family id. Each candidate = (rule, binding...).

Rules added (sol_type -> rule(binding)):
  fractions: frac_greedy(value, weight)  ratio greedy for the fractional knapsack, capacity m        [exact]
  machines:  sweep(start, end)           sweep by start time, reuse a room whose last end <= start  [exact]
  subset:    moore(p, d)                 Moore-Hodgson; returns the on-time set                     [exact]
             knap_dp(value, weight)      0-1 knapsack DP over capacities 0..m                        [exact]
             knap_ratio(value, weight)   ratio greedy: add by value/weight if it still fits in m   [heuristic]
  perm:      johnson(p1, p2)             Johnson's rule for F2||Cmax                                  [exact]
             tard_dp(p, d)               DP over subsets for 1||sum T_j (n <= DP_MAX_N)               [exact]
  EDD for 1||sum T_j is the S-train candidate ('sort', d, 0) and is not duplicated.
Order of candidates_full: the S-train candidates first (unchanged), then the new rules in the table order above.
Costs counted by recognise_full: candidates tried, rule executions."""
import heapq, numpy as np
from specialists import candidates, run, _vecs, INF

DP_MAX_N = 16              # tard_dp does 2^n * n steps
KNAP_MAX_CELLS = 5e7       # knap_dp keeps an n x (m+1) table


def _pairs(I):
    V = _vecs(I); return [(a, b) for a in V for b in V if a != b]


def r_frac_greedy(I, a, b):
    v = I['attrs'][a].astype(float); w = I['attrs'][b].astype(float); cap = float(I['m']); x = [0.0] * I['n']
    for j in np.argsort(-(v / np.maximum(w, 1e-12)), kind='stable'):
        if v[j] <= 0 or cap <= 0: break
        f = 1.0 if w[j] <= 0 else min(1.0, cap / w[j]); x[int(j)] = f; cap -= f * max(w[j], 0.0)
    return x


def r_sweep(I, a, b):
    A, B = I['attrs'][a], I['attrs'][b]; rooms, heap = [], []          # heap of (end of last interval, room)
    for j in np.argsort(A, kind='stable'):
        if heap and heap[0][0] <= A[j]: _, r = heapq.heappop(heap)
        else: r = len(rooms); rooms.append([])
        rooms[r].append(int(j)); heapq.heappush(heap, (B[j], r))
    return rooms + [[] for _ in range(I['m'] - len(rooms))]


def r_moore(I, a, b):
    P, D = I['attrs'][a], I['attrs'][b]; on, t = [], 0
    for j in np.argsort(D, kind='stable'):
        on.append(int(j)); t += P[j]
        if t > D[j]:
            k = max(on, key=lambda i: P[i]); on.remove(k); t -= P[k]
    s = [0] * I['n']
    for j in on: s[j] = 1
    return s


def r_knap_dp(I, a, b):
    n = I['n']; v = I['attrs'][a].astype(float); w = np.ceil(np.maximum(I['attrs'][b], 0)).astype(int); cap = int(I['m'])
    best = np.zeros(cap + 1); keep = np.zeros((n, cap + 1), bool)     # best[c] = max value with weight <= c
    for j in range(n):
        if w[j] > cap or v[j] <= 0: continue
        cand = np.full(cap + 1, -np.inf); cand[w[j]:] = best[:cap + 1 - w[j]] + v[j]
        keep[j] = cand > best; best = np.where(keep[j], cand, best)
    s = [0] * n; c = cap
    for j in reversed(range(n)):
        if keep[j, c]: s[j] = 1; c -= w[j]
    return s


def r_knap_ratio(I, a, b):
    v = I['attrs'][a].astype(float); w = I['attrs'][b].astype(float); cap = float(I['m']); s = [0] * I['n']
    for j in np.argsort(-(v / np.maximum(w, 1e-12)), kind='stable'):
        if v[j] > 0 and w[j] <= cap: s[int(j)] = 1; cap -= max(w[j], 0.0)
    return s


def r_johnson(I, a, b):
    A, B = I['attrs'][a], I['attrs'][b]; n = I['n']
    first = sorted((j for j in range(n) if A[j] <= B[j]), key=lambda j: (A[j], j))
    last = sorted((j for j in range(n) if A[j] > B[j]), key=lambda j: (-B[j], j))
    return [int(j) for j in first + last]


def r_tard_dp(I, a, b):
    P, D = I['attrs'][a].tolist(), I['attrs'][b].tolist(); n = I['n']; N = 1 << n
    load = [0] * N; f = [INF] * N; arg = [-1] * N; f[0] = 0
    for S in range(1, N):
        low = (S & -S).bit_length() - 1; load[S] = load[S & (S - 1)] + P[low]
        for j in range(n):                                      # j = the last job among the set S
            if S >> j & 1:
                v = f[S ^ (1 << j)] + max(0, load[S] - D[j])
                if v < f[S]: f[S] = v; arg[S] = j
    seq, S = [], N - 1
    while S: j = arg[S]; seq.append(j); S ^= 1 << j
    return seq[::-1]


def candidates_full(I, cost):
    st = I['sol_type']; pr = _pairs(I); out = list(candidates(I, cost))
    if st == 'fractions':
        out += [('frac_greedy', a, b) for a, b in pr]
    elif st == 'machines':
        out += [('sweep', a, b) for a, b in pr]
    elif st == 'subset':
        out += [('moore', a, b) for a, b in pr]
        if I['n'] * (int(I['m']) + 1) <= KNAP_MAX_CELLS: out += [('knap_dp', a, b) for a, b in pr]
        out += [('knap_ratio', a, b) for a, b in pr]
    elif st == 'perm':
        out += [('johnson', a, b) for a, b in pr]
        if I['n'] <= DP_MAX_N: out += [('tard_dp', a, b) for a, b in pr]
    return out


RULES = dict(frac_greedy=r_frac_greedy, sweep=r_sweep, moore=r_moore, knap_dp=r_knap_dp, knap_ratio=r_knap_ratio,
             johnson=r_johnson, tard_dp=r_tard_dp)


def run_full(c, I, cost):
    if c[0] in RULES: return RULES[c[0]](I, c[1], c[2])
    return run(c, I, cost)


def recognise_full(F, val, opt, tol=0.0):
    """Try-and-verify over candidates_full on validation instances `val` with proven optima `opt`.
    Returns (accepted candidate or None, tries, executions)."""
    tries = execs = 0
    for c in candidates_full(val[0], F.cost):
        tries += 1; ok = True
        for I, o in zip(val, opt):
            execs += 1; s = run_full(c, I, F.cost); v = F.cost(I, s)
            if not (v <= o + tol * abs(o) + 1e-9): ok = False; break
        if ok: return c, tries, execs
    return None, tries, execs


# --------------------------------------------------------------------------------------------- verification harness
# The harness (not the rules) reads inst['_c'] to name the correct binding: _wrap stores the canonical arrays themselves.
EXACT = dict(H1=('frac_greedy', 'v', 'w'), H2=('sweep', 'a', 'b'), H3=('moore', 'p', 'd'), H4=('johnson', 'p1', 'p2'),
             H5=('tard_dp', 'p', 'd'), H6=('knap_dp', 'v', 'w'))
HEUR = dict(H5=('sort', 'd', 0), H6=('knap_ratio', 'v', 'w'))


def _name(I, key): return next(k for k, v in I['attrs'].items() if v is I['_c'][key])


def _bind(I, spec):
    return (spec[0],) + tuple(_name(I, x) if isinstance(x, str) else x for x in spec[1:])


def main():
    import sys
    from heldout_families import HELDOUT
    from train_families import FAMILIES
    from specialists import recognise
    TL, TOL, K, NS = 60, 1e-4, 5, (6, 7, 8); fails = 0
    print(f'specialists_full: {K} instances at each n in {NS}; MILP (HiGHS, tl={TL}s) optimum must be proven; tolerance {TOL}')
    for fi, (fid, F) in enumerate(HELDOUT.items()):
        val, opt = [], []
        for n in NS:
            rng = np.random.default_rng(9100 + 10 * fi + n)
            for _ in range(K):
                I = F.gen(n, rng); r = F.milp(I, TL)
                if not r['proven']: print(f'  {fid} n={n}: MILP not proven, instance dropped'); fails += 1; continue
                val.append(I); opt.append(r['obj'])
        print(f'\n== {fid} sol_type={F.sol_type} ({len(val)} instances, optima {[round(o, 3) for o in opt]})')
        ex = EXACT[fid]; per_n = {n: [0, 0] for n in NS}
        for I, o in zip(val, opt):
            v = F.cost(I, run_full(_bind(I, ex), I, F.cost)); per_n[I['n']][1] += 1; per_n[I['n']][0] += abs(v - o) <= TOL
        allok = all(a == b for a, b in per_n.values()); fails += not allok
        print(f'  exact rule {ex[0]}{ex[1:]} (correct binding) == MILP optimum: ' + ', '.join(f'n={n}: {a}/{b}' for n, (a, b) in per_n.items())
              + f' -> {"PASS" if allok else "FAIL"}')
        sw = (ex[0], ex[2], ex[1]); nbad = 0
        for I, o in zip(val, opt):
            nbad += F.cost(I, run_full(_bind(I, sw), I, F.cost)) > o + TOL
        fails += nbad == 0
        print(f'  negative control: same rule with roles swapped {sw} is worse than optimum (or infeasible) on {nbad}/{len(val)}'
              f' -> {"PASS" if nbad else "FAIL"}')
        if fid in HEUR:
            h = HEUR[fid]; gaps = []
            for I, o in zip(val, opt):
                v = F.cost(I, run_full(_bind(I, h), I, F.cost)); gaps.append((v - o) / max(abs(o), 1e-9))
            g = np.array(gaps)
            print(f'  heuristic {h[0]}{h[1:]}: optimal on {int(np.sum(g <= TOL))}/{len(g)}, relative gap mean {g.mean():.4f} max {g.max():.4f}'
                  f' (gap = (cost - opt)/|opt|; not required to be 0)')
        c, tries, execs = recognise_full(F, val, opt)
        tgt = _bind(val[0], ex)
        roles = {k: key for k, v in val[0]['attrs'].items() for key in val[0]['_c'] if v is val[0]['_c'][key]}
        print(f'  try-and-verify recognise_full: accepted {c} = {None if c is None else (c[0],) + tuple(roles.get(x, x) for x in c[1:])}'
              f' after {tries}/{len(candidates_full(val[0], F.cost))} candidates, {execs} executions; textbook exact rule with correct binding = {c == tgt}')
    print('\n== H3 finding: the S-train rule greedy_add(p, ascending) (= add jobs in SPT order while the on-time set stays feasible)')
    from specialists import r_greedy_add
    F = HELDOUT['H3']; worse = tot = 0
    for n in (5, 8, 12, 20, 40):
        rng = np.random.default_rng(9500 + n)
        for _ in range(400):
            I = F.gen(n, rng); m = F.cost(I, run_full(_bind(I, EXACT['H3']), I, F.cost))
            g = F.cost(I, r_greedy_add(I, _name(I, 'p'), 0, F.cost)); worse += g > m + TOL; tot += 1
    print(f'  worse than Moore-Hodgson on {worse}/{tot} random H3 instances (n in 5, 8, 12, 20, 40; 400 each)')
    print('\n== scaling smoke test: exact rules at n=200 (1 instance each; cost must be finite); tard_dp must not be offered when n > DP_MAX_N')
    import time
    for fi, (fid, F) in enumerate(HELDOUT.items()):
        I = F.gen(200, np.random.default_rng(9700 + fi)); kinds = {c[0] for c in candidates_full(I, F.cost)}
        spec = HEUR['H5'] if fid == 'H5' else EXACT[fid]; t0 = time.perf_counter(); v = F.cost(I, run_full(_bind(I, spec), I, F.cost))
        ok = v < INF and (fid != 'H5' or 'tard_dp' not in kinds); fails += not ok
        print(f'  {fid}: rule {spec[0]} cost={v:g} time={time.perf_counter() - t0:.3f}s; {len(kinds)} rule kinds offered'
              f'{"; tard_dp offered" if "tard_dp" in kinds else ""} -> {"ok" if ok else "FAIL"}')
    print('\n== regression: recognise_full on training families T1-T7 gives the same result as specialists.recognise (n=6, 3 instances)')
    for fi, (tid, F) in enumerate(FAMILIES.items()):
        rng = np.random.default_rng(9900 + fi); val = [F.gen(6, rng) for _ in range(3)]; opt = [F.milp(I, TL)['obj'] for I in val]
        a = recognise(F, val, opt); b = recognise_full(F, val, opt); same = a == b; fails += a[0] is not None and not same
        print(f'  {tid}: S-train {a} | full {b} -> {"same" if same else "DIFFERENT" + (" (S-train found nothing; new rule accepted)" if a[0] is None else "")}')
    print(f'\nOVERALL: {"PASS" if fails == 0 else f"FAIL ({fails})"}')
    return fails


if __name__ == '__main__':
    import sys
    sys.exit(1 if main() else 0)
