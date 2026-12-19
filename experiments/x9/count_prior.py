"""X9 count before build (exploratory, TRAINING families only). Memory as a learned prior instead of extra leaves:
how many programs come before the known rule when programs are tried in order of description length?
Exact counts by dynamic programming over (context, type, cost in 1/4 bits); no search is run. Leave-one-out: the prior
for family F is learned from the reference rules of the OTHER six (as if all had been solved: an upper bound on what
memory can give). Priors: size (plain, as in X8) | uniform grammar | unigram (which pieces occur) | bigram (which piece
occurs in which slot) | bigram with fragments as productions | bigram with children shuffled over slots (control).
Forecasts: bigram+fragments puts T5 below 1e7 (p=.5) and T7 below 20,000 (p=.5); shuffled worse than bigram on the
total (p=.85); bigram better than unigram on >= 5 of 7 (p=.5)."""
import sys, math, collections, numpy as np
sys.path.insert(0, 'experiments/x8')
import dsl, engine
from train_families import FAMILIES
FID = list(FAMILIES); REF = dsl.REFERENCE; A = 0.5; Q = 4
def inst(f): return FAMILIES[f].gen(7, np.random.default_rng(1))
def walk(node, I, ctx, frag_ids, out):
    """(ctx, type, label) for each production in the derivation; fragments also recorded as alternatives."""
    t = dsl.typeof(node, I)
    if frag_ids is not None:
        i = frag_ids.get(engine.abstract(node)[0])
        if i is not None: out.append((ctx, t, ('L', i)))
    if not isinstance(node, tuple): out.append((ctx, t, 'const')); return
    out.append((ctx, t, node[0]))
    if node[0] != 'attr':
        for k, c in enumerate(node[1:]): walk(c, I, (node[0], k), frag_ids, out)
def rank(f, mode, seed=0):
    I = inst(f); others = [g for g in FID if g != f]; target = REF[f]
    frags = []
    if mode == 'bigram+frag':
        for g in others:
            for e in engine.schemas_of(REF[g]):
                if e not in frags and e[1] > 0: frags.append(e)
    ids = {e[0]: i for i, e in enumerate(frags)} if frags else None
    E = []
    if mode != 'uniform':
        for g in others: walk(REF[g], inst(g), 'ROOT', ids, E)
    if mode == 'shuffled':
        r = np.random.default_rng(seed).permutation(len(E)); E = [(E[i][0], E[i][1], E[j][2]) for i, j in enumerate(r)]
    if mode == 'unigram': E = [('*', t, l) for _, t, l in E]
    C = collections.Counter((c, l) for c, _, l in E)
    leaves = dsl._leaves(I, ()); bound = {}
    for i, e in enumerate(frags):
        for q in engine.instantiate(e, I): bound.setdefault(dsl.typeof(q, I), {}).setdefault(i, []).append(q)
    prods = {}
    def productions(ctx, t):
        """[(cost, label, multiplicity, argument types or None)] for one context and type"""
        c = '*' if mode == 'unigram' else ctx
        if (c, t) in prods: return prods[c, t]
        P = []
        for op, sl in dsl.SIGS.items():
            s = [a for a, o in sl if o == t]
            if s: P.append((op, s, 0))
        na = sum(1 for p in leaves[t] if isinstance(p, tuple)); nc = len(leaves[t]) - na
        if na: P.append(('attr', None, na))
        if nc: P.append(('const', None, nc))
        for i, qs in bound.get(t, {}).items(): P.append((('L', i), None, len(qs)))
        w = [C[c, l] + A for l, _, _ in P]; Z = sum(w); out = []
        for (l, s, m), x in zip(P, w):
            k = len(s) if s else m; cost = max(1, round(Q * -math.log2(x / Z / k)))
            if s: out += [(cost, l, 1, a) for a in s]
            else: out.append((cost, l, m, None))
        prods[c, t] = out; return out
    def cost_of(node, ctx):
        t = dsl.typeof(node, I); P = productions(ctx, t); best = math.inf
        for c, l, m, a in P:
            if isinstance(l, tuple):
                if node in bound[t][l[1]]: best = min(best, c)
            elif not isinstance(node, tuple): best = min(best, c) if l == 'const' else best
            elif l == node[0] and (a is None or tuple(dsl.typeof(x, I) for x in node[1:]) == tuple(a)):
                best = min(best, c + (0 if a is None else sum(cost_of(x, (l, k)) for k, x in enumerate(node[1:]))))
        return best
    want = dsl.SOL_TYPE[FAMILIES[f].sol_type]; B = cost_of(target, 'ROOT'); memo = {}
    def N(ctx, t):
        key = ('*' if mode == 'unigram' else ctx, t)
        if key not in memo: memo[key] = np.zeros(B + 1); memo[key][:] = np.nan
        return memo[key]
    # fill by increasing cost (every production costs >= 1)
    keys = {}; stack = [('ROOT', want)]
    while stack:
        k = stack.pop(); k2 = ('*' if mode == 'unigram' else k[0], k[1])
        if k2 in keys: continue
        keys[k2] = np.zeros(B + 1)
        for c, l, m, a in productions(*k):
            if a: stack += [((l, j), u) for j, u in enumerate(a)]
    for b in range(1, B + 1):
        new = {}
        for k in keys:
            v = 0.0
            for c, l, m, a in productions(*k):
                r = b - c
                if a is None: v += m * (r == 0); continue
                if r < len(a): continue
                T = [keys['*' if mode == 'unigram' else (l, j), u] for j, u in enumerate(a)]
                if len(T) == 1: v += T[0][r]
                elif len(T) == 2: v += float(T[0][:r + 1] @ T[1][r::-1])
                else: v += float(np.convolve(T[0][:r + 1], T[1][:r + 1])[:r + 1] @ T[2][r::-1])
            new[k] = v
        for k, v in new.items(): keys[k][b] = v
    R = keys['*' if mode == 'unigram' else 'ROOT', want]; return R[:B].sum() + 1, R[:B + 1].sum(), B / Q
def size_rank(f):
    I = inst(f); S = dsl.size(REF[f]); w = dsl.SOL_TYPE[FAMILIES[f].sol_type]; b = {1: {t: len(v) for t, v in dsl._leaves(I, ()).items()}}
    for s in range(2, S + 1):
        c = collections.Counter()
        for op, sl in dsl.SIGS.items():
            for a, o in sl:
                for sp in dsl._compositions(s - 1, len(a)): c[o] += math.prod(b[z].get(t, 0) for z, t in zip(sp, a))
        b[s] = c
    c = np.cumsum([b[s].get(w, 0) for s in range(1, S + 1)]); return (c[-2] + 1 if S > 1 else 1), c[-1]
if __name__ == '__main__':
    M = ['uniform', 'unigram', 'bigram', 'bigram+frag', 'shuffled']; tot = collections.Counter()
    print('programs tried up to and including the last tie (worst case), unpruned; bits in brackets'); print('family  size-order ', '  '.join(f'{m:>18s}' for m in M))
    for f in FID:
        row = [size_rank(f)[1]]; tot['size'] += row[0]; s = f'{f}  {row[0]:>12.3g}'
        for m in M:
            rs = [rank(f, m, sd) for sd in (range(5) if m == 'shuffled' else (0,))]; r = np.exp(np.mean([math.log(x[1]) for x in rs])); tot[m] += r; s += f'  {r:>10.3g} [{np.mean([x[2] for x in rs]):4.1f}]'
        print(s, flush=True)
    print('total', {k: f'{v:.3g}' for k, v in tot.items()})
