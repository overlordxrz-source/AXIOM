"""gate_r_read.py RESULTS OUT [USED]   Registered reading (all finishers) and the reading declared later (without grind); with USED also after the leak filter.
Leak filter: a closed try counts only if its proof passes the kernel and uses no constant declared at or after the target in library order, apart from the internal theory of grind (prefixes below)."""
import sys, re, collections as C, numpy as np
R = np.load('results/X18/record.npz'); L = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]; out = []; say = lambda s: (out.append(s), print(s)); bad = set()
own = re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
if len(sys.argv) > 3:
    U = [l.rstrip('\n').split('\t') for l in open(sys.argv[3])]; no = [u for u in U if u[1] != '1' or u[3] != 'kernel']; lt = [u for u in U if len(u) > 5 and any(x and not own.match(x) for x in u[5].split(','))]; bad = {u[0] for u in no + lt}
    say(f'closed tries looked into: {len(U)}; not closed again or refused by the kernel: {len(no)}; with a constant from the target or later: {len(lt)}'); say('   most frequent late constants: ' + ', '.join(f'{k} {v}' for k, v in C.Counter(x for u in lt for x in u[5].split(',') if x and not own.match(x)).most_common(8)))
def read(title, eng, filt):
    w = C.defaultdict(lambda: C.defaultdict(int)); e = C.defaultdict(C.Counter); ms = C.Counter()
    for a, r, t in L:
        i, arm, k, g = a.split(':'); ms[arm] += int(t); w[int(i)][arm] |= 0
        if r == '1' and g in eng and not (filt and a in bad): w[int(i)][arm] = 1; e[arm][g] += 1
    I = sorted(w); A = {a: np.array([w[i][a] for i in I]) * 1. for a in 'ARFW'}; f = np.unique(R['mod'][I], return_inverse=True)[1]; m = f.max() + 1; B = np.random.default_rng(0).integers(0, m, (4000, m)); bs = lambda x: np.bincount(f, x, m)[B].sum(1)
    say(f'\n== {title}: {len(I)} problems from {m} files'); [say(f'{dict(A="direct", R="reduction", F="flat (same facts, no step)", W="wrong laws")[a]:28s} closed {A[a].sum():.0f} ({A[a].mean():.1%}); tries by finisher {dict(e[a])}; {ms[a] / len(I) / 1000:.1f} s per problem') for a in 'ARFW']
    q = bs(A['R']) / np.maximum(bs(A['A']), .5); lo, hi = np.percentile(q, [2.5, 97.5]); ra = A['R'].sum() / max(A['A'].sum(), 1); say(f'reduction / direct = {ra:.2f} [{lo:.2f}, {hi:.2f}]'); iv = {}
    for a, b in (('R', 'W'), ('R', 'F'), ('R', 'A'), ('F', 'A'), ('W', 'A')): d = bs(A[a] - A[b]); iv[a + b] = np.percentile(d, [2.5, 97.5]); say(f'   {a} minus {b}: {(A[a] - A[b]).sum():+.0f} [{iv[a + b][0]:+.0f}, {iv[a + b][1]:+.0f}]')
    say(f'   R not A {((A["R"] > 0) & (A["A"] == 0)).sum()}; A not R {((A["A"] > 0) & (A["R"] == 0)).sum()}; F not A {((A["F"] > 0) & (A["A"] == 0)).sum()}; R and neither A nor F {((A["R"] > 0) & (A["A"] + A["F"] == 0)).sum()}; any arm {(sum(A.values()) > 0).sum()}'); say(f'   RULE: {"PASS" if ra >= 1.25 and lo > 1 and iv["RW"][0] > 0 else "FAIL"}')
ALL = ('simp', 'elim', 'grind')
for f in ([False, True] if bad or len(sys.argv) > 3 else [False]): s = ', after the leak filter' if f else ''; read('registered reading, all finishers' + s, ALL, f); read('second reading, without grind' + s, ALL[:2], f)
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
