"""X14 engine. No reference surface anywhere. Two parts:
 A transfer  : does practice with correspondences help to match two surfaces that are BOTH of unfamiliar kinds?
 B compose   : are relations learned along a chain of paired kinds inherited by kinds never paired with each other?
Network, losses, optimiser and sizes are X12's. Differences: (1) no pair, question or read-out uses the reference surface; those pairs are ordinary pairs of two kinds;
(2) part B restricts which kinds are paired, and the second half of the kinds shows twist(x) instead of x."""
import sys, time, numpy as np, torch
sys.path[:0] = ['experiments/x12', 'experiments/x11']; from x12 import E, KINDS, Surf, energy, WORLD, H, act, NS, NU
_q = np.random.default_rng(1401); QX = {w: np.sort(WORLD[w](_q, 200000), 0) for w in WORLD}; _g = (np.arange(200000) + .5) / 200000
class Twist:
    """a symmetry of the population's quantiles: attribute j of twist(x) has the rank of attribute p[j] (reversed if s[j] < 0). Keeps the population exactly, also the lopsided one (attributes are independent)"""
    def __init__(s, p, sg, world='asym'): s.p, s.s, s.Q = tuple(p), tuple(sg), QX[world]
    def __call__(s, x):
        o = np.empty_like(x)
        for j in range(3): u = np.interp(x[:, s.p[j]], s.Q[:, s.p[j]], _g); o[:, j] = np.interp(u if s.s[j] > 0 else 1 - u, _g, s.Q[:, j])
        return o
def twist(seed, world='asym'): r = np.random.default_rng([seed, 1402]); return Twist([(1, 2, 0), (2, 0, 1)][r.integers(2)], r.choice([-1, 1], 3), world)          # every attribute moves
def groups(seed): K = list(KINDS); o = np.random.default_rng([seed, 1403]).permutation(len(K)); return [[K[i] for i in o[4 * g:4 * g + 4]] for g in range(4)]          # groups 0, 1 show x; groups 2, 3 show twist(x)
EDGES = dict(chain=[(0, 1), (1, 2), (2, 3)], cut=[(0, 1), (2, 3)], direct=[(a, b) for a in range(4) for b in range(a + 1, 4)])
def free(makers):
    """part A: two kinds drawn independently, as X12 did for its ordinary pairs"""
    return lambda rng: (makers[rng.integers(len(makers))], None, makers[rng.integers(len(makers))], None)
def graph(seed, name):
    """part B: an edge of the graph, then a kind from each end; random order"""
    G, tw, e = groups(seed), twist(seed), EDGES[name]
    def f(rng):
        a, b = e[rng.integers(len(e))]; a, b = (a, b) if rng.random() < .5 else (b, a); return KINDS[G[a][rng.integers(4)]], tw if a > 1 else None, KINDS[G[b][rng.integers(4)]], tw if b > 1 else None
    return f
def train(seed, mode, makers, pairs, world, keys, steps, B=12, Q=32, G=24, m=24, pw=1., log=None):
    """mode: true (right partner), none (pair term computed, weight 0), same (item matched to itself on one surface, read with other context). pairs(rng) -> maker, twist or None, maker, twist or None"""
    torch.manual_seed(seed); net = E.Phi(); lt = torch.nn.Parameter(torch.tensor(0.)); rng = np.random.default_rng([seed, 1404]); W = WORLD[world]
    opt = torch.optim.AdamW([*net.parameters(), lt], lr=1e-3, weight_decay=1e-4); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, steps); t = time.time(); T = []; ten = lambda v: torch.tensor(np.stack(v)); nrm = lambda g: g / (g - g.mean((0, 1))).pow(2).sum(-1).mean().sqrt(); ce = torch.nn.functional.cross_entropy
    for k in range(steps):
        c = int(round(2 ** rng.uniform(1.5, 6))); n = c + Q; R, Us = [], []
        for _ in range(B): I = Surf(makers[rng.integers(len(makers))], world, rng); key = keys[rng.integers(len(keys))]; a, b = W(rng, n), W(rng, n); y = (key(a) < key(b))[:, None]; R.append(I(np.concatenate([np.where(y, a, b), np.where(y, b, a)]))); Us.append(I.U[:NS])
        P1, P2, V1, V2, VB = [], [], [], [], [[], []]
        for _ in range(G): x = W(rng, m); f1, t1, f2, t2 = pairs(rng); I, J = Surf(f1, world, rng), Surf(f2, world, rng); P1.append(I(t1(x) if t1 else x)); P2.append(J(t2(x) if t2 else x)); V1.append(I.U[:NS]); V2.append(J.U[:NS]); VB[0].append(I.U[NS:2 * NS]); VB[1].append(J.U[NS:2 * NS])
        f = net(ten(R), ten(Us)); d = f[:, :n] - f[:, n:]; D, q = d[:, :c], d[:, c:]; w = D.transpose(1, 2) @ torch.linalg.solve(D @ D.transpose(1, 2) + (net.lam.exp() + 1e-3) * torch.eye(c), torch.ones(B, c, 1)); z = (q @ w)[..., 0] * net.sc.exp(); ans = torch.nn.functional.softplus(-z).mean()
        g = nrm(net(ten(P1 + P2), ten(V1 + V2))); p1, p2 = g[:G], g[G:]; en = energy(p1, p2).mean(); tgt = torch.arange(m).expand(G, m); q1, q2 = p1, p2
        if mode == 'same': q1, q2 = g, nrm(net(ten(P1 + P2), ten(VB[0] + VB[1]))); tgt = tgt.repeat(2, 1)
        S = -torch.cdist(q1, q2).pow(2) * lt.exp() * 4; pair = .5 * (ce(S.reshape(-1, m), tgt.reshape(-1)) + ce(S.transpose(1, 2).reshape(-1, m), tgt.reshape(-1)))
        loss = ans + en + (0. if mode == 'none' else pw) * pair; opt.zero_grad(); loss.backward(); gn = torch.nn.utils.clip_grad_norm_([*net.parameters(), lt], 1.); opt.step(); sch.step()
        T.append([float((z > 0).float().mean()), float(en.detach()), float((S.argmax(2) == tgt).float().mean()), float(gn), float(lt.detach())])
        if log and (k + 1) % log == 0: print(mode, k + 1, np.mean(T[-log:], 0).round(3), round(time.time() - t), 's', flush=True)
    return net.eval(), dict(s=round(time.time() - t), train=np.mean(T[-200:], 0).round(4).tolist())
