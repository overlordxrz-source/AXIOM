"""R6. Own check of two review findings. (a) UPPER bounds in model I for random sets: take the mixture p from the grid program, evaluate F(p,t) = best decoder's worst list at each t of a fine grid, add the Lipschitz allowance (slot costs move at most sum(L) <= 1/2 per unit of t). (b) r4's mixing check for K = 4: does a 2% share of R' raise the regret above A*?"""
import sys; src = open('experiments/f010_random/r3_general.py').read(); exec(src[src.index('import sys'):src.index("if part == 'a'")].replace('part = sys.argv[1]', "part = 'x'"))
def F(n, K, p, t):
    L = Lm(n); steps = [(0.,) * q + (1.,) * (n - q) for q in range(n + 1)]; Ss = list(itertools.combinations(range(n), K)); cells = {}; A = []; 
    for q, a in enumerate(steps):
        for s, S in enumerate(Ss): cells.setdefault((s, tuple(a[i] for i in S)), len(cells))
    m = len(cells); N = m * (n + 1) + 1; Au = np.zeros((n + 1, N)); Ae = np.zeros((m, N)); be = np.zeros(m)
    for (s, o), c in cells.items(): Ae[c, c * (n + 1):(c + 1) * (n + 1)] = 1; be[c] = p[s]
    for q, a in enumerate(steps):
        cs = [cost(L, a, t, j) for j in range(n + 1)]; Au[q, -1] = -1
        for s, S in enumerate(Ss): c = cells[s, tuple(a[i] for i in S)]; Au[q, c * (n + 1):(c + 1) * (n + 1)] = cs
    z = np.zeros(N); z[-1] = 1; o = linprog(z, A_ub=Au, b_ub=np.zeros(n + 1), A_eq=Ae, b_eq=be, bounds=(0, None), method='highs'); assert o.status == 0; return o.fun
for n, K, h in ((2, 1, .004), (3, 2, .001), (4, 2, .002), (4, 3, .001), (5, 2, .002), (5, 3, .002), (5, 4, .0005)):   # first run used .004 everywhere: allowance too large at (3,2), (4,3), (5,4)
    g = np.arange(h / 2, 1, h)
    lo, p = sets(n, K, list(np.linspace(.02, .98, 25)), 1); p = np.maximum(p, 0); p = np.array(p) / sum(p); vals = [F(n, K, p, t) for t in g]; up = max(vals) + h / 2 * sum(Lm(n))
    k = np.argsort(vals)[-1]; fine = max(F(n, K, p, t) for t in np.linspace(g[k] - h, g[k] + h, 9)); say(f'(a) n={n}, K={K}: lower {lo / Astar(n, K):.4f}, seen maximum {fine / Astar(n, K):.4f}, upper bound {up / Astar(n, K):.4f} of A*; below A*: {up < Astar(n, K)}')
r4 = open('experiments/f010_random/r4_checks.py').read() if __import__('os').path.exists('experiments/f010_random/r4_checks.py') else open(__import__('glob').glob('experiments/f010_random/r4*.py')[0]).read()
b = r4[r4.index('def Hs('):r4.index("open('results/F010_RANDOM/r4.txt'")].replace('((2, 1), (3, 1), (4, 1), (3, 2), (4, 2), (5, 2), (4, 3), (5, 3))', '((4, 2), (5, 4), (6, 4))').replace('pts = sorted({0., 1., c, c * .5, c * .97, min(1, c * 1.03 + .01), .25, .5, .75})', 'pts = sorted({0., 1., c, c * .97, min(1, c * 1.03 + .01), .5})'); say('(b) coarser lists than r4; here R\' decodes from the first bracket, so on the list of ones it pays nothing (the review spells R\' out differently and needs a smaller share for K >= 4):'); exec(b)
open('results/F010_RANDOM/r6.txt', 'w').write('\n'.join(out) + '\n')
