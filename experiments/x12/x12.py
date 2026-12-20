"""X12 engine. Does practice with CORRESPONDENCES between surfaces (the same items shown two ways) improve finding correspondences for an unfamiliar kind of surface?
Three systems share network, start, data, answers and compute. Each step: an answer loss (X10's), and item sets shown on two surfaces with two further terms:
  energy: the two sets of descriptions should have the same distribution (needs no pairing; all systems)
  pair:   item i on one surface should be nearest to item i on the other. true = right pairing, shuf = wrong pairing, none = weight 0 (computed all the same).
same: a fairer control than shuf: item i is matched to item i on the SAME surface, read with the other 64 context items. One extra forward pass; energy and data as in the others.
A further, conventional system is TOLD the attributes themselves while training: mode told = the same network, answers and item sets, with a regression onto x in place of the pair term."""
import sys, time, numpy as np, torch
sys.path.insert(0, 'experiments/x12'); from world import *; from kinds import KINDS, endless
NU, NS = 128, 64; E.NS = NS; A0 = np.random.default_rng(1201).normal(size=(3, E.L))
class Surf:
    """one surface in one population: random symmetry h first, then the instance. Standardised by its own 128 unlabelled items"""
    def __init__(s, maker, world, rng, h=None): s.h = H[rng.integers(48)] if h is None else h; s.f = maker(rng); s.w = WORLD[world]; s.xU = s.w(rng, NU); r = s.f(act(s.h, s.xU)); s.mu, s.sd = r.mean(0), r.std(0) + 1e-6; s.U = s(s.xU)
    def __call__(s, x): return np.clip((s.f(act(s.h, x)) - s.mu) / s.sd, -5, 5).astype(np.float32)
def plain(rng): return lambda x: (x - .5) @ A0          # the reference surface: same in every draw, symmetry fixed to 'none'
def make(makers, world, rng, p_plain=0.):
    if rng.random() < p_plain: return Surf(plain, world, rng, H[0])
    return Surf(makers[rng.integers(len(makers))], world, rng)
def energy(a, b): return 2 * torch.cdist(a, b).mean((1, 2)) - torch.cdist(a, a).mean((1, 2)) - torch.cdist(b, b).mean((1, 2))
def train(seed, mode, makers, world, keys, steps, B=12, Q=32, G=12, m=48, log=None, pw=.3, plain_share=.25):
    """B answer tasks and G item sets on two surfaces per step. mode: true, shuf, same, none, told. The random stream is identical in all modes."""
    torch.manual_seed(seed); net = E.Phi(); lt = torch.nn.Parameter(torch.tensor(0.)); hd = torch.nn.Linear(E.M, 3); rng = np.random.default_rng([seed, 1202]); sh = np.random.default_rng([seed, 1203]); W = WORLD[world]
    opt = torch.optim.AdamW([*net.parameters(), lt, *hd.parameters()], lr=1e-3, weight_decay=1e-4); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, steps); t = time.time(); T = []
    for k in range(steps):
        c = int(round(2 ** rng.uniform(1.5, 6))); n = c + Q; R, Us = [], []
        for _ in range(B): I = make(makers, world, rng, .05); key = keys[rng.integers(len(keys))]; a, b = W(rng, n), W(rng, n); y = (key(a) < key(b))[:, None]; R.append(I(np.concatenate([np.where(y, a, b), np.where(y, b, a)]))); Us.append(I.U[:NS])
        P1, P2, V1, V2, XX, VB = [], [], [], [], [], [[], []]
        for _ in range(G): x = W(rng, m); I, J = make(makers, world, rng, plain_share), make(makers, world, rng); XX.append(x); P1.append(I(x)); P2.append(J(x)); V1.append(I.U[:NS]); V2.append(J.U[:NS]); VB[0].append(I.U[NS:2 * NS]); VB[1].append(J.U[NS:2 * NS])
        ten = lambda v: torch.tensor(np.stack(v)); f = net(ten(R), ten(Us)); d = f[:, :n] - f[:, n:]; D, q = d[:, :c], d[:, c:]
        w = D.transpose(1, 2) @ torch.linalg.solve(D @ D.transpose(1, 2) + (net.lam.exp() + 1e-3) * torch.eye(c), torch.ones(B, c, 1)); z = (q @ w)[..., 0] * net.sc.exp(); ans = torch.nn.functional.softplus(-z).mean()
        g = net(ten(P1 + P2), ten(V1 + V2)); ho = hd(g); g = g / (g - g.mean((0, 1))).pow(2).sum(-1).mean().sqrt(); p1, p2 = g[:G], g[G:]; en = energy(p1, p2).mean()
        tgt = torch.arange(m).expand(G, m); sh_t = torch.tensor(np.stack([sh.permutation(m) for _ in range(G)]))            # drawn in every mode
        q1, q2 = p1, p2
        if mode == 'same': g2 = net(ten(P1 + P2), ten(VB[0] + VB[1])); g2 = g2 / (g2 - g2.mean((0, 1))).pow(2).sum(-1).mean().sqrt(); q1, q2 = g, g2; tgt = tgt.repeat(2, 1)
        S = -torch.cdist(q1, q2).pow(2) * lt.exp() * 4; lab = sh_t if mode == 'shuf' else tgt; inv_ = torch.argsort(lab, 1); ce = torch.nn.functional.cross_entropy; pair = .5 * (ce(S.reshape(-1, m), lab.reshape(-1)) + ce(S.transpose(1, 2).reshape(-1, m), inv_.reshape(-1)))
        tx = (ten(XX).float() - .5) * 2; mse = ((ho - torch.cat([tx, tx])) ** 2).mean()        # the head reads the description itself, so it can be used as it is at test time
        loss = ans + en + dict(none=0., told=0.).get(mode, 1.) * pw * pair + (3. if mode == 'told' else 0.) * mse; opt.zero_grad(); loss.backward(); gn = torch.nn.utils.clip_grad_norm_([*net.parameters(), lt, *hd.parameters()], 1.); opt.step(); sch.step()
        T.append([float((z > 0).float().mean()), float(en.detach()), float((S.argmax(2) == tgt).float().mean()), float(mse.detach()), float(gn), float(gn > 1), float(lt.detach())])
        if log and (k + 1) % log == 0: print(mode, k + 1, np.mean(T[-log:], 0).round(3), round(time.time() - t), 's', flush=True)
    return net.eval(), hd.eval(), dict(s=round(time.time() - t), train=np.mean(T[-200:], 0).round(4).tolist())
