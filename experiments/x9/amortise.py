"""X9-R2 (exploratory): can experience compile an expensive search into one look? A network reads c answered comparisons
from an unfamiliar problem and outputs a ranking key in one forward pass: no fitting, no search, no stored rules.
Universe: every key (A op B), A and B among the 6 leaves u v w 1-u 1-v 1-w or (leaf op leaf), ops + - * /: 90,150 forms.
Test: 120 unfamiliar keys from the universe; every training key agreeing with a test key (or with Johnson, Weitzman,
rework, under any role order) on >= 95% of pairs, either sign, is removed. No form in the universe agrees with Johnson on
more than 95.6% of pairs (johnson_in_universe.txt), so it is a genuine outside test.
Arms, same evidence: logs and expert (fixed ridge learner) | amortised, trained on a pool of K keys | untrained |
swapped (amortised, evidence from another problem: control) | pool vote (retrieval among the K experienced keys) |
full vote: score all 90,150 keys, let all best-fitting keys vote. It knows the universe and includes the true key, so it is
the expensive-reasoning ceiling.
Fixed after the smoke test (150 steps, seed 99): constant forms scored as always right because questions were stored
winner first. Questions and evidence are now in random order for every arm that can see order, constant forms are
excluded from all votes, and `const` (a constant key) is reported as a control that must score 50%.
Forecasts (before running; 3 seeds, means; 16 labels unless stated):
 E1 (.70) amortised at the largest K beats logs by >= 2 points on the 120 unfamiliar keys
 E2 (.65) accuracy rises with K over 64, 1024, 16384      E3 (.35) it beats logs on Johnson
 E4 (.50) it is within 2 points of the full vote           E5 (.50) K = 64 is worse than logs
 E6 (.55) at 4 labels it beats both hand-made arms by >= 3 points
 E7 (.75) wall-clock break-even against the full vote comes within 20,000 problems
 E8 (.90) swapped evidence costs >= 10 points
 E9 (.60) retrieval among the same 16384 experienced keys (pool vote) is at least as accurate as the amortised net
Note: the corrected smoke test (100 steps) was read before the run. It showed the full vote only about 0-3 points above the
hand-made arms at 2-8 labels, so E6 is expected to miss; its probability is left as first written. Run: 12,000 steps.
Stop: if E1 misses, this route does not make problems more directly readable than hand-made features."""
import sys, json, time, itertools, numpy as np, torch
sys.path.insert(0, 'experiments/x9')
import repr_pilot as P, diversity as DV
torch.set_num_threads(1); D = 3; C = (2, 4, 8, 16, 32, 64)
SUB = [(i, -1, 0) for i in range(6)] + [(i, o, j) for i in range(6) for o in range(4) for j in range(6)]
FORMS = np.array([(a, o, b) for a in range(150) for o in range(4) for b in range(150)] + [(a, -1, 0) for a in range(150)])
def op(a, b, o):
    s = torch.where(b.abs() < 1e-3, torch.full_like(b, 1e-3), b); return torch.where(o == 0, a + b, torch.where(o == 1, a - b, torch.where(o == 2, a * b, torch.where(o == 3, a / s, a))))
SUBT = torch.tensor(SUB); FT = torch.tensor(FORMS)
def subs(x):
    """x [..., 3] -> values of the 150 subexpressions [..., 150]"""
    l = torch.cat([x, 1 - x], -1); return op(l[..., SUBT[:, 0]], l[..., SUBT[:, 2]], SUBT[:, 1])
def keyval(ids, x):
    """ids [K], x [K, n, 3] -> [K, n]"""
    s = subs(x); f = FT[ids]; g = lambda j: torch.gather(s, 2, f[:, j][:, None, None].expand(-1, x.shape[1], 1))[..., 0]; return op(g(0), g(2), f[:, 1][:, None])
def items(rng, *shape): return torch.tensor(rng.uniform(.05, .95, (*shape, D)), dtype=torch.float32)
def allsign(a, b, chunk=15000):
    """which of all forms put a before b: bool [90150, n]"""
    sa, sb = subs(a).T, subs(b).T; out = []
    for c in FT.split(chunk): o = c[:, 1][:, None]; out.append(op(sa[c[:, 0]], sa[c[:, 2]], o) < op(sb[c[:, 0]], sb[c[:, 2]], o))
    return torch.cat(out)
def universe(seed):
    rng = np.random.default_rng([seed, 21]); a, b = items(rng, 1500), items(rng, 1500); S = allsign(a, b).float() * 2 - 1
    deg = (subs(a)[:, FT[:, 0]] * 0).sum(0); ok = (S.mean(1).abs() < .2)                                 # drops constants
    idx = torch.nonzero(ok)[:, 0]; test = idx[torch.tensor(rng.permutation(len(idx))[:120])]
    H = []
    for k in P.HELD.values():
        for q in P.QS: H.append(torch.tensor(k(a.numpy()[:, q].astype(float)) < k(b.numpy()[:, q].astype(float))).float() * 2 - 1)
    near = ((S @ torch.cat([S[test], torch.stack(H)]).T) / 1500).abs().max(1).values; tr = torch.nonzero(ok & (near < .9))[:, 0]   # agreement >= 95% <=> |corr| >= .9
    return test, tr[torch.tensor(rng.permutation(len(tr)))], ok
class Net(torch.nn.Module):
    def __init__(s, d=96):
        super().__init__(); L = torch.nn.Linear; G = torch.nn.GELU
        s.e = torch.nn.Sequential(L(9, d), G(), L(d, d)); s.att = torch.nn.ModuleList([torch.nn.TransformerEncoderLayer(d, 4, 2 * d, 0., 'gelu', batch_first=True, norm_first=True) for _ in range(2)])
        s.z = L(d, d); s.f = torch.nn.Sequential(L(D + d, 2 * d), G(), L(2 * d, d), G(), L(d, 1))
    def forward(s, win, lose, x):
        """win, lose [B, c, 3]: evidence (win goes first); x [B, n, 3] -> score [B, n] (higher goes first)"""
        n = lambda t: (t - .5) / .26; h = s.e(torch.cat([n(win), n(lose), n(win) - n(lose)], -1))
        for a in s.att: h = a(h)
        z = s.z(h.mean(1)); return s.f(torch.cat([n(x), z[:, None].expand(-1, x.shape[1], -1)], -1))[..., 0]
def evidence(ids, rng, c):
    a, b = items(rng, len(ids), c), items(rng, len(ids), c); y = (keyval(ids, a) < keyval(ids, b))[..., None]; return torch.where(y, a, b), torch.where(y, b, a)
def train(seed, pool, steps, B=64, Q=48):
    torch.manual_seed(seed); net = Net(); rng = np.random.default_rng([seed, 22]); t = time.time(); lab = 0
    opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=1e-4); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, steps)
    for _ in range(steps):
        ids = pool[torch.tensor(rng.integers(len(pool), size=B))]; c = int(round(2 ** rng.uniform(1, 6))); w, l = evidence(ids, rng, c); qw, ql = evidence(ids, rng, Q)
        s = net(w, l, torch.cat([qw, ql], 1)); loss = torch.nn.functional.softplus(-(s[:, :Q] - s[:, Q:])).mean(); opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); sch.step(); lab += B * (c + Q)
    net.eval(); return net, lab, time.time() - t
def _job(seed, pool, steps): torch.set_num_threads(1); n, lab, sec = train(seed, pool, steps); return n.state_dict(), lab, sec
def main(seed, out, steps):
    test, tr, ok = universe(seed); okk = torch.cat([ok, ok]); NQ = 400; frng = np.random.default_rng([seed, 24]); nets = {'untrained': (Net().eval(), 0, 0.)}; pools = {}
    for K in (64, 1024, 16384): pools[K] = tr[:K]
    import multiprocessing as mp      # pool sizes trained in parallel; same seeds and code as one after another
    with mp.get_context('spawn').Pool(3) as po: R = po.starmap(_job, [(seed, tr[:K], steps) for K in pools])
    for K, (sd, lab, sec) in zip(pools, R): net = Net(); net.load_state_dict(sd); nets[f'amort{K}'] = (net.eval(), lab, sec); print('seed', seed, 'K', K, len(tr), lab, round(sec), flush=True)
    out.write(json.dumps(dict(seed=seed, kind='acq', pool=len(tr), cost={k: dict(labels=v[1], s=round(v[2], 1)) for k, v in nets.items()})) + '\n'); rng = np.random.default_rng([seed, 23]); std = {}
    for k in ('logs', 'expert'):
        f = getattr(P, k); U = f(P.draw(np.random.default_rng(0), 2000)); mu, sd = U.mean(0), U.std(0) + 1e-9; std[k] = (lambda f, mu, sd: lambda x: (f(x) - mu) / sd)(f, mu, sd)
    probs = [('grammar', int(i)) for i in test] + [(h, r) for h in P.HELD if h != 'twocost' for r in range(20)]
    for n, (kind, i) in enumerate(probs):
        if kind == 'grammar': w, l = evidence(torch.tensor([i]), rng, 64); qw, ql = evidence(torch.tensor([i]), rng, NQ)
        else:
            q = rng.permutation(3); k = P.HELD[kind]
            def ev(m): a, b = items(rng, m), items(rng, m); y = torch.tensor(k(a.numpy()[:, q].astype(float)) < k(b.numpy()[:, q].astype(float)))[:, None]; return torch.where(y, a, b)[None], torch.where(y, b, a)[None]
            w, l = ev(64); qw, ql = ev(NQ)
        if n == 0: pw, pl = evidence(test[-1:], rng, 64)
        yq = torch.tensor(frng.random(NQ) < .5); qa_ = torch.where(yq[:, None], qw[0], ql[0]); qb_ = torch.where(yq[:, None], ql[0], qw[0])      # yq: a goes first
        ye = torch.tensor(frng.random(64) < .5); ea_ = torch.where(ye[:, None], w[0], l[0]); eb_ = torch.where(ye[:, None], l[0], w[0])
        Sq = allsign(qa_, qb_); sg = torch.cat([Sq, ~Sq]).float(); score = lambda v: float(torch.where(v == .5, torch.tensor(.5), ((v > .5) == yq).float()).mean())
        for c in C:
            r = {}; t = {}
            with torch.no_grad():
                for k, v in nets.items():
                    t0 = time.perf_counter(); s = v[0](w[:, :c], l[:, :c], torch.cat([qa_, qb_])[None])[0]; t[k] = time.perf_counter() - t0; r[k] = score((s[:NQ] > s[NQ:]).float())
                s = nets['amort16384'][0](pw[:, :c], pl[:, :c], torch.cat([qa_, qb_])[None])[0]; r['swapped'] = score((s[:NQ] > s[NQ:]).float()); r['const'] = score(torch.full((NQ,), .0))
                t0 = time.perf_counter(); fit = (allsign(ea_[:c], eb_[:c]) == ye[:c]).float().sum(1); t['search'] = time.perf_counter() - t0; fit = torch.cat([fit, c - fit]); fit[~okk] = -1; r['full_vote'] = score(sg[fit == fit.max()].mean(0))
                for K, pl_ in pools.items(): ix = torch.cat([pl_, pl_ + len(FT)]); f = fit[ix]; r[f'pool{K}'] = score(sg[ix[f == f.max()]].mean(0))
            a, b, y = ea_[:c].numpy().astype(float), eb_[:c].numpy().astype(float), ye[:c].numpy().astype(float)
            qa, qb, yt = qa_.numpy().astype(float), qb_.numpy().astype(float), yq.numpy().astype(float)
            for k, f in std.items(): t0 = time.perf_counter(); r[k] = DV.learner(f, a, b, y, qa, qb, yt); t[k] = time.perf_counter() - t0
            out.write(json.dumps(dict(seed=seed, kind=kind, i=n, c=c, res=r, t={k: round(v, 5) for k, v in t.items()})) + '\n')
        if n % 40 == 0: out.flush(); pw, pl = w, l
        else: pw, pl = w, l
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o: main(int(sys.argv[2]), o, int(sys.argv[3])); print('seed', sys.argv[2], 'done', flush=True)
