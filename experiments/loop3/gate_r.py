"""Gate R, see GATE_R.md: writes the tries. gate_r.py RAW TREES N SEED OUT [exclude-seed exclude-n]"""
import sys, numpy as np, collections as C
exec(open('experiments/loop3/sample.py').read().split("r = np.random.default_rng")[0].replace('sys.argv[1]', repr(sys.argv[1]))); nm = [x[3] for x in P]; S, Sp = R['S'], R['Sp']; n = len(P); ok = lambda s: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in s) and '_private' not in s
T = [l.rstrip('\n').split('\t')[1].split(' ') for l in open(sys.argv[2])]; EQ = [l.rstrip('\n').split('\t')[2].split(' ') for l in open(sys.argv[2])]; AR = {'P': 2, 'L': 1, 'T': 2}; sys.setrecursionlimit(100000)
def parse(t):
    def rec(p):
        k = t[p]; a = int(k[1:]) + 1 if k[0] == 'A' else 1 if k[0] == 'J' else AR.get(k, 0); p += 1; ch = []
        for _ in range(a): c, p = rec(p); ch.append(c)
        return (k, ch), p
    return rec(0)[0]
def body(t):
    while t[0] == 'P': t = t[1][1]
    return t
def hyps(t):
    h = []
    while t[0] == 'P': h.append(t[1][0]); t = t[1][1]
    return h
def syms(t): return {t[0]} if t[0][0] == 'C' else set().union(*[syms(c) for c in t[1]]) if t[1] else set()
def phi(t): return t[1][0][0] if t[0] == 'A1' and t[1][0][0][0] == 'C' else None   # head of a one-argument application
def neq(t): return (t[0] == 'A2' and t[1][0][0] == 'C:Eq') + sum(neq(c) for c in t[1])
isv = lambda t: t[0][0] == 'V'
faithful = []; laws = C.defaultdict(list); sets = [set(S[Sp[i]:Sp[i + 1]].tolist()) for i in range(n)]; post = C.defaultdict(list)
for i in range(n):
    for s in sets[i]: post[s].append(i)
post = {k: np.array(v) for k, v in post.items()}; trees = [parse(t) if t[0] else None for t in T]; last = q[fam[q] == 0][-1]
def eqphi(t):   # Eq (φ a) (φ b) with variables a, b
    if t[0] == 'A2' and t[1][0][0] == 'C:Eq' and phi(t[1][1]) and phi(t[1][1]) == phi(t[1][2]) and isv(t[1][1][1][1]) and isv(t[1][2][1][1]): return phi(t[1][1]), t[1][1][1][1][0], t[1][2][1][1][0]
eqv = lambda t, a, b: t[0] == 'A2' and t[1][0][0] == 'C:Eq' and t[1][1][0] == a and t[1][2][0] == b
for i in range(last + 1):
    t = trees[i]
    if t is None or not ok(nm[i]): continue
    b = body(t); h = hyps(t)
    if len(h) == 1 and eqphi(h[0]) and eqv(b, *eqphi(h[0])[1:]): faithful.append((i, eqphi(h[0])[0], f'apply _root_.{nm[i]}', EQ[i][1]))
    if not h and b[0] == 'A2' and b[1][0][0] == 'C:Iff':
        x, y = b[1][1], b[1][2]
        if eqphi(x) and eqv(y, *eqphi(x)[1:]): faithful.append((i, eqphi(x)[0], f'apply (_root_.{nm[i]}).mp', EQ[i][1]))
        elif eqphi(y) and eqv(x, *eqphi(y)[1:]): faithful.append((i, eqphi(y)[0], f'apply (_root_.{nm[i]}).mpr', EQ[i][0]))
    if b[0] == 'A2' and b[1][0][0] == 'C:Eq' and b[1][1][0] == 'A1' and phi(b[1][1]) and not isv(b[1][1][1][1]): f = phi(b[1][1]); laws[f].append((i, syms(b[1][1][1][1]), syms(b[1][2])))
    if b[0] == 'A2' and b[1][0][0] == 'C:Iff':
        l, r = syms(b[1][1]), syms(b[1][2])
        for f in r - l: laws[f].append((i, l, r))
    if b[0] == 'A2' and b[1][0][0] == 'C:Iff' and False: pass
print(len(faithful), 'faithful facts;', len({f for _, f, _, _ in faithful}), 'maps;', sum(len(laws[f]) for f in {f for _, f, _, _ in faithful}), 'carrying laws')
def order(sy, i, skip=()):
    acc = np.zeros(i); nr = np.ones(i)
    for s in sy:
        p = post.get(s, np.zeros(0, int)); p = p[:np.searchsorted(p, i)]; acc[p] += np.log((i + 1) / (len(p) + 1)) ** 2
    v = acc / np.sqrt(np.maximum(size[:i], 1)); return [int(j) for j in np.argsort(-v, kind='stable')[:400] if ok(nm[j]) and int(j) not in skip and v[j] > 0]
size = np.diff(Sp).astype(float); cs = {}   # tree symbols 'C:name' -> S ids are matched through facts: build the map by co-occurrence of single facts
raws = [l.split('\t')[6].split(',') for l in open(sys.argv[1])] if False else None
sid = {}; 
for i, r in enumerate(P):
    for x, s in zip([x.rsplit('*', 1)[0] for x in r[6].split(',') if x], S[Sp[i]:Sp[i + 1]]): sid['C:' + x] = int(s)
cand = []
for i in q[fam[q] == 0]:
    i = int(i); ps = syms(trees[i]) if trees[i] else set(); M = []
    if trees[i] is None: continue
    b = body(trees[i]); about = EQ[i][sum(map(neq, hyps(trees[i])))] if b[0] == 'A2' and b[1][0][0] == 'C:Eq' else None
    for j, f, ap, dom in faithful:
        if j >= i or about is not None and dom != about: continue   # an equation is reduced only by a map FROM the kind of thing it is about
        fs = [s for s in sets[j] if s != sid.get(f)]; rare = min(fs, key=lambda s: np.searchsorted(post[s], i)) if fs else None
        if rare is None or rare not in sets[i] or sid.get(f) in sets[i] and False: continue
        lw = [(k, l, r) for k, l, r in laws[f] if k < i and l and l <= ps | {f} and rare in sets[k]]
        if lw: M.append((j, f, ap, lw, rare))
    seen = set(); M = [m for m in sorted(M, key=lambda m: -len(m[3])) if not (m[1] in seen or seen.add(m[1]))]
    if M: cand.append((i, M))
print(len(cand), 'of', int((fam[q] == 0).sum()), 'number problems have a map with a carrying law')
def pick(N, seed, ban=()): r = np.random.default_rng(seed); c = [x for x in cand if x[0] not in ban and ok(nm[x[0]])]; return [c[k] for k in sorted(r.choice(len(c), min(N, len(c)), replace=False))]
ban = {i for i, _ in pick(int(sys.argv[7]), int(sys.argv[6]))} if len(sys.argv) > 6 else (); rng = np.random.default_rng(5); J = lambda l: ', '.join('_root_.' + nm[j] for j in l)
import os; bad = {'simp': set(), 'grind': set()}
if os.environ.get('REJECT'):
    for l in open(os.environ['REJECT']): a, r, _ = l.split('\t'); (bad[a.split(':')[1]].add(int(a.split(':')[0])) if r != '1' else None)
def tac(ap, lw, fs):   # three finishers, each its own run with its own limit; the reduction step comes first where there is one; facts an engine cannot take are left out for that engine
    pre = f'(try {ap}); ' if ap else ''; l = list(lw) + [x for x in fs if x not in lw]; f = lambda e: J([x for x in l if x not in bad[e]]); lw = [x for x in lw if x not in bad['simp']]; g = f'(try simp only [{J(lw)}]); ' if ap and lw else ''
    return [f"(intros; {pre}simp_all only [{f('simp')}])", f'(intros; {pre}{g}solve_by_elim [{J(l)}])', f"(intros; {pre}{g}grind only [{f('grind')}])"]
with open(sys.argv[5], 'w') as o:
    for i, M in pick(int(sys.argv[3]), int(sys.argv[4]), ban):
        w = lambda arm, k, s: [o.write(f'{i}:{arm}:{k}:{e}\t{nm[i]}\t{x}\n') for e, x in zip(('simp', 'elim', 'grind'), s)]; A = order(sets[i], i); w('A', 0, tac('', [], A[:64])); w('A', 1, tac('', [], A[64:128] or A[:32]))
        for k, (j, f, ap, lw, rare) in enumerate((M * 2)[:2]):
            L = sorted(lw, key=lambda x: (-len(x[1]), x[0]))[:24]; tr = (sets[i] - {rare}) | {sid[s] for _, _, r in L for s in r if s in sid} | {sid[f]}; ids = [x[0] for x in L]; fs = order(tr, i, set(ids))[:64 - len(ids)]
            if len(M) == 1 and k: fs = order(tr, i, set(ids))[64 - len(ids):128 - 2 * len(ids)] or fs
            ot = [x[0] for x in laws[f] if x[0] < i and x[0] not in {y[0] for y in lw}]; wr = [int(x) for x in rng.permutation(ot)[:len(ids)]]
            w('R', k, tac(ap, ids, fs)); w('F', k, tac('', ids, [j] + fs)); w('W', k, tac(ap, wr, fs))
