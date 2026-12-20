"""X14 engine. No reference surface anywhere. Two parts:
 A transfer  : does practice with correspondences help to match two surfaces that are BOTH of unfamiliar kinds?
 B compose   : are relations learned along a chain of paired kinds inherited by kinds never paired with each other?
Network, losses, optimiser and sizes are X12's. Differences: (1) no pair, question or read-out uses the reference surface; those pairs are ordinary pairs of two kinds;
(2) part B restricts which kinds are paired. A pair that crosses from the first half of the kinds to the second shows x on one side and twist(x) on the other; every other pair shows x on both.
COUNTERFACTUAL: chain1 and chain2 have the same start, the same random stream and the same numbers everywhere, except the readings on the far side of the middle link (twist 1 or twist 2)."""
import functools, os, sys, time, numpy as np, torch
sys.path[:0] = ['experiments/x12', 'experiments/x11']; from x12 import E, KINDS, Surf, energy, WORLD, H, act, NS, NU
def newpop(i):
    """a population unlike the practised one: three independent attributes, each a random beta law or a mixture of two. Redrawn until, under the best of the 48 turns, the three quantile curves differ from the practised ones by at least .10 on average"""
    r = np.random.default_rng([i, 1400]); u = (np.arange(64) + .5) / 64; base = np.quantile(WORLD['asym'](np.random.default_rng(1399), 40000), u, 0)
    while True:
        P = [(np.exp(r.uniform(-.3, 2.3, (2, 2))), r.uniform(.3, .7) if r.random() < .4 else 1.) for _ in range(3)]
        def f(rng, n, P=P): return .05 + .9 * np.stack([np.where(rng.random(n) < w, rng.beta(*a[0], n), rng.beta(*a[1], n)) for a, w in P], 1)
        q = np.quantile(f(np.random.default_rng(1398), 40000), u, 0); d = min(np.abs(np.sort(act(h, q), 0) - base).mean() for h in H)
        if d >= .10: f.gap = d; return f
NPOP = 6; WORLD.update({f'new{i}': newpop(i) for i in range(NPOP)})
_q = np.random.default_rng(1401); QX = {w: np.sort(WORLD[w](_q, 200000), 0) for w in WORLD}; _g = (np.arange(200000) + .5) / 200000
TWIST = os.environ.get('X14_TWIST', 'full'); LABEL = os.environ.get('X14_LABEL', '1') == '1'; NAMES = list(KINDS); FIXED = os.environ.get('X14_FIXED', '1') == '1'
@functools.lru_cache(None)
def nodes(seed):
    """part B: the 16 representations. FIXED: one surface of each kind, drawn once per seed, always the same and never turned; otherwise a new instance at every draw"""
    if not FIXED: return dict(KINDS)
    o = {}
    for i, (k, mk) in enumerate(KINDS.items()): f = mk(np.random.default_rng([seed, 1407, i])); o[k] = lambda rng, f=f: f
    return o
def show(mk, world, rng, fixed): return Surf(mk, world, rng, H[0] if fixed else None)
class Named(E.Phi):
    """part B: the same network, told which of the 16 kinds a surface is of (one learned vector per kind, added to every reading). It is not told the groups, the graph or any relation"""
    def __init__(s): super().__init__(); s.kind = torch.nn.Embedding(16, 96); torch.nn.init.normal_(s.kind.weight, 0., .3)
    def forward(s, r, U, k):
        e = s.kind(k)[:, None]; h, u = s.i(r) + e, s.i(U) + e
        for c in s.enc: u = c(u)
        for j in range(2): h = h + s.x[j](s.n[j](h), u, u, need_weights=False)[0]; h = h + s.ff[j](s.n[2 + j](h))
        return s.o(h) / E.M ** .5
class Twist:
    """a symmetry of the population's quantiles: attribute j of twist(x) has the rank of attribute p[j] (reversed if s[j] < 0). Keeps the population exactly, also the lopsided one (attributes are independent)"""
    def __init__(s, p, sg, world='asym'): s.p, s.s, s.Q = tuple(p), tuple(sg), QX[world]
    def __call__(s, x):
        o = np.empty_like(x)
        for j in range(3): u = np.interp(x[:, s.p[j]], s.Q[:, s.p[j]], _g); o[:, j] = np.interp(u if s.s[j] > 0 else 1 - u, _g, s.Q[:, j])
        return o
    def inv(s): q = np.argsort(s.p); t = Twist(q, [s.s[i] for i in q]); t.Q = s.Q; return t
def twist(seed, k=1, world='asym'):
    """two twists per seed, k = 1 or 2. full: each moves every attribute, and they send every attribute to different places. flip: each reverses two of the three attributes; natural, twist 1 and twist 2 are then equally far apart"""
    r = np.random.default_rng([seed, 1402])
    if TWIST == 'flip': o = r.permutation(3); s = np.full(3, -1); s[o[k - 1]] = 1; return Twist((0, 1, 2), s, world)
    if TWIST == 'cycle': return Twist([(1, 2, 0), (2, 0, 1)][(r.integers(2) + k - 1) % 2], (1, 1, 1), world)
    c = [(1, 2, 0), (2, 0, 1)]; i = r.integers(2); s1, s2 = r.choice([-1, 1], 3), r.choice([-1, 1], 3); return Twist(c[i], s1, world) if k == 1 else Twist(c[1 - i], s2, world)
def askedrules(seed):
    """the rules asked at test: ten that no network was trained on (nor a near copy, 90% agreement), then ten practised ones"""
    ids, _, new, _ = E.rules(seed, E.blind().RULES); return torch.cat([torch.tensor([k.__closure__[0].cell_contents for k in new]), ids[:10]])
def groups(seed): K = list(KINDS); o = np.random.default_rng([seed, 1403]).permutation(len(K)); return [[K[i] for i in o[4 * g:4 * g + 4]] for g in range(4)]          # halves: groups 0, 1 and groups 2, 3
EDGES = dict(chain=[(0, 1), (1, 2), (2, 3)], cut=[(0, 1), (2, 3)], mid=[(1, 2)], direct=[(a, b) for a in range(4) for b in range(a + 1, 4)])
def free(makers):
    """part A: two kinds drawn independently, as X12 did for its ordinary pairs"""
    return lambda rng: (makers[rng.integers(len(makers))], None, makers[rng.integers(len(makers))], None)
def graph(seed, name):
    """part B: an edge of the graph, then a kind from each end; random order. name: chain1, chain2, mid1, mid2, direct1, cut (the digit picks the twist)"""
    k = int(name[-1]) if name[-1].isdigit() else 1; G, tw, e, N = groups(seed), twist(seed, k), EDGES[name.rstrip('12')], nodes(seed)
    def f(rng):
        a, b = e[rng.integers(len(e))]; x = (a < 2) != (b < 2); a, b = (a, b) if rng.random() < .5 else (b, a); return N[G[a][rng.integers(4)]], tw if x and a > 1 else None, N[G[b][rng.integers(4)]], tw if x and b > 1 else None
    return f
def train(seed, mode, makers, pairs, world, keys, steps, B=12, Q=32, G=24, m=24, pw=1., log=None, label=False):
    """mode: true (right partner), none (pair term computed, weight 0), same (item matched to itself on one surface, read with other context). pairs(rng) -> maker, twist or None, maker, twist or None"""
    torch.manual_seed(seed); net = Named() if label else E.Phi(); ix = {f: i for i, f in enumerate(makers)}; fx = label and FIXED; run = (lambda r, U, f: net(r, U, torch.tensor([ix[q] for q in f]))) if label else (lambda r, U, f: net(r, U)); lt = torch.nn.Parameter(torch.tensor(0.)); rng = np.random.default_rng([seed, 1404]); W = WORLD[world]
    opt = torch.optim.AdamW([*net.parameters(), lt], lr=1e-3, weight_decay=1e-4); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, steps); t = time.time(); T = []; ten = lambda v: torch.tensor(np.stack(v)); nrm = lambda g: g / (g - g.mean((0, 1))).pow(2).sum(-1).mean().sqrt(); ce = torch.nn.functional.cross_entropy
    for k in range(steps):
        c = int(round(2 ** rng.uniform(1.5, 6))); n = c + Q; R, Us, KA, K1, K2 = [], [], [], [], []
        for _ in range(B): mk = makers[rng.integers(len(makers))]; KA.append(mk); I = show(mk, world, rng, fx); key = keys[rng.integers(len(keys))]; a, b = W(rng, n), W(rng, n); y = (key(a) < key(b))[:, None]; R.append(I(np.concatenate([np.where(y, a, b), np.where(y, b, a)]))); Us.append(I.U[:NS])
        P1, P2, V1, V2, VB = [], [], [], [], [[], []]
        for _ in range(G): x = W(rng, m); f1, t1, f2, t2 = pairs(rng); K1.append(f1); K2.append(f2); I, J = show(f1, world, rng, fx), show(f2, world, rng, fx); P1.append(I(t1(x) if t1 else x)); P2.append(J(t2(x) if t2 else x)); V1.append(I.U[:NS]); V2.append(J.U[:NS]); VB[0].append(I.U[NS:2 * NS]); VB[1].append(J.U[NS:2 * NS])
        f = run(ten(R), ten(Us), KA); d = f[:, :n] - f[:, n:]; D, q = d[:, :c], d[:, c:]; w = D.transpose(1, 2) @ torch.linalg.solve(D @ D.transpose(1, 2) + (net.lam.exp() + 1e-3) * torch.eye(c), torch.ones(B, c, 1)); z = (q @ w)[..., 0] * net.sc.exp(); ans = torch.nn.functional.softplus(-z).mean()
        g = nrm(run(ten(P1 + P2), ten(V1 + V2), K1 + K2)); p1, p2 = g[:G], g[G:]; en = energy(p1, p2).mean(); tgt = torch.arange(m).expand(G, m); q1, q2 = p1, p2
        if mode == 'same': q1, q2 = g, nrm(run(ten(P1 + P2), ten(VB[0] + VB[1]), K1 + K2)); tgt = tgt.repeat(2, 1)
        S = -torch.cdist(q1, q2).pow(2) * lt.exp() * 4; pair = .5 * (ce(S.reshape(-1, m), tgt.reshape(-1)) + ce(S.transpose(1, 2).reshape(-1, m), tgt.reshape(-1)))
        loss = ans + en + (0. if mode == 'none' else pw) * pair; opt.zero_grad(); loss.backward(); gn = torch.nn.utils.clip_grad_norm_([*net.parameters(), lt], 1.); opt.step(); sch.step()
        T.append([float((z > 0).float().mean()), float(en.detach()), float((S.argmax(2) == tgt).float().mean()), float(gn), float(lt.detach())])
        if log and (k + 1) % log == 0: print(mode, k + 1, np.mean(T[-log:], 0).round(3), round(time.time() - t), 's', flush=True)
    return net.eval(), dict(s=round(time.time() - t), train=np.mean(T[-200:], 0).round(4).tolist())
