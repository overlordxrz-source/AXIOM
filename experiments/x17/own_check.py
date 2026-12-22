"""My own check of gate A's counting, independent of the sampled candidates: list EVERY legal one-variable candidate up to a size limit, compute its probability directly from the definition, and count how many come before a target. Compare with the sampled place.
Forecast: within a factor 1.3 for targets whose place is under 300 (.8). Negative control: scoring with a different model must give different places."""
import sys; sys.argv = ['x']; sys.path.insert(0, 'experiments/x17'); from gate_a import *
out = []; say = lambda s: (out.append(s), print(s, flush=True)); r = np.random.default_rng(0); x0 = ('v', 0)
def lp_prod(m, th): fs = m[1]; return math.log(th['K'][kI[len(fs)]]) + sum(math.log(th['T'][tI[(typ(a), p)]]) + inner(a, th) for a, p in fs) + math.lgamma(len(fs) + 1) - sum(math.lgamma(c + 1) for c in Counter(map(repr, fs)).values())
def inner(a, th):
    if a[0] == 'v': return 0.   # one variable: probability 1 of naming it
    if a[0] == 'F': return lp_prod(a[2], th)
    ms = [m for m in a[1] if m[1]]; return math.log(th['S'][sI[(len(ms), int(len(ms) < len(a[1])))]]) + sum(lp_prod(m, th) for m in ms) + math.lgamma(len(ms) + 1) - sum(math.lgamma(c + 1) for c in Counter(map(repr, ms)).values())
def build(th, bound):  # all canonical one-variable trees with probability above bound (branch and bound on log-probability)
    mono = [('M', ((x0, p),)) for p in PO]; seen = {}
    def add_(t):
        s = eval(repr(t), {}); 
        if repr(s) in seen: return
        l = lp_prod(s, th)
        if l >= bound: seen[repr(s)] = (l, s)
    S1 = [('S', tuple(sorted(c, key=repr))) for c in [(m, ('M', ())) for m in mono] + [(a, b) for a, b in itertools.combinations(mono, 2)] + [(a, b, ('M', ())) for a, b in itertools.combinations(mono, 2)]]; F1 = [('F', t, m) for t in TY[2:] for m in mono]; A1 = S1 + F1
    A2 = [('F', t, ('M', ((a, '1'),))) for t in TY[2:] for a in A1] + [('S', tuple(sorted((('M', ((a, p),)), ('M', ())), key=repr))) for a in F1 + S1 for p in PO[:8]] + [('S', tuple(sorted((('M', ((a, p),)), m, ('M', ())), key=repr))) for a in F1 + S1 for p in PO[:6] for m in mono[:6]] + [('S', tuple(sorted((('M', tuple(sorted(((a, p), (x0, q)), key=repr))), ('M', ())), key=repr))) for a in F1 + S1 for p in PO[:6] for q in PO[:6]] + [('S', tuple(sorted((('M', ((a, '1'),)), ('M', ((b, '1'),))), key=repr))) for a, b in itertools.combinations_with_replacement(F1, 2)]
    for a in A1 + A2:
        for p in PO:
            add_(('M', ((a, p),)))
            for q in PO: add_(('M', tuple(sorted(((a, p), (x0, q)), key=repr))))
    fa = [(a, p) for a in A1 for p in PO[:8]]
    lim = [(a, p) for a, p in fa if math.log(th['T'][tI[(typ(a), p)]]) + inner(a, th) > bound]
    for u, v in itertools.combinations_with_replacement(lim, 2): add_(('M', tuple(sorted((u, v), key=repr))))
    return seen
def num(t): return M(float(r.uniform(.5, 2)), tuple((num_a(a), Q(p)) for a, p in t[1]))
def num_a(a): return a if a[0] == 'v' else ('F', a[1], num(a[2])) if a[0] == 'F' else ('S', tuple(num(m) if m[1] else M(float(r.uniform(.5, 2)), ()) for m in a[1]))
def legal(s):
    t = ('M', 1., tuple((num_a(a), Q(p)) for a, p in s[1]))
    return ok(t, 1, r) == s
W = World('nat'); E = sum((e[0] for e in W.ev), []); c = contents(E); N = 0; R = []; D = []
tg = [k for k in range(len(W.items)) if W.items[k][2] == 1]; pl = {k: W.place(k, flat(c)) for k in tg}; use = []
for k in sorted(tg, key=lambda k: pl[k][0]):
    if pl[k][0] < 300 and W.form[k] not in {W.form[j] for j in use}: use.append(k)
bound = min(-pl[k][1] * math.log(2) for k in use) - 1e-6; L = build(c, bound); good = [l for l, s in L.values() if legal(s)]; good = np.array(good); flat0 = {k: v for k, v in B0.items()}
for k in use:
    a = lp_prod(W.items[k][1], c); assert abs(a + pl[k][1] * math.log(2)) < 1e-9; e = 1 + (good > a + 1e-9).sum() + .5 * ((abs(good - a) <= 1e-9).sum()); w = W.place(k, flat(B0))[0]; R.append(pl[k][0] / e); D.append(w / e); say(f'   {show(W.items[k][1]):28s} listed place {e:7.1f}   sampled place {pl[k][0]:7.1f}')
R = np.array(R); say(f'{len(use)} targets, {len(good)} legal candidates listed: sampled / listed place median {np.median(R):.2f}, range {R.min():.2f} to {R.max():.2f}; within a factor 1.3: {np.mean((R < 1.3) & (R > 1 / 1.3)):.0%}; control with the memoryless model: within 1.3 in {np.mean((np.array(D) < 1.3) & (np.array(D) > 1 / 1.3)):.0%}')
open('results/X17/gateA/own_check.txt', 'w').write('\n'.join(out) + '\n')
