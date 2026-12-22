"""C5. Several reasoners, each wrong on every problem: when can their attempts be combined without being shown any right answer?
World: a problem is a chain of L = 6 steps; each step applies one of Q = 12 operations to a state among 97. Each of m = 3 reasoners has some operations right always and the rest wrong (a fixed wrong table). Every operation is right in at least one reasoner. Kept: problems every reasoner fails.
Derivation (prefix rule): in a chain, a reasoner's states are right up to its first wrong step. So the right states of all failed attempts are nested: the longest right beginning contains the others. Splicing written-out STATES then finds nothing that no attempt had; only re-running one reasoner's OPERATION on another's state can go further.
Arms: vote on the final answer; splice of states (take any reasoner's state at any step, continue with that same reasoner's operations); step by step majority; re-execution, choosing one reasoner per step, with a checker that only says whether the FINAL answer is right.
Memory arm: remembers, from its own checked successes only, which reasoner was used for which operation, and tries the likeliest combination first. No right answer is ever shown, only yes or no.
Forecast: vote 0 to 5% (.9); state splice under 5% (.9); blind re-execution finds all but needs over 50 checks on average (.8); with memory the last 100 of 400 problems need under 5 checks (.75)."""
import itertools, numpy as np
Q, L, m, N, S = 12, 6, 3, 400, 97; out = []
for seed in range(6):
    r = np.random.default_rng(seed); op = np.stack([r.permutation(S) for _ in range(Q)]); ok = np.zeros((m, Q), bool)
    while not (ok.any(0).all() and (ok.sum(1) >= 4).all() and (ok.sum(0) < m).sum() >= 9): ok = r.random((m, Q)) < .5
    f = np.stack([[op[q] if ok[s, q] else r.permutation(S) for q in range(Q)] for s in range(m)]); P = []
    while len(P) < N:
        x, c = r.integers(S), r.integers(Q, size=L); y = x; t = [x] * m
        for q in c: y = op[q][y]; t = [f[s, q][t[s]] for s in range(m)]
        if all(z != y for z in t): P.append((x, c, y, t))
    combos = np.array(list(itertools.product(range(m), repeat=L))); cnt = np.ones((m, Q)); neg = np.ones((m, Q)); A = dict(vote=[], state=[], major=[], blind=[], memory=[], base=[])
    for x, c, y, t in P:
        A['vote'].append(max(set(t), key=t.count) == y); tr = np.zeros((m, L + 1), int); tr[:, 0] = x
        for k, q in enumerate(c): tr[:, k + 1] = [f[s, q][tr[s, k]] for s in range(m)]
        hit = False
        for s in range(m):
            for k in range(L):
                z = tr[s, k]
                for q in c[k:]: z = f[s, q][z]
                hit |= z == y
        A['state'].append(hit); z = x
        for q in c: v = [f[s, q][z] for s in range(m)]; z = max(set(v), key=v.count)
        A['major'].append(z == y); val = np.full(len(combos), x)
        for k, q in enumerate(c): val = f[combos[:, k], q, val]
        def checks(order):
            seen = set()
            for j in order:
                if val[j] in seen: continue
                seen.add(val[j])
                if val[j] == y: return len(seen), j, seen
            return len(seen), None, seen
        A['blind'].append(checks(r.permutation(len(combos)))[0]); p = cnt / (cnt + neg); score = np.log(p[combos, c[None]]).sum(1) + 1e-6 * r.random(len(combos)); n, j, seen = checks(np.argsort(-score)); A['memory'].append(n)
        same = val == y; w = np.exp(score - score[same].max()) * same; w /= w.sum()       # every combination that reproduces the accepted answer shares the credit
        for k, q in enumerate(c):
            for s in range(m): g = w[combos[:, k] == s].sum(); cnt[s, q] += g; neg[s, q] += (1 - g) * (g < .5)
        A['base'].append(len(set(val)))
    out.append([100 * np.mean(A['vote']), 100 * np.mean(A['state']), 100 * np.mean(A['major']), np.mean(A['blind']), np.mean(A['memory'][:25]), np.mean(A['memory'][-100:]), np.median(A['memory'][-100:]), (S + 1) / 2])
o = np.array(out); f = lambda j: f'{o[:, j].mean():.1f} ({o[:, j].min():.1f} to {o[:, j].max():.1f})'
T = [f'C5: 6 worlds x 400 problems on which all three reasoners fail. Solved by vote on final answers {f(0)}% | splicing written-out states {f(1)}% | majority at each step with re-execution {f(2)}%', f'Checks of a final answer until solved, choosing a reasoner per step: blind order {f(3)} | with memory, first 25 problems {f(4)}, last 100 {f(5)}, median of those {f(6)} | guessing answers without any reasoner {o[0, 7]:.0f}']
open('results/ASSESS/c5.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T))
