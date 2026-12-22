"""P1. Attack on the note 'What a reader must distinguish' (Downloads, 20 Dec 2026), written from the note's text and my own derivations BEFORE its checker was opened or run.
(a) Boolean puzzles A and B: optimal depths, masks, label-conditioned counts. By hand I find the note's sentence 'every bit has the same label-conditioned counts in both tasks' FALSE for bit 3 (negatives of A have no 1 there, negatives of B have one).
(b) Pair identity, own code, continuous prices, thresholds and random positive weights, n up to 6, arbitrary finite sets of sorted lists: for each set and threshold, min over slots of the max loss over the set, against the largest two-list loss. Forecast: equal to 1e-12 always (.98).
(c) Same with UNSORTED lists. Forecast: fails somewhere (.97). It is the negative control for (b).
(d) A decoder that may randomise over slots, sorted lists: does the pair formula survive? Forecast: fails (.85), so the identity is tied to deterministic final decisions.
(e) Average loss instead of worst loss under a uniform prior. Not a pair quantity; not run.
(f) Groups: if no action suits all worlds, some group of at most (number of actions) worlds already has no common action, and this is sharp. Proof: for each action pick one world it does not suit. Checked on random families."""
import numpy as np, itertools
from scipy.optimize import linprog
r = np.random.default_rng(5); out = []; say = lambda s: (out.append(s), print(s))
A, B = (['001', '110'], ['000', '010', '100']), (['000', '111'], ['001', '010', '100'])
def depth(P, N, used=()):
    if not P or not N: return 0
    return min(1 + max(depth([w for w in P if w[i] == v], [w for w in N if w[i] == v], used + (i,)) for v in '01') for i in range(3) if i not in used)
masks = lambda T: sorted(''.join('1' if a != b else '0' for a, b in zip(p, n)) for p in T[0] for n in T[1]); ones = lambda S: [sum(w[i] == '1' for w in S) for i in range(3)]
say(f'(a) depth A {depth(*A)}, B {depth(*B)}; masks equal: {masks(A) == masks(B)} {masks(A)}; ones per bit among positives A {ones(A[0])} B {ones(B[0])}, among negatives A {ones(A[1])} B {ones(B[1])}; pairs separated per bit A {[sum(m[i] == "1" for m in masks(A)) for i in range(3)]} B {[sum(m[i] == "1" for m in masks(B)) for i in range(3)]}')
def loss(a, lam, t):
    c = np.concatenate([[0], np.cumsum(lam * (a - t))]); return c - c.min()
def trial(sort):
    n = r.integers(1, 7); m = r.integers(2, 9); lam = r.exponential(size=n) + 1e-3; X = r.random((m, n)) if r.random() < .5 else r.integers(0, 4, (m, n)) / 3
    if sort: X = np.sort(X, 1)
    C = np.stack([loss(a, lam, r_t) for r_t in [r.random()] for a in X]); joint = C.max(0).min(); pair = max(np.maximum(C[i], C[j]).min() for i in range(m) for j in range(i, m)); return joint - pair, C
g = [trial(True)[0] for _ in range(60000)]; say(f'(b) sorted: 60,000 random sets, largest |joint - pair| {max(map(abs, g)):.1e}')
g = [trial(False)[0] for _ in range(20000)]; say(f'(c) unsorted control: joint > pair in {np.mean(np.array(g) > 1e-9):.1%} of 20,000 sets, largest gap {max(g):.3f}')
def mix(C):
    m, s = C.shape; q = linprog(np.r_[np.zeros(s), 1], A_ub=np.c_[C, -np.ones(m)], b_ub=np.zeros(m), A_eq=[np.r_[np.ones(s), 0]], b_eq=[1], bounds=[(0, None)] * (s + 1)); return q.fun
bad = []
for _ in range(1500):
    C = trial(True)[1]; j = mix(C); p = max(mix(C[[a, b]]) for a in range(len(C)) for b in range(a, len(C))); bad.append((j - p) / max(j, 1e-12))
say(f'(d) decoder may randomise: joint > largest pair in {np.mean(np.array(bad) > 1e-6):.1%} of 1,500 sets, largest relative gap {max(bad):.1%}')
C = np.array([[0, 1, 2.], [1, 0, 1], [2, 1, 0]]); say(f'    smallest hand example, three worlds, slots 0 1 2, losses |slot - world|: randomised joint {mix(C):.3f}, largest pair {max(mix(C[[a, b]]) for a in range(3) for b in range(3)):.3f}')
w = 0
for _ in range(4000):
    k, m = r.integers(2, 6), r.integers(2, 9); M = r.random((m, k)) < .6
    if M.all(0).any(): continue
    s = next(z for z in range(1, m + 1) if any(not M[list(c)].all(0).any() for c in itertools.combinations(range(m), z))); assert s <= k; w = max(w, s)
say(f'(f) smallest group without a common action never exceeds the number of actions (2 to 5) in 4,000 random families; largest seen {w}; sharp example: world i excludes only action i')
open('results/PAIRS/p1.txt', 'w').write('\n'.join(out) + '\n')
