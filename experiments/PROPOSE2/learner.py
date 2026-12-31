"""PROPOSE2, the well-fed learner T. A network foretells for every term not yet in a drawer: will it meet another, how much would that explain, what does looking cost; next comes the term with the most expected gain per price.
It sees the term's build, its present class, and what is known so far about the operations in it. Trained on other worlds (seeds 20000 up), training and thinking free. learner.py train | practice | check"""
from clean import *; import time, torch, pickle; torch.set_num_threads(1); OUT = os.path.join(HERE, '..', '..', 'results', 'PROPOSE2')
def tree(t):                                               # form, letters and operations from left to right, both renamed by first appearance
    lv, op = [], []
    def go(t):
        if t < 3: lv.append(int(t)); return 'v'
        op.append(int(OP[t])); a = go(L[t]); return '(' + a + go(R[t]) + ')'
    f = go(t); n = {}; o = {}; return f, [n.setdefault(x, len(n)) for x in lv], [o.setdefault(x, len(o)) for x in op], list(o)
_T = [tree(t) for t in range(T)]; FORMS = sorted({x[0] for x in _T}); ST = np.zeros((T, len(FORMS) + 12 + 9 + 6), np.float32); ROLE = np.zeros((T, 3), int)
for t, (f, lv, op, o) in enumerate(_T):
    ST[t, FORMS.index(f)] = 1; k = len(FORMS)
    for i, x in enumerate(lv): ST[t, k + 3 * i + x] = 1
    for i, x in enumerate(op): ST[t, k + 12 + 3 * i + x] = 1
    ST[t, k + 21 + len(set(lv))] = 1; ST[t, k + 25] = len(set(op)) / 3; ST[t, k + 26] = t >= 3 and L[t] == R[t]; ROLE[t] = next(i for i, p in enumerate(permutations(range(3))) if list(p[:len(o)]) == o) if o else 0
ROLE = ROLE[:, 0]                                          # the renaming of operations that brings the term's own first, second, third operation to the front
x, y, z = 0, 1, 2; f_ = lambda o, a, b: int(TAB[o, a, b])
def base():                                                # facts looked up for operation 0, for 0 with 1, for 1 with 0 ...
    F = []
    for o in range(3):
        f = lambda a, b: f_(o, a, b); F += [(f(x, y), f(y, x)), (x, f(x, x)), (f(x, x), f(y, y)), (f(x, f(y, z)), f(f(x, y), z)), (f(x, f(y, z)), f(y, f(x, z))), (f(f(x, y), z), f(f(x, z), y)), (f(x, y), f(x, f(x, y))), (f(x, y), f(f(x, y), y)), (x, f(x, f(x, y))), (y, f(x, f(x, y))), (x, f(f(x, y), y)), (f(x, x), f(x, f(x, x))), (f(x, x), f(f(x, x), x)), (x, f(x, f(y, x))), (f(x, x), f(f(x, x), f(x, x)))]
    for o in range(3):
        for p in range(3):
            if o != p: f, g = (lambda a, b: f_(o, a, b)), (lambda a, b: f_(p, a, b)); F += [(x, f(x, g(x, y))), (y, f(x, g(x, y))), (f(x, y), g(x, y)), (f(x, x), g(x, x)), (f(x, g(y, z)), g(f(x, y), f(x, z))), (f(x, y), f(x, g(x, y))), (g(x, y), f(x, g(x, y))), (g(x, y), f(g(x, y), g(x, y))), (f(x, g(y, z)), f(x, g(z, y))), (x, f(x, g(x, x))), (f(x, g(y, z)), g(f(x, y), z)), (f(x, y), f(x, g(y, y)))]
    return np.array(F)
BASE = base(); INV = [[int(np.array(p)[i]) for i in range(3)] for p in permutations(range(3))]; FACT = np.stack([PM[i, 0][BASE] for i in range(6)])      # 6 renamings x facts x 2
CLASSES = [(n, o) for n in (1, 2, 3) for o in range(3)]; TOPS = np.array([-1 if t < 3 else (SIZE[t] - 1) * 3 + OP[t] for t in range(T)])
_ks = sorted(set(KIND), key=str); KID = np.array([_ks.index(k) for k in KIND])
class Eye:
    def __init__(e, w): e.w = w; e.hit = np.zeros(T, np.float32); e.tried = np.zeros(T, bool); e.gain = np.zeros(T, np.float32); e.order = []
    def look(e):                                           # traits of all terms now
        w = e.w; c = w.cls; n = np.bincount(c, minlength=T).astype(np.float32); tr = e.tried
        size = n[c]; short = np.full(T, 9.); np.minimum.at(short, c, SIZE.astype(float)); kc = lambda a, m: np.bincount(a, weights=m, minlength=60)
        kt, kh = kc(KID, tr * 1.), kc(KID, e.hit); tt = np.bincount(TOPS[3:], weights=tr[3:] * 1., minlength=9); th = np.bincount(TOPS[3:], weights=e.hit[3:], minlength=9); first = c == np.arange(T)
        free = np.array([[(first & (TOPS == 3 * s + o)).sum() / max((TOPS == 3 * s + o).sum(), 1) for o in range(3)] for s in range(3)]); F = (c[FACT[:, :, 0]] == c[FACT[:, :, 1]]).astype(np.float32)[ROLE]
        perm = np.array(INV)[ROLE]; fr = np.concatenate([free[s][perm] for s in range(3)], 1); a, b = np.maximum(L, 0), np.maximum(R, 0)
        D = np.stack([np.log(size), short[c] / 3, first, c[a] == a, c[b] == b, np.log1p(w.depth[a]), np.log1p(w.depth[b]), np.log1p(w.depth), np.log1p(kt[KID]), (kh[KID] + .5) / (kt[KID] + 5), np.log1p(tt[TOPS]), (th[TOPS] + .5) / (tt[TOPS] + 5), np.full(T, len(w.laws) / 50), np.full(T, np.log1p(w.bill) / 10), np.full(T, first.sum() / T), np.full(T, w.N / 216),
                      np.log1p(n[c[a]]), np.log1p(n[c[b]]), np.full(T, tr.sum() / 2000)], 1).astype(np.float32); return np.concatenate([ST, D, fr.astype(np.float32), F], 1)
class Net(torch.nn.Module):
    def __init__(s, d): super().__init__(); s.m = torch.nn.Parameter(torch.zeros(d), False); s.s = torch.nn.Parameter(torch.ones(d), False); s.f = torch.nn.Sequential(torch.nn.Linear(d, 192), torch.nn.GELU(), torch.nn.Linear(192, 128), torch.nn.GELU(), torch.nn.Linear(128, 4))
    def forward(s, x): return s.f((x - s.m) / s.s)
def value(net, X):
    with torch.no_grad(): o = net(torch.from_numpy(X)).numpy()
    p = 1 / (1 + np.exp(-o[:, 0])); return np.log(p + 1e-9) + o[:, 1] - np.log(p * np.exp(o[:, 2]) + (1 - p) * np.exp(o[:, 3]))
def policy(net, noise=0., log=None, every=150):
    def run(w, r):
        e = Eye(w); base = r.random(T); bs = np.lexsort((base, SIZE)); have = 0.
        while True:
            X = e.look() if net is not None or log is not None else None; v = (value(net, X) if net is not None else -np.argsort(np.argsort(SIZE + base)).astype(float)); v = v + noise * r.gumbel(size=T) if noise else v; seen = np.zeros(T, bool); seen[list(w.seen)] = True; k = len(w.laws); live = np.flatnonzero(~seen[w.cls] & ~e.tried)
            if not len(live): return
            top = live[np.argsort(-v[live])][:every]
            for t in top:
                if w.cls[t] in w.seen: continue
                b = w.bill; yield int(t); hit = len(w.laws) > k; e.tried[t] = True; e.hit[t] = hit
                if log is not None:
                    g = w.known() - have if hit else 0.; have += g
                    if hit or r.random() < .25: log.append((X[t], hit, g, w.bill - b))
                if hit: break
    return run
def collect(a):
    s, noise = a; w = Clean(s); log = []; net = load() if noise is not None else None; b = bill(w, policy(net, noise or 0., log), .99); return np.array([x[0] for x in log], np.float16), np.array([x[1:] for x in log], np.float32)
def load(): n = Net(DIM); n.load_state_dict(torch.load(os.path.join(OUT, 'learner.pt'))); return n.eval()
DIM = ST.shape[1] + 19 + 9 + len(BASE)
def fit(X, Y, net=None, epochs=6):
    torch.set_num_threads(6); net = net or Net(DIM); X = torch.from_numpy(X.astype(np.float32)); Y = torch.from_numpy(Y); net.m.data = X.mean(0); net.s.data = X.std(0) + 1e-3; n = len(X); steps = epochs * n // 2048; opt = torch.optim.AdamW(net.f.parameters(), 2e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=steps + 1); W = torch.where(Y[:, 0] > 0, 1., 4.)
    for i in range(steps):
        j = torch.randint(n, (2048,)); o, h = net(X[j]), Y[j, 0]; g = torch.log(Y[j, 1] + 1e-6); c = torch.log(Y[j, 2]); hit = h > 0
        loss = (torch.nn.functional.binary_cross_entropy_with_logits(o[:, 0], h, reduction='none') * W[j]).mean() + .15 * (((o[:, 1] - g) ** 2)[hit].mean() + ((o[:, 2] - c) ** 2)[hit].mean() + ((o[:, 3] - c) ** 2)[~hit].mean()); opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    return net, float(loss)
def judge(s): w = Clean(s); net = load(); return [bill(w, policy(net)), bill(w, RULES['random within size'])]
if __name__ == '__main__':
    t0 = time.time(); how = sys.argv[1]
    if how == 'train':
        XX, YY = [], []; plan = [(range(20000, 20180), None), (range(20180, 20360), .5), (range(20360, 20540), .3), (range(20540, 20720), .2)]
        for i, (S, noise) in enumerate(plan):
            with Pool(6) as P: Z = P.map(collect, [(s, noise) for s in S], 3)
            XX += [z[0] for z in Z]; YY += [z[1] for z in Z]; X, Y = np.concatenate(XX), np.concatenate(YY); net, l = fit(X, Y); torch.save(net.state_dict(), os.path.join(OUT, 'learner.pt'))
            with Pool(6) as P: B = np.array(P.map(judge, range(0, 60), 2))
            print(f'round {i}: rows {len(X)}, hits {Y[:, 0].mean():.3f}, loss {l:.3f}; practice worlds 0-59: learner {B[:, 0].sum() / B[:, 1].sum():.3f} of random within size (summed), typical {np.exp(np.log(B[:, 0] / B[:, 1]).mean()):.3f}; {time.time() - t0:.0f} s', flush=True)
