"""I-3, first exploratory check (research/ideas/I3_CHECK.md). Weigh 48 interpretations (turns) or commit to one; ask for labels where they disagree.
python i3_check.py SEED -> results/IDEAS/i3_SEED.json  ($IDEAS_OUT overrides; $IDEAS_N = pairs, for a trial)"""
import sys, os; sys.path.insert(0, 'experiments/x16'); seed = int(sys.argv[1]); from g0 import *
OUTI, NP = os.environ.get('IDEAS_OUT', 'results/IDEAS'), int(os.environ.get('IDEAS_N', '66')); net = networks(seed, ('true',))['true']; r = G(seed, 40); K = list(KINDS); Ds, Ts = [], []
for t in range(96): F = Face(KINDS[K[t % 16]], r); u, x = WORLD['asym'](r, 128), WORLD['asym'](r, 24); s = F.stat(u); d = phi(net, F.z(np.concatenate([x] + [q(x) for q in Tw['asym']]), s), F.z(u[:64], s)); Ds.append(d[:24]); Ts.append(d[24:].reshape(48, 24, -1).transpose(1, 0, 2))
Ds, Ts = np.concatenate(Ds), np.concatenate(Ts); mu, sc = Ds.mean(0), Ds.std(0).mean(); hold = len(Ds) * 3 // 4; LAM = min((1e-4, 1e-3, 1e-2, 1e-1, 1.), key=lambda l: ((krr((Ds[:hold] - mu) / sc, Ts[:hold].reshape(hold, -1), (Ds[hold:] - mu) / sc, l) - Ts[hold:].reshape(len(Ds) - hold, -1)) ** 2).mean())
def turns(d): o = krr((Ds - mu) / sc, Ts.reshape(len(Ds), -1), (d - mu) / sc, LAM).reshape(len(d), 48, -1); o[:, HID] = d; return o
md = lambda a, b: np.sqrt(E.Memory.dist(a, b)).mean()
def rk(D): n = len(D); t = np.diag(D)[:, None]; return 100 * (1 - ((D < t - 1e-9).sum(1) + .5 * ((np.abs(D - t) <= 1e-9).sum(1) - 1)) / (n - 1))
def inst(M, a, b, w, r):
    I, J = Face(M[a], r), Face(M[b], r); W = WORLD[w] if isinstance(w, str) else w; u, v, x, l = W(r, 128), W(r, 128), W(r, 64), W(r, 32); A, B = [phi(net, F.z(np.concatenate([x, l, k]), F.stat(k)), F.z(k[:64], F.stat(k))) for F, k in ((I, u), (J, v))]; T = turns(A)
    Dh = np.stack([E.Memory.dist(T[:64, h], B[:64]) for h in range(48)]); Lh = np.stack([E.Memory.dist(T[64:96, h], B[64:96]) for h in range(48)]); gap = np.array([2 * md(T[96:, h], B[96:]) - md(T[96:, h], T[96:, h]) for h in range(48)])
    return Dh / np.median(Dh[HID]), Lh / np.median(Lh[HID]), (gap - gap.min()) / (np.median(np.abs(gap - np.median(gap))) + 1e-9)
def prior(rho): p = np.full(48, (1 - rho) / 47); p[HID] = rho; return np.log(p + 1e-300)
def norm(lw): w = np.exp(lw - lw.max()); return w / w.sum()
def like(Lh, i, lam): s = -lam * Lh[:, i, :]; return s[:, i] - np.logaddexp.reduce(s, 1)
def ask(Dh, Lh, lw, lam, k, how, rng):
    """k labels, chosen at random or where the weighted turns disagree most about the partner; then commit to the heaviest turn"""
    left = list(rng.permutation(32)); pred = Lh.argmin(2)
    for _ in range(k):
        if how == 'select': w = norm(lw); dis = [1 - max(w[pred[:, i] == j].sum() for j in set(pred[:, i])) for i in left]; i = left[int(np.argmax(dis))]
        else: i = left[0]
        left.remove(i); lw = lw + like(Lh, i, lam)
    return float(rk(Dh[int(np.argmax(lw))]).mean())
RHO, BETA, LAMS = (1 / 48, .1, .3, .5, .7, .9, .97, .995), (0., .1, .3, 1., 3., 10.), (.3, 1., 3., 10., 30.)
cal = []
for j in range(10):
    P = anypop(61 + 2 * j)
    for i, (a, b) in enumerate(pairs(KINDS, 4, G(seed, 41, j))): cal.append(inst(KINDS, a, b, P, G(seed, 42, j, i)))
sc_w = {(rho, be): np.mean([rk(np.tensordot(norm(prior(rho) - be * g), Dh, 1)).mean() for Dh, Lh, g in cal]) for rho in RHO for be in BETA}; rho, be = max(sc_w, key=sc_w.get)
cr = np.random.default_rng([seed, 43]); sc_l = {lam: np.mean([ask(Dh, Lh, prior(rho) - be * g, lam, 8, 'random', cr) for Dh, Lh, g in cal]) for lam in LAMS}; lam = max(sc_l, key=sc_l.get); rec = []; FA = fam('x14')
for i, (a, b) in enumerate(pairs(FA, NP, G(seed, 44))):
    for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
        Dh, Lh, g = inst(FA, a, b, w, G(seed, 45, i, p)); lw = prior(rho) - be * g; w0 = norm(lw); lv = np.array([rk(Dh[h]).mean() for h in range(48)]); hb = int(lv.argmax()); top = np.argsort(-w0)[:2]; rr = np.random.default_rng([seed, 46, i, p])
        o = dict(net=lv[HID], commit=lv[int(g.argmin())], weighted=float(rk(np.tensordot(w0, Dh, 1)).mean()), best=lv[hb], label32=ask(Dh, Lh, lw, lam, 32, 'random', rr), same_action=float(100 * (Dh[top[0]].argmin(1) == Dh[top[1]].argmin(1)).mean()), ratio=float(w0[hb] / np.exp(prior(rho)[hb])), best_is_id=hb == HID)
        for k in (4, 8, 16): o[f'select{k}'] = ask(Dh, Lh, lw, lam, k, 'select', rr); o[f'random{k}'] = float(np.mean([ask(Dh, Lh, lw, lam, k, 'random', rr) for _ in range(3)]))
        rec.append(dict(a=a, b=b, pop=w, p=p, **{k: (round(float(v), 3) if not isinstance(v, bool) else v) for k, v in o.items()}))
json.dump(dict(rho=rho, beta=be, lam=lam, cal_w={f'{k[0]}|{k[1]}': round(float(v), 2) for k, v in sc_w.items()}, cal_l={str(k): round(float(v), 2) for k, v in sc_l.items()}, rec=rec), open(f'{OUTI}/i3_{seed}.json', 'x'))
print(seed, 'done', rho, be, lam, flush=True)
