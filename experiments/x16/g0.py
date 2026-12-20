"""X16, gate 0: why does X14's advantage shrink? Saved networks and spent families only; nothing is trained.  python g0.py {swap,rules,dist} SEED | pred {fit,test} ; output results/X16/{part}_{seed}.json (never overwritten)
Population 0 is the practised one, population 1 a changed one (X14's new0..new5, crossed with the seeds; `pred` draws 60 fresh ones)."""
import os, sys, json, time, importlib.util; sys.path.insert(0, 'experiments/x14'); from test14 import *
OUT = os.environ.get('X16_OUT', 'results/X16'); G = lambda *a: np.random.default_rng([1600, *a])
def fam(d): s = importlib.util.spec_from_file_location('blind_' + d, f'experiments/{d}/blind/blind.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.FAMILIES
def networks(seed, which=('true', 'none', 'same', 'met', 'ref')):
    torch.manual_seed(seed); o = {'untrained': E.Phi().eval()}
    for m in which: q = torch.load(f'results/X12/net/{seed}_true.pt')[0] if m == 'ref' else torch.load(f'results/X14/net/{seed}_{m}.pt'); n = E.Phi(); n.load_state_dict(q); o[m] = n.eval()
    return o
def phi(net, Z, U):
    with torch.no_grad(): return net(torch.tensor(np.asarray(Z, np.float32))[None], torch.tensor(np.asarray(U, np.float32))[None])[0].numpy().astype(float)
class Face:
    """one drawn surface in one orientation; readings are standardised with the statistics of any pool we choose"""
    def __init__(s, maker, rng): s.f, s.h = maker(rng), H[rng.integers(48)]
    def raw(s, x): return s.f(act(s.h, x))
    def stat(s, x): r = s.raw(x); return r.mean(0), r.std(0) + 1e-6
    def z(s, x, st): return np.clip((s.raw(x) - st[0]) / st[1], -5, 5)
def ranks(A, B, own=None):
    """percentile of each partner B[i] for A[i] among the other rows of B, or among the rows of `own`"""
    t = ((A - B) ** 2).sum(1)[:, None]; D = E.Memory.dist(A, B if own is None else own); k = 1 if own is None else 0; n = D.shape[1] - k; return 100 * (1 - ((D < t - 1e-9).sum(1) + .5 * ((np.abs(D - t) <= 1e-9).sum(1) - k)) / n)
def pairs(makers, n, rng):
    """n different pairs of different kinds, every kind about equally often, random order inside the pair"""
    K = list(makers); P = [(a, b) for a in range(len(K)) for b in range(a)]; P = [P[i] for i in rng.permutation(len(P))][:n]; return [(K[a], K[b]) if rng.random() < .5 else (K[b], K[a]) for a, b in P]
def logdens(world, x): o = 0.; [o := o + np.log(np.histogram(QX[world][:, j], 60, (0, 1), density=True)[0][np.minimum((x[:, j] * 60).astype(int), 59)] + 1e-3) for j in range(3)]; return o
def dump(name, o): json.dump(o, open(f'{OUT}/{name}.json', 'x')); print(name, 'written', flush=True)
def ns(U): return type('P', (), dict(U=np.asarray(U, float)))
R3 = lambda v: np.round(np.asarray(v, float), 3).tolist()

def swap(seed, n=66):
    """what the loss follows: statistics for standardising, context pool, items asked, list of candidates. Then: is it a wrong orientation? is the information still in the description? does a bigger pool help?"""
    nets = networks(seed); rec = []; t = time.time()
    for grp, M in (('old', KINDS), ('new', fam('x14'))):
        for i, (a, b) in enumerate(pairs(M, n, G(seed, 1, grp == 'old'))):
            w = ['asym', f'new{(i + seed) % 6}']; r = G(seed, 2, grp == 'old', i); I, J = Face(M[a], r), Face(M[b], r); pool = [[WORLD[v](r, 1024) for v in w] for _ in range(2)]; X = [WORLD[v](r, 64) for v in w]; Kx = [WORLD[v](r, 256) for v in w]
            st = [[F.stat(pool[f][p][:128]) for p in (0, 1)] for f, F in enumerate((I, J))]; e = dict(grp=grp, a=a, b=b, pop=w[1], cell={}, ori={}, dec={}, size={}, item={}); XX = np.concatenate(X); perm = r.permutation(64)
            cells = lambda A, B: [[float(ranks(A[64 * q:64 * q + 64], B[64 * q:64 * q + 64], None if q == l else B[64 * l:64 * l + 64]).mean()) for l in (0, 1)] for q in (0, 1)]          # [items asked][list]
            for m, net in nets.items():
                e['cell'][m] = [[cells(*[phi(net, F.z(XX, st[f][s]), F.z(pool[f][c][:64], st[f][s])) for f, F in enumerate((I, J))]) for c in (0, 1)] for s in (0, 1)]          # [statistics][context][items][list]
            for p in (0, 1):          # everything below: statistics, context, items and list all from population p
                Q = Tw[w[p]]; x = X[p]; ctx = [F.z(pool[f][p][:64], st[f][p]) for f, F in enumerate((I, J))]; d = lambda net, f, y: phi(net, (I, J)[f].z(y, st[f][p]), ctx[f]); turned = np.concatenate([q(x) for q in Q]); R = {}
                U = [F.z(pool[f][p][:128], st[f][p]) for f, F in enumerate((I, J))]; cv = conventional(ns(U[0]), ns(U[1]), I.z(np.concatenate([XX, Kx[p]]), st[0][p]), J.z(np.concatenate([XX, Kx[p], turned]), st[1][p]), r)
                for m in ('pca', 'isomap', 'gw'): A, B = cv[m]; e['cell'].setdefault(m, [None, None])[p] = cells(A, B); R[m] = (A[64 * p:64 * p + 64], B[64 * p:64 * p + 64], B[384:], A[128:384], B[128:384])
                for m in ('true', 'none', 'met'): R[m] = (d(nets[m], 0, x), d(nets[m], 1, x), d(nets[m], 1, turned), d(nets[m], 0, Kx[p]), d(nets[m], 1, Kx[p]))
                R['raw'] = (I.z(x, st[0][p]), J.z(x, st[1][p]), None, I.z(Kx[p], st[0][p]), J.z(Kx[p], st[1][p]))
                for m, (A, B, T, KA, KB) in R.items():
                    if m in ('true', 'none', 'met', 'gw'):
                        S = np.stack([ranks(A, T[64 * h:64 * h + 64]) for h in range(48)]); h = int(S[:, :32].mean(1).argmax()); e['ori'].setdefault(m, []).append(dict(best=h, natural=float(S[ID, 32:].mean()), chosen=float(S[h, 32:].mean()))); e['item'].setdefault(m, []).append(R3(S[ID]))
                        if p == 0 and m == 'true': assert abs(S[ID].mean() - ranks(A, B).mean()) < 1e-6
                    Fk = np.stack([np.interp(Kx[p][:, j], QX[w[p]][:, j], _g) for j in range(3)], 1)          # known items, as ranks in their population
                    for K in (64, 256):
                        dec = []
                        for k_, q_ in ((KA, A), (KB, B)):
                            c, s = k_[:K].mean(0), k_[:K].std(0).mean() + 1e-9; u, v = (k_[:K] - c) / s, (q_ - c) / s; h_ = K // 2; l = min((1e-4, 1e-3, 1e-2, 1e-1), key=lambda l: ((krr(u[:h_], Fk[:h_], u[h_:], l) - Fk[h_:K]) ** 2).mean()); dec.append(krr(u, Fk[:K], v, l))
                        fx = np.stack([np.interp(x[:, j], QX[w[p]][:, j], _g) for j in range(3)], 1); e['dec'].setdefault(m, []).append(dict(p=p, K=K, match=float(ranks(*dec).mean()), err=float(np.mean([((v - fx) ** 2).mean() ** .5 for v in dec]))))
                e['item'].setdefault('cover', []).append(R3(logdens('asym', x)))
                for m in ('true', 'none', 'met'): e['item'].setdefault('twin_' + m, []).append(float(ranks(R[m][0], R[m][1][perm]).mean()))
                for k in (16, 64, 256, 1024):
                    sk = [F.stat(pool[f][p][:k]) for f, F in enumerate((I, J))]
                    for m in ('true', 'none', 'met'): e['size'].setdefault(m, []).append(dict(p=p, n=k, match=float(ranks(*[phi(nets[m], F.z(x, sk[f]), F.z(pool[f][p][:k], sk[f])) for f, F in enumerate((I, J))]).mean())))
                    if k in (64, 256) and i % 3 == 0: A, B = conventional(ns(I.z(pool[0][p][:k], sk[0])), ns(J.z(pool[1][p][:k], sk[1])), I.z(x, sk[0]), J.z(x, sk[1]), r)['gw']; e['size'].setdefault('gw', []).append(dict(p=p, n=k, match=float(ranks(A, B).mean())))
            rec.append(e)
        print(seed, grp, round(time.time() - t), 's', flush=True)
    dump(f'swap_{seed}', rec)

def keyvals(ids, protos, x): return np.concatenate([E.kmany(ids, x), np.stack([((x - c) ** 2).sum(1) for c in protos], 1)], 1)
def rules(seed, n=33, CS=(16, 64, 256, 1024), NQ=200):
    """structure. Rule sets of ten: practised, near (X14's), far (X14's reviewer's, below 80% agreement), proto (order by distance to a random point: no grammar form). `band`: near rules, but the question is whether ONE item lies in the middle half. Asked on the surface of the answers (within) and on the other one (across)."""
    nets = networks(seed, ('true', 'none', 'met')); Z = np.load('results/X16/far_rules.npz'); a = askedrules(seed); ids = torch.cat([a[10:], a[:10], torch.tensor(Z[f'far{seed}'])]); protos = G(seed, 5).uniform(.15, .85, (10, 3)); rec = []; t = time.time(); ag = {}; tr = E.rules(seed, E.blind().RULES)[0]
    for w in ['asym'] + [f'new{j}' for j in range(6)]: r = G(seed, 6); u, v = WORLD[w](r, 6000), WORLD[w](r, 6000); S = lambda f: np.where(f(u) < f(v), 1., -1.).astype(np.float32); ag[w] = R3(50 + 50 * np.abs(S(lambda q: keyvals(ids, protos, q)).T @ S(lambda q: E.kmany(tr, q)) / 6000).max(1))
    for grp, M in (('old', KINDS), ('new', fam('x14'))):
        for i, (ka, kb) in enumerate(pairs(M, n, G(seed, 3, grp == 'old'))):
            r0 = G(seed, 4, grp == 'old', i); I, J = Face(M[ka], r0), Face(M[kb], r0)
            for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
                r = G(seed, 7, grp == 'old', i, p); W = WORLD[w]; big = keyvals(ids, protos, W(G(seed, 8), 20000)); lo, hi = np.quantile(big[:, 10:20], [.25, .75], 0); UI, UJ = W(r, 128), W(r, 128); sI, sJ = I.stat(UI), J.stat(UJ); A, Qi, Qj = W(r, 2 * max(CS)), W(r, 2 * NQ), W(r, 2 * NQ); C0 = max(CS)
                pI, pJ = I.z(UI, sI), J.z(UJ, sJ); zA, zi, zj = I.z(A, sI), I.z(Qi, sI), J.z(Qj, sJ); D = {}
                for m, net in nets.items(): D[m] = (phi(net, zA, pI[:64]), phi(net, zi, pI[:64]), phi(net, zj, pJ[:64]))
                cv = conventional(ns(pI), ns(pJ), np.concatenate([zA, zi]), zj, r)
                for m in ('gw', 'isomap'): D[m] = (cv[m][0][:2 * C0], cv[m][0][2 * C0:], cv[m][1])
                D['raw'] = (zA, zi, zj); D['oracle'] = tuple(v * 4 - 2 for v in (A, Qi, Qj)); kA, ki, kj = (keyvals(ids, protos, v) for v in (A, Qi, Qj)); sg = lambda k, c: np.where(k[:c] < k[c:], 1., -1.); bd = lambda k: np.where((k[:, 10:20] > lo) & (k[:, 10:20] < hi), 1., -1.); e = dict(grp=grp, a=ka, b=kb, pop=w, p=p, r={})
                for m, (fa, fi, fj) in D.items():
                    c, s = fa.mean(0) if m == 'raw' else np.concatenate([fa, fj]).mean(0), fa.std(0).mean() + 1e-9; LA, Li, Lj = (lift((v - c) / s) for v in (fa, fi, fj)); e['r'][m] = {}
                    for C in CS:
                        ok = learn(LA[:C] - LA[C0:C0 + C], np.where(kA[:C] < kA[C0:C0 + C], 1., -1.), np.concatenate([Li[:NQ] - Li[NQ:], Lj[:NQ] - Lj[NQ:]])) > 0; tr_ = np.concatenate([sg(ki, NQ), sg(kj, NQ)]) > 0; one = lambda L: np.c_[L, np.full(len(L), 3.)]
                        o2 = learn(one(LA[:C]), bd(kA)[:C], one(np.concatenate([Li, Lj]))) > 0; t2 = np.concatenate([bd(ki), bd(kj)]) > 0; e['r'][m][C] = [R3(100 * np.r_[(ok == tr_)[:NQ].mean(0), (o2 == t2)[:2 * NQ].mean(0)]), R3(100 * np.r_[(ok == tr_)[NQ:].mean(0), (o2 == t2)[2 * NQ:].mean(0)])]          # [within, across] x [10 practised, 10 near, 10 far, 10 proto, 10 band]
                rec.append(e)
        print(seed, grp, round(time.time() - t), 's', flush=True)
    dump(f'rules_{seed}', dict(agree=ag, rec=rec))

def root(C, eps=0., k=None):
    """C^(-1/2) with a floor of eps times the mean variance, or only on the top k directions"""
    w, V = np.linalg.eigh(C); w = np.maximum(w, 0); o = w.argsort()[::-1]; w, V = w[o], V[:, o]; d = 1 / np.sqrt(w + eps * w.mean() + 1e-12 * w[0]); d[(k or 99):] = 0; return V * d @ V.T
def dist(seed, n=66):
    """evaluation: which distance between descriptions? whitening fitted per surface, on both pools together, or once and for all on practised kinds; and how much each direction agrees between surfaces"""
    nets = networks(seed, ('true', 'none', 'met', 'ref')); rec = []; fix = {}
    for m, net in nets.items():
        c = []; pr = []
        for t in range(96): r = G(seed, 9, t); K = list(KINDS); F, F2 = Face(KINDS[K[t % 16]], r), Face(KINDS[K[r.integers(16)]], r); u, u2, x = WORLD['asym'](r, 128), WORLD['asym'](r, 128), WORLD['asym'](r, 64); s, s2 = F.stat(u), F2.stat(u2); c.append(phi(net, F.z(u, s), F.z(u[:64], s))); pr.append((phi(net, F.z(x, s), F.z(u[:64], s)), phi(net, F2.z(x, s2), F2.z(u2[:64], s2))))
        A = np.concatenate([p for p, _ in pr]); B = np.concatenate([q for _, q in pr]); C = np.cov(np.concatenate(c).T); w, V = np.linalg.eigh(C); V = V[:, ::-1]; fix[m] = (C, V, R3(np.sqrt(np.maximum(w[::-1], 0))), [float(np.corrcoef(A @ V[:, j], B @ V[:, j])[0, 1]) for j in range(32)])
    FA = fam('x14')
    for i, (a, b) in enumerate(pairs(FA, n, G(seed, 10))):
        for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
            r = G(seed, 11, i, p); I, J = Face(FA[a], r), Face(FA[b], r); W = WORLD[w]; u, v, x = W(r, 128), W(r, 128), W(r, 64); sI, sJ = I.stat(u), J.stat(v); e = dict(a=a, b=b, pop=w, p=p, r={})
            for m, net in nets.items():
                P, Q = phi(net, I.z(np.concatenate([x, u]), sI), I.z(u[:64], sI)), phi(net, J.z(np.concatenate([x, v]), sJ), J.z(v[:64], sJ)); A, B, cI, cJ = P[:64], Q[:64], np.cov(P[64:].T), np.cov(Q[64:].T); cS = np.cov(np.concatenate([P[64:], Q[64:]]).T); o = dict(plain=float(ranks(A, B).mean())); mA, mB = A - P[64:].mean(0), B - Q[64:].mean(0); o['centred'] = float(ranks(mA, mB).mean())
                for eps in (1., .1, .01, 1e-4): o[f'own {eps}'] = float(ranks(mA @ root(cI, eps), mB @ root(cJ, eps)).mean()); o[f'shared {eps}'] = float(ranks(A @ root(cS, eps), B @ root(cS, eps)).mean()); o[f'fixed {eps}'] = float(ranks(A @ root(fix[m][0], eps), B @ root(fix[m][0], eps)).mean())
                for k in (1, 2, 3, 4, 6, 8, 16): o[f'fixed top{k}'] = float(ranks(A @ root(fix[m][0], 0, k), B @ root(fix[m][0], 0, k)).mean()); o[f'own top{k}'] = float(ranks(mA @ root(cI, 0, k), mB @ root(cJ, 0, k)).mean())
                o['corr'] = [round(float(np.corrcoef(A @ fix[m][1][:, j], B @ fix[m][1][:, j])[0, 1]), 3) for j in range(32)]; e['r'][m] = o
            rec.append(e)
    dump(f'dist_{seed}', dict(fixed={m: dict(sd=f[2], corr=R3(f[3])) for m, f in fix.items()}, rec=rec)); print(seed, 'dist done', flush=True)

def gwc(D, X, rng, starts):
    """align.gw, returning its distortion too"""
    A = D / D.mean(); d = np.sqrt(E.Memory.dist(X, X)); B = d / d.mean(); n = len(A); a2, b2 = (A ** 2).mean(1), (B ** 2).mean(1); best = (9e9, None); T0 = [AL.sink(E.Memory.dist(s, X) * 20, .5) for s in starts] + [AL.sink(rng.random((n, n)), .5) for _ in range(6)]
    for T in T0:
        for eps in (.05, .02, .01):
            for _ in range(12): T = AL.sink(a2[:, None] + b2[None] - 2 * A @ T @ B.T, eps, 30)
        c = float(((a2[:, None] + b2[None] - 2 * A @ T @ B.T) * T).sum()); best = min(best, (c, T), key=lambda t: t[0])
    return best[1] @ X * n, best[0]
def anypop(j):
    """60 fresh populations: odd j, a new one as X14 draws them; even j, the same moved part of the way back to the practised one (in quantiles, by a random share)"""
    f = newpop(100 + j); q = np.sort(f(np.random.default_rng([1601, j]), 100000), 0); lam = 1. if j % 2 else float(np.random.default_rng([1602, j]).random()); Q0 = np.quantile(QX['asym'], (np.arange(1000) + .5) / 1000, 0); Qj = (1 - lam) * Q0 + lam * np.quantile(q, (np.arange(1000) + .5) / 1000, 0); g = (np.arange(1000) + .5) / 1000
    def s(rng, n): u = rng.random((n, 3)); return np.stack([np.interp(u[:, k], g, Qj[:, k]) for k in range(3)], 1)
    s.Q, s.lam = Qj, lam; return s
def structural(pop):
    """properties of the population itself (known only to the experimenter)"""
    Q0 = np.quantile(QX['asym'], (np.arange(1000) + .5) / 1000, 0); Q = pop.Q; tu = [np.abs(np.sort(act(h, Q), 0) - Q0).mean() for h in H]; own = [np.abs(np.sort(act(h, Q), 0) - Q).mean() for i, h in enumerate(H) if i != HID]; sd = Q.std(0); x = pop(np.random.default_rng(1603), 4000); hh = H[int(np.argmin(tu))]
    return dict(gap=min(tu), asymmetry=min(own), spread=float(sd.mean()), balance=float(sd.min() / sd.max()), coverage=float(logdens('asym', np.clip(act(hh, x), 0, .999)).mean()))
def en(a, b): d = lambda p, q: np.sqrt(E.Memory.dist(p, q)).mean(); return float((2 * d(a, b) - d(a, a) - d(b, b)) / (d(a, b) + 1e-9))
def pred(split, npop=30):
    """can success be forecast from unlabelled pools alone? fit: 30 populations on X12's spent families. test: 30 other populations on X14's spent families. One instance per population and pair of families; networks of all six seeds, averaged."""
    M = fam('x12' if split == 'fit' else 'x14'); off = 0 if split == 'fit' else npop; N6 = [networks(s, ('true', 'none')) for s in range(6)]; rec = []; t = time.time(); r = G(12); ref = []; bank = []
    for k in range(16 * 12): F = Face(list(KINDS.values())[k % 16], r); u = WORLD['asym'](r, 256); bank.append(F.z(u, F.stat(u))); ref.append(bank[-1][:64]) if k < 48 else None
    cloud = [np.concatenate([phi(n['true'], u, u) for u in ref])[::4] for n in N6]
    for j in range(off, off + npop):
        W = anypop(j); st = structural(W)
        for i, (a, b) in enumerate(pairs(M, 66, G(13, j))):
            r = G(14, j, i); I, J = Face(M[a], r), Face(M[b], r); u, v, x = W(r, 128), W(r, 128), W(r, 128); sI, sJ = I.stat(u), J.stat(v); UI, UJ, ZI, ZJ = I.z(u, sI), J.z(v, sJ), I.z(x, sI), J.z(x, sJ); (cI, DI), (cJ, DJ) = comps(UI), comps(UJ)
            fr = Frame(cI['isomap'][0]); g, cost = gwc(DJ, cI['isomap'][0], r, [fr.canon(cJ[n][0], [cJ[n][0]])[0] for n in ('isomap', 'pca')]); gz = krr(UJ, g, ZJ); e = dict(pop=j, a=a, b=b, lam=W.lam, gw=float(ranks(cI['isomap'][1](ZI), gz).mean()), **st); nn = E.Memory.dist(g, cI['isomap'][0]).argmin(1); f = {k: [] for k in ('true', 'none', 'clouds', 'novel', 'dims', 'agree', 'stable')}
            for s, n in enumerate(N6):
                p = {m: (phi(n[m], np.concatenate([ZI, UI]), UI[:64]), phi(n[m], np.concatenate([ZJ, UJ]), UJ[:64])) for m in ('true', 'none')}; [f[m].append(float(ranks(p[m][0][:128], p[m][1][:128]).mean())) for m in p]; A, B = p['true'][0][128:], p['true'][1][128:]
                f['clouds'].append(en(A, B)); f['novel'].append(en(np.concatenate([A, B]), cloud[s])); w = np.maximum(np.linalg.eigvalsh(np.cov(np.concatenate([A, B]).T)), 0); f['dims'].append(float(w.sum() ** 2 / (w ** 2).sum())); D = E.Memory.dist(B, A); f['agree'].append(float(100 * (D > D[np.arange(128), nn][:, None]).mean())); f['stable'].append(float(np.mean([ranks(q, phi(n['true'], U, U[64:])).mean() for q, U in ((A, UI), (B, UJ))])))
            e.update({k: float(np.mean(q)) for k, q in f.items()}); e['gwcost'] = cost; e['far'] = float(np.mean([min(np.sqrt(E.Memory.dist(U[:64], q)).min(1).mean() for q in bank) for U in (UI, UJ)])); rec.append(e)
        print(split, j, round(time.time() - t), 's', flush=True)
    dump(f'pred_{split}', rec)
from test14 import _gq as _g
HID = [i for i, h in enumerate(H) if h[0] == (0, 1, 2) and h[1] == (1, 1, 1)][0]; ID = HID; Tw = {w: [Twist(p, s, w) for p, s in H] for w in WORLD}
if __name__ == '__main__':
    what, a = sys.argv[1], sys.argv[2]; n = int(os.environ.get('X16_N', '0'))
    if what == 'pred': pred(a, *([n] if n else []))
    else: dict(swap=swap, rules=rules, dist=dist)[what](int(a), *([n] if n else []))
