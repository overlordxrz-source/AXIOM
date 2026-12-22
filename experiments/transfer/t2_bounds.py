"""T2. Parts c to f of T1's forecasts, on random problems (four prices, four levels, two reads, all 35 lists, exact ties kept). Policies: all 324 two-read trees."""
import numpy as np, itertools, sys
src = open('experiments/pairs/p6_certificate.py').read(); a = src.index('import numpy'); b = src.index("for n, g in ((3, 3)"); exec(src[a:b]); r = np.random.default_rng(777); n, g = 4, 4; POL = policies(n, g); G = grid(n, g); E = 1e-12
_, ROWS = table(task(G, g, np.ones(n)), g); PP = (ROWS[:, None] // (g + 1) ** np.arange(n)) % (g + 1); SV = np.stack([survive(PP, g, p) for p in POL]).astype(float); can = SV.any(0); wt = lambda lam: table(task(G, g, lam), g)[0][ROWS]
def carried(W, V):
    c = W >= V - E; A = np.unique(SV[:, c], axis=0); m = milp(np.ones(int(c.sum())), constraints=LinearConstraint(A, 1), integrality=np.ones(int(c.sum())), bounds=Bounds(0, 1), options=dict(time_limit=5)); return np.flatnonzero(c)[m.x > .5]
def inv(Ws, Wt): s, t = np.r_[Ws, 0], np.r_[Wt, 0]; return max(0, max((t[i] - t[s >= s[i] - E].min()) for i in range(len(s))))
def one(lam, l2):
    Ws, Wt = wt(lam), wt(l2); Ls, Lt = (SV * Ws).max(1), (SV * Wt).max(1); Vs, Vt = Ls.min(), Lt.min(); O = Ls <= Vs + E; B = carried(Ws, Vs); L = Wt[can & (Ws >= Vs - E)].min(); U = Wt[can & (Ws <= Vs + E)].max(); hi = Lt[O].max(); k = Lt[O] <= Vt + E
    return dict(M=hi - Vt, m=Lt[O].min() - Vt, B=hi - Wt[B].min(), UL=U - L, inv=inv(Ws, Wt), d2=2 * abs(Ws - Wt).max(), worst=Lt.max(), own=np.median(Lt[O]), spread=Lt.max() - Vt, cls='all' if k.all() else 'some' if k.any() else 'none', viol=(L > Vt + E) or (hi > U + E), nopt=O.sum())
base = lambda: np.exp(r.normal(size=n) * .8)
for name, p in (('1%', .01), ('5%', .05), ('10%', .1), ('20%', .2), ('50%', .5), ('100%', 1.), ('unrelated', None)):
    R = []
    for _ in range(150): l1 = base(); l2 = base() if p is None else l1 * np.exp(r.uniform(-1, 1, n) * np.log1p(p)); R.append(one(l1, l2))
    v = lambda k: np.array([x[k] for x in R]); order = all(((v(x) <= v(y) + 1e-9).all()) for x, y in zip(('M', 'B', 'UL', 'inv'), ('B', 'UL', 'inv', 'd2'))); med = lambda k: np.median(v(k) / v('worst'))
    say(f"{name}: violated {v('viol').sum()}, order M<=B<=U-L<=inversion<=2d holds {order} | medians in units of the worst reader's loss: excess {med('M'):.3f}, carried proof {med('B'):.3f}, U-L {med('UL'):.3f}, inversion {med('inv'):.3f}, 2 delta {med('d2'):.3f} | 2 delta below worst reader's loss {np.mean(v('d2') < v('worst') - E):.0%}, below best-to-worst spread {np.mean(v('d2') < v('spread') - E):.0%}, below the old policy's own loss {np.mean(v('d2') < v('own') - E):.0%}; U-L below spread {np.mean(v('UL') < v('spread') - E):.0%} | classes " + ', '.join(f"{c} {np.mean(v('cls') == c):.0%}" for c in ('all', 'some', 'none')))
# d) their loose example: binary words of length 3, read one bit, then a coordinate is asked
D = [d for k in (1, 2, 3) for d in itertools.combinations(range(3), k)]; w = lambda W: np.array([max(W[i] for i in d) for d in D]); S, T = w((3, 2, 1)), w((4, 1, 3)); left = np.array([[i not in d for d in D] for i in range(3)]); V = np.where(left, S, 0).max(1).min(); ok = [k for k in range(7) if S[k] >= V]; pr = [c for z in (1, 2, 3) for c in itertools.combinations(ok, z) if all(left[i][list(c)].any() for i in range(3))]; z = min(map(len, pr)); say(f"d) loose example: source optimum {V}, target loss of the kept reader {np.where(left, T, 0).max(1)[0]}; lower bounds from the smallest proofs ({z} conflicts): {sorted(int(T[list(c)].min()) for c in pr if len(c) == z)}")
# f) ties and direction
W0 = [np.array(x, float) for x in ((4, 2, 1, 1), (1, 1, 1, 1), (1, 1, 2, 4), (2, 1, 1, 2), (1, 2, 1, 1), (1, 1, 2, 2))]; tab = {}; back = 0; tot = 0
for x, y in itertools.permutations(range(len(W0)), 2):
    c0 = one(W0[x], W0[y])['cls']; c1 = one(W0[x] * np.exp(1e-6 * r.normal(size=n)), W0[y] * np.exp(1e-6 * r.normal(size=n)))['cls']; tab[c0, c1] = tab.get((c0, c1), 0) + 1; tot += 1; back += c0 != one(W0[y], W0[x])['cls']
say(f'f) tied weights: class before and after a change of one part in a million: {tab}; class differs in the other direction in {back} of {tot} ordered pairs')
R = [one(base(), base())['nopt'] for _ in range(100)]; say(f'   equally good source policies with random weights: median {np.median(R):.0f} of {len(POL)}')
open('results/TRANSFER/t2.txt', 'w').write('\n'.join(out) + '\n')
