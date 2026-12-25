"""Independent recount of gate K2 (WIPE.md section 6), written for REVIEW_BORDERS_LAWS.md. Own closure (bit sets, strongly connected parts not needed), own grouping, plus duality.
python3 -I results/BORDERS/review/laws_review.py scratch/laws/full_entries.json"""
import sys, json, re, collections
import numpy as np
n = 4694
d = json.load(open(sys.argv[1]))
num = lambda s: int(s[8:]) - 1

# ---- rebuild the numbered list of laws (at most 4 operations), to get the mirror image (operation reversed) of each law
def trees(k):
    if k == 0: return ['.']
    return [(l, r) for a in range(k) for l in trees(a) for r in trees(k - 1 - a)]
def leaves(t): return 1 if t == '.' else leaves(t[0]) + leaves(t[1])
def strings(k, used=0):
    if k == 0: yield (); return
    for v in range(used + 1):
        for s in strings(k - 1, max(used, v + 1)): yield (v,) + s
def canon(seq):
    m = {}; return tuple(m.setdefault(v, len(m)) for v in seq)
def fill(t, it): return next(it) if t == '.' else (fill(t[0], it), fill(t[1], it))
def flat(t): return (t,) if not isinstance(t, tuple) else flat(t[0]) + flat(t[1])
def rename(l, r):
    s = canon(flat(l) + flat(r)); it = iter(s); shape = lambda t: '.' if not isinstance(t, tuple) else (shape(t[0]), shape(t[1]))
    return fill(shape(l), it), fill(shape(r), it)
laws, idx = [], {}
for tot in range(5):
    for a in range(tot // 2 + 1):
        for L in trees(a):
            for Rr in trees(tot - a):
                for s in strings(leaves(L) + leaves(Rr)):
                    it = iter(s); l, r = fill(L, it), fill(Rr, it)
                    if l == r and tot > 0: continue
                    if rename(r, l) in idx or (l, r) in idx: continue
                    idx[l, r] = len(laws); laws.append((l, r))
def show(t): return 'xyzwuv'[t] if not isinstance(t, tuple) else '(' + show(t[0]) + '*' + show(t[1]) + ')'
print('laws rebuilt', len(laws), '| 43:', *map(show, laws[42]), '| 4512:', *map(show, laws[4511]), '| 4582:', *map(show, laws[4581]))
mir = lambda t: t if not isinstance(t, tuple) else (mir(t[1]), mir(t[0]))
def dual(i):
    l, r = laws[i]; l, r = mir(l), mir(r); a = rename(l, r); return idx[a] if a in idx else idx[rename(r, l)]
D = np.array([dual(i) for i in range(n)]); assert (D[D] == np.arange(n)).all()
print('laws equal to their own mirror image', int((D == np.arange(n)).sum()))

def close(edges):                       # transitive closure with python integers as bit sets, to a fixed point
    out = [1 << i for i in range(n)]; succ = collections.defaultdict(set)
    for a, b in edges: succ[a].add(b)
    ch = True
    while ch:
        ch = False
        for a in range(n):
            x = out[a]
            for b in succ[a]: x |= out[b]
            if x != out[a]: out[a] = x; ch = True
    M = np.zeros((n, n), bool)
    for a in range(n): M[a] = np.unpackbits(np.frombuffer(out[a].to_bytes((n + 7) // 8, 'little'), np.uint8), bitorder='little')[:n]
    return M
imp = [(num(e['variant']['implication']['lhs']), num(e['variant']['implication']['rhs'])) for e in d if e['proven'] and 'implication' in e['variant']]
imp = [(a, b) for a, b in imp if max(a, b) < n]
facts = [(e['filename'][len('equational_theories/'):-5], e['proven'], e['variant']['facts']) for e in d if 'facts' in e['variant']]
def spread(M, fs):                      # all pairs refuted by the list of facts
    R = np.zeros((n, n), bool); T = M.T
    for s, r in fs:
        S = M[s].any(0); B = T[r].any(0)       # laws that follow from an obeyed law; laws that imply a broken law
        R[np.ix_(S, B)] = True
    return R
SMALL = ('Generated/All4x4Tables', 'Generated/TrivialBruteforce', 'SmallMagmas')
def group(f, mode):
    m = re.match(r'Generated/([^/]+)', f)
    if m: return 'Generated/' + m[1]
    if mode == 'rule': return re.sub(r'\d+$', '', f)
    if mode == 'hand apart': return f if f.startswith('ManuallyProved/') else re.sub(r'\d+$', '', f)
    return f                                    # 'all apart'
def report(M, name, mirror, unproven=False):
    byfile = collections.defaultdict(list); fin = collections.Counter()
    for f, ok, q in facts:
        if not ok and not unproven: continue
        s = [i for i in map(num, q['satisfied']) if i < n]; r = [i for i in map(num, q['refuted']) if i < n]
        byfile[f].append((s, r)); fin[f, q['finite']] += 1
        if mirror: byfile[f].append(([D[i] for i in s], [D[i] for i in r]))
    per = {f: spread(M, v) for f, v in byfile.items() if group(f, 'rule') not in SMALL and not f.startswith(SMALL)}
    base = np.zeros((n, n), bool)
    for f, v in byfile.items():
        if f.startswith(SMALL): base |= spread(M, v)
    allr = base.copy()
    for m in per.values(): allr |= m
    settled = int(allr.sum() + M.sum()) - n
    print('\n==', name, '==\nimplied', int(M.sum()) - n, '| refuted', int(allr.sum()), '| contradictions', int((allr & M).sum()), '| settled', settled, '| open', n * (n - 1) - settled, '| by small tables', int(base.sum()), '| remainder', int((allr & ~base).sum()))
    res = {}
    for mode in ('rule', 'hand apart', 'all apart'):
        G = {}
        for f, m in per.items(): g = group(f, mode); G[g] = G[g] | (m & ~base) if g in G else m & ~base
        cnt = np.zeros((n, n), np.int16)
        for m in G.values(): cnt += m
        rows = sorted(((int((m & (cnt == 1)).sum()), int(m.sum()), g) for g, m in G.items()), reverse=True)
        F = {g: any(group(f, mode) == g and k for f, k in fin) for g in G}
        print('%-10s U = %d N = %d | N counting only ways marked finite %d' % (mode, sum(r[1] > 0 for r in rows), sum(r[0] > 0 for r in rows), sum(r[0] > 0 and F[r[2]] for r in rows)))
        if mode != 'hand apart': print('   ' + '; '.join('%s%s %d/%d' % (g, '[finite]' if F[g] else '', a, b) for a, b, g in rows if b))
        res[mode] = (G, F)
    G, F = res['rule']; finp = np.zeros((n, n), bool); inf = finp.copy()
    for g, m in G.items():
        if F[g]: finp |= m
        else: inf |= m
    print('remainder pairs refuted by a way marked finite', int(finp.sum()), '| only by ways not marked finite', int((inf & ~finp).sum()))
    return allr, base
M = close(imp)
allr, base = report(M, 'as registered (no mirror images)', False)
op = ~(allr | M); a, b = np.nonzero(op)
print('open pairs', len(a), '| laws on the left', len(set(a)), sorted(collections.Counter((a + 1).tolist()).items(), key=lambda x: -x[1])[:12], '| laws on the right', len(set(b)))
Mm = M[np.ix_(D, D)]
print('is the mirror map a symmetry of the implied pairs? pairs that differ:', int((M != Mm).sum()))
Rm = allr[np.ix_(D, D)]; print('refuted pairs whose mirror image is not refuted:', int((allr & ~Rm).sum()), '| implied and mirror refuted (must be 0)', int((M & Rm).sum()))
print('open pairs whose mirror image is settled:', int((op & (Rm | Mm)).sum()), '(refuted', int((op & Rm).sum()), ', implied', int((op & Mm).sum()), ')')
report(M, 'with the 21 unproven facts', False, True)
M2 = close(imp + [(int(D[a]), int(D[b])) for a, b in imp])
report(M2, 'with mirror images of every fact and implication', True)
