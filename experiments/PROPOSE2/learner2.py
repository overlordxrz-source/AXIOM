"""PROPOSE2, the well-fed learner on the mended drawers. It sees all that the simple rules see (letters as they stand, queue, success so far of the same operations-and-brackets, depth of the parts, the simple rule's own score) and much more
(facts known about the operations in the term, success of its kind, its class). Trained on other worlds, free. learner2.py train | choose"""
from mended import *; import simple, learner as L1; from learner import *; OUT2 = OUT
RAW = np.zeros((T, 12), np.float32)
for t in MAIN:
    for i, x in enumerate(SEQ[t]): RAW[t, 3 * i + x] = 1
TIER = QMAIN[MAIN]; NB = int(BARE.max()) + 1; KM = KID[MAIN]
class Eye2(Eye):
    def look2(e):
        w = e.w; X = e.look()[MAIN]; tr, hi = np.bincount(BARE, weights=e.tried, minlength=NB), np.bincount(BARE, weights=e.hit, minlength=NB); suc = (hi + 1) / (tr + 2); dep = np.minimum(w.depth[LP], w.depth[RP]) + 1.; f = w.cls[simple.FORMS][:, MAIN]; sorted_ = np.zeros(T, bool); sorted_[np.array(list(w.rep), int)] = True
        key = (f[0] * T + f[1]) * T + f[2]; mine = np.isin(key, key[sorted_[MAIN]]); red = np.zeros((len(MAIN), 1)); q = QUEUE[MAIN]; g = np.bincount(BARE, weights=e.gain, minlength=NB); s = suc[BARE] * dep; e.s = s[MAIN]
        lf, rt = w.cls[LP[MAIN]] != LP[MAIN], w.cls[RP[MAIN]] != RP[MAIN]; order = np.stack([np.log(suc[BARE][MAIN]), np.log1p(tr[BARE][MAIN]), np.log(dep[MAIN]), np.log(s[MAIN]), mine, q / 24, HASZ[MAIN], LET[MAIN] / 3, lf | rt, g[BARE][MAIN] * 10, np.full(len(MAIN), sorted_.sum() / 500), np.full(len(MAIN), w.known_), sorted_[LP[MAIN]], sorted_[RP[MAIN]]], 1); return np.concatenate([X, RAW[MAIN], order], 1).astype(np.float32)
DIM2 = DIM + 12 + 14
def load2(): n = Net(DIM2); n.load_state_dict(torch.load(os.path.join(OUT2, 'learner2.pt'))); return n.eval()
def parts(net, X):
    with torch.no_grad(): o = net(torch.from_numpy(X)).numpy().astype(float)
    p = 1 / (1 + np.exp(-np.clip(o[:, 0], -30, 30))); return np.log(p + 1e-9), o[:, 1], np.log(p * np.exp(np.clip(o[:, 2], 0, 9)) + (1 - p) * np.exp(np.clip(o[:, 3], 0, 9)))
def policy2(net, alpha=1., tier=None, noise=0., log=None, every=60):
    """tier None: free; 'size': short first; 'queue': the hunter's queue first. alpha: weight of the expected gain. net None: the simple rule itself"""
    def run(w, r):
        e = Eye2(w); w.known_ = 0.; have = 0.
        while True:
            X = e.look2() if net is not None or log is not None else None
            if net is None: tr, hi = np.bincount(BARE, weights=e.tried, minlength=NB), np.bincount(BARE, weights=e.hit, minlength=NB); v = np.log((hi + 1) / (tr + 2))[BARE[MAIN]] + np.log(np.minimum(w.depth[LP[MAIN]], w.depth[RP[MAIN]]) + 1.) + 1e-3 * r.random(len(MAIN)) - 50. * TIER
            else: lp, g, c = parts(net, X); v = lp + alpha * g - c - (50. * TIER if tier == 'queue' else 50. * SIZE[MAIN] if tier == 'size' else 0)
            if noise: v = v + noise * r.gumbel(size=len(v))
            seen = np.zeros(T, bool); seen[list(w.seen)] = True; live = np.flatnonzero(~seen[w.cls[MAIN]] & ~e.tried[MAIN])
            if not len(live): return
            k = len(w.laws)
            for i in live[np.argsort(-v[live])][:every if net is not None else 1]:
                t = int(MAIN[i])
                if w.cls[t] in w.seen: continue
                b = w.bill; yield t; hit = len(w.laws) > k; g = 0.
                if hit: now = w.known(); g = now - have; have = now
                e.tried[t] = True; e.hit[t] = hit; e.gain[t] = g; w.known_ = 0.
                if log is not None and (hit or r.random() < .5): log.append((X[i], hit, g, max(w.bill - b, 1)))
                if hit: break
    return run
def collect2(a):
    s, how = a; w = Mended(s); log = []; r = np.random.default_rng([3, s])
    p = policy2(None, noise=[0., 1., 30.][s % 3], log=log, every=30) if how is None else policy2(load2(), alpha=[0., .5, 1.][s % 3], tier=[None, 'size', 'queue'][s // 3 % 3], noise=.3, log=log, every=30)
    bill_m(w, p, .97); return np.array([x[0] for x in log], np.float16), np.array([x[1:] for x in log], np.float32)
VAR = [(a, t) for t in (None, 'size', 'queue') for a in (0., .5, 1.)]
def judge2(a): s, V = a; w = Mended(s); net = load2(); return [bill_m(w, RM['queue, success x deepest parts'])] + [bill_m(w, policy2(net, *v)) for v in V]
def report(B, V):
    r = np.random.default_rng(0).integers(0, len(B), (4000, len(B)))
    for i, v in enumerate(V): d = B[r, i + 1].sum(1) / B[r, 0].sum(1); print(f'   gain weight {v[0]}, first {v[1]}: {B[:, i + 1].sum() / B[:, 0].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}] of the simple rule, typical {np.exp(np.log(B[:, i + 1] / B[:, 0]).mean()):.3f}', flush=True)
def fit2(X, Y, epochs):
    torch.manual_seed(1); L1.DIM = DIM2; return fit(X, Y, Net(DIM2), epochs)
if __name__ == '__main__':
    t0 = time.time(); XX, YY = [], []
    for i, S in enumerate([range(30000, 30300), range(30300, 30600), range(30600, 30900), range(30900, 31200)]):
        with Pool(6) as P: Z = P.map(collect2, [(s, None if i == 0 else 1) for s in S], 3)
        XX += [z[0] for z in Z]; YY += [z[1] for z in Z]; X, Y = np.concatenate(XX), np.concatenate(YY); net, l = fit2(X, Y, 12); torch.save(net.state_dict(), os.path.join(OUT2, 'learner2.pt')); V = VAR if i == 3 else [(.5, None), (.5, 'size'), (.5, 'queue')]
        with Pool(6) as P: B = np.array(P.map(judge2, [(s, V) for s in range(0, 120 if i == 3 else 60)], 2), float)
        print(f'round {i}: rows {len(X)}, hits {Y[:, 0].mean():.3f}, loss {l:.3f}, {time.time() - t0:.0f} s; practice worlds'); report(B, V)
