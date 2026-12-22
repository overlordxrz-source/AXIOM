# Reviewer probe for the I-3 check. python probe.py SEED -> $OUTD/probe_SEED.json. Reuses i3_check.py's definitions and its saved per-seed settings (rho, beta, lam).
import sys, os, json, time
seed = int(sys.argv[1]); OUTD = os.environ['OUTD']; NPAIR = int(os.environ.get('NPAIR', '66'))
src = open('experiments/ideas/i3_check.py').read().split('RHO, BETA, LAMS')[0]
sys.argv = ['x', str(seed)]; exec(src)          # net, Ds, Ts, mu, sc, LAM, turns, md, rk, inst, prior, norm, like, ask, K
from scipy.special import ndtr, ndtri, logsumexp
from scipy.stats import ortho_group, spearmanr
J0 = json.load(open(f'results/IDEAS/i3_{seed}.json')); rho, be, lam = J0['rho'], J0['beta'], J0['lam']; REF = J0['rec']; t0 = time.time()
def kfit(X, Y, l):
    s = np.median(E.Memory.dist(X, X)) + 1e-9; m = Y.mean(0); al = np.linalg.solve(np.exp(-E.Memory.dist(X, X) / s) + l * np.eye(len(X)), Y - m)
    return lambda B: m + np.exp(-E.Memory.dist(B, X) / s) @ al
fT = kfit((Ds - mu) / sc, Ts.reshape(len(Ds), -1), LAM)
def turnsF(d): o = fT((d - mu) / sc).reshape(len(d), 48, -1); fid = o[:, HID].copy(); o[:, HID] = d; return o, fid
_d = Ds[:7] + .05; assert np.allclose(turns(_d), turnsF(_d)[0], atol=1e-7), 'fast krr differs'
# control class 1: 47 random rotations in Gaussianised rank space (as in the gate 0 review's ori2.py), fitted through the same krr; identity at HID
_g2 = (np.arange(200000) + .5) / 200000
def rot(Q, x, w='asym'):
    u = np.stack([np.interp(x[:, j], QX[w][:, j], _g2) for j in range(3)], 1); v = ndtr(ndtri(np.clip(u, 1e-6, 1 - 1e-6)) @ Q); return np.stack([np.interp(v[:, j], _g2, QX[w][:, j]) for j in range(3)], 1)
rr0 = np.random.default_rng([978, seed]); ROTS = [ortho_group.rvs(3, random_state=rr0) for _ in range(48)]; ROTS[HID] = np.eye(3)
r2 = G(seed, 940); Ds2, Ts2 = [], []
for t in range(96):
    F = Face(KINDS[K[t % 16]], r2); u, x = WORLD['asym'](r2, 128), WORLD['asym'](r2, 24); s = F.stat(u); d = phi(net, F.z(np.concatenate([x] + [rot(Q, x) for Q in ROTS]), s), F.z(u[:64], s)); Ds2.append(d[:24]); Ts2.append(d[24:].reshape(48, 24, -1).transpose(1, 0, 2))
Ds2, Ts2 = np.concatenate(Ds2), np.concatenate(Ts2); mu2, sc2 = Ds2.mean(0), Ds2.std(0).mean(); hold = len(Ds2) * 3 // 4
LAM2 = min((1e-4, 1e-3, 1e-2, 1e-1, 1.), key=lambda l: ((krr((Ds2[:hold] - mu2) / sc2, Ts2[:hold].reshape(hold, -1), (Ds2[hold:] - mu2) / sc2, l) - Ts2[hold:].reshape(len(Ds2) - hold, -1)) ** 2).mean())
fR = kfit((Ds2 - mu2) / sc2, Ts2.reshape(len(Ds2), -1), LAM2)
def rotsF(d): o = fR((d - mu2) / sc2).reshape(len(d), 48, -1); o[:, HID] = d; return o
# control class 2: the identity shrunk toward the training mean by 47 factors .30-.98 (no turn at all)
ALF = np.linspace(.3, .98, 47); OTH = [h for h in range(48) if h != HID]
def scalF(d): o = np.repeat(d[:, None], 48, 1).copy(); [o.__setitem__((slice(None), h), mu + a * (d - mu)) for h, a in zip(OTH, ALF)]; return o
E3 = np.random.default_rng(0).random((5, 3)) * .8 + .1; INV = {h: int(np.argmin([np.abs(Tw['asym'][k](Tw['asym'][h](E3)) - E3).sum() for k in range(48)])) for h in range(48)}
def inst2(M, a, b, w, r, g=None):
    I, J = Face(M[a], r), Face(M[b], r); W = WORLD[w]; u, v, x, l = W(r, 128), W(r, 128), W(r, 64), W(r, 32)
    xi, li, ui = (x, l, u) if g is None else tuple(Tw['asym'][g](q) for q in (x, l, u))          # positive control: surface I reads turned items, labels and pool; the pool's distribution is unchanged
    sI, sJ = I.stat(ui), J.stat(v); A = phi(net, I.z(np.concatenate([xi, li, ui]), sI), I.z(ui[:64], sI)); B = phi(net, J.z(np.concatenate([x, l, v]), sJ), J.z(v[:64], sJ))
    return A, B, I.z(np.concatenate([xi, li]), sI), J.z(np.concatenate([x, l]), sJ)
def stats(T, B):
    Dh = np.stack([E.Memory.dist(T[:64, h], B[:64]) for h in range(48)]); Lh = np.stack([E.Memory.dist(T[64:96, h], B[64:96]) for h in range(48)]); gap = np.array([2 * md(T[96:, h], B[96:]) - md(T[96:, h], T[96:, h]) for h in range(48)])
    return Dh / np.median(Dh[HID]), Lh / np.median(Lh[HID]), (gap - gap.min()) / (np.median(np.abs(gap - np.median(gap))) + 1e-9)
def ask2(Lh, lw, k, how, rng, lv):
    left = list(rng.permutation(32)); pred = Lh.argmin(2); ties = 0; tops = []
    for _ in range(k):
        w = norm(lw)
        if how == 'select': dis = [1 - max(w[pred[:, i] == j].sum() for j in set(pred[:, i])) for i in left]; i = left[int(np.argmax(dis))]; ties += max(dis) < 1e-6
        elif how == 'eig':
            S = -lam * Lh[:, left, :]; P = np.exp(S - logsumexp(S, 2, keepdims=True)); m = np.einsum('h,hij->ij', w, P); eig = -(m * np.log(m + 1e-300)).sum(1) - w @ (-(P * np.log(P + 1e-300)).sum(2)); i = left[int(np.argmax(eig))]; ties += eig.max() < 1e-6
        elif how == 'oracle':
            best = None
            for c in left:
                l2 = lw + like(Lh, c, lam); val = (lv[int(np.argmax(l2))], norm(l2).max())
                if best is None or val > best[0]: best = (val, c)
            i = best[1]
        else: i = left[0]
        left.remove(i); lw = lw + like(Lh, i, lam); tops.append(float(norm(lw).max()))
    h = int(np.argmax(lw)); return h, norm(lw), ties, tops
def loo_krr(A, Y, B):
    best = None
    for l in (1e-3, 1e-2, 1e-1, 1.):
        e = np.mean([((krr(np.delete(A, k, 0), np.delete(Y, k, 0), A[k:k + 1], l) - Y[k:k + 1]) ** 2).sum() for k in range(len(A))])
        if best is None or e < best[0]: best = (e, l)
    return krr(A, Y, B, best[1])
def analyse(T, B, target, rr, full=True, fid=None, A=None):
    Dh, Lh, g = stats(T, B); RK = np.stack([rk(Dh[h]) for h in range(48)]); lv = RK.mean(1); hb = int(lv.argmax()); h1, h2 = int(RK[:, :32].mean(1).argmax()), int(RK[:, 32:].mean(1).argmax())
    lw0 = prior(rho) - be * g; w0 = norm(lw0); tg = hb if target is None else target
    o = dict(net=lv[HID], best=lv[hb], best_cf=(RK[h1, 32:].mean() + RK[h2, :32].mean()) / 2, best_cf_is_id=(h1 == HID) + (h2 == HID), commit=lv[int(g.argmin())], gap_id=int(g.argmin()) == HID, gap_tg=int(g.argmin()) == tg,
             gap_rank_tg=int((g < g[tg]).sum()), weighted=float(rk(np.tensordot(w0, Dh, 1)).mean()), ratio_tg=float(w0[tg] / np.exp(prior(rho)[tg])), sp=float(spearmanr(-g, lv)[0]), lv_tg=lv[tg], best_is_tg=hb == tg, best_is_id=hb == HID,
             var=float(np.mean([T[:, h].var(0).sum() / T[:, HID].var(0).sum() for h in OTH])), top1_net=float((Dh[HID].argmin(1) == np.arange(64)).mean()))
    if fid is not None: o['fid'] = float(rk(E.Memory.dist(fid[:64], B[:64])).mean()); o['same_id_fid'] = float((Dh[HID].argmin(1) == E.Memory.dist(fid[:64], B[:64]).argmin(1)).mean())
    top = np.argsort(-w0)[:2]; o['same_top2'] = float((Dh[top[0]].argmin(1) == Dh[top[1]].argmin(1)).mean()); o['top1_top2'] = [float((Dh[t].argmin(1) == np.arange(64)).mean()) for t in top]
    for pn, lwp in (('i3', lw0), ('flat', np.zeros(48))):
        for k in ((1, 2, 4, 8, 16, 32) if full or pn == 'i3' else (4, 32)):
            reps = [ask2(Lh, lwp, k, 'random', rr, lv) for _ in range(1 if k == 32 else 3)]
            o[f'{pn}_r{k}'] = float(np.mean([lv[h] for h, *_ in reps])); o[f'{pn}_r{k}_hit'] = float(np.mean([h == tg for h, *_ in reps])); o[f'{pn}_r{k}_id'] = float(np.mean([h == HID for h, *_ in reps])); o[f'{pn}_r{k}_mass'] = float(np.mean([w[tg] for _, w, _, _ in reps])); o[f'{pn}_r{k}_top'] = reps[0][3]; o[f'{pn}_r{k}_h'] = [int(h) for h, *_ in reps]
    if full:
        for how in ('select', 'eig', 'oracle'):
            for k in ((4, 8, 16) if how != 'oracle' else (4, 8)):
                h, w, ties, tops = ask2(Lh, lw0, k, how, rr, lv); o[f'{how}{k}'] = lv[h]; o[f'{how}{k}_hit'] = h == tg; o[f'{how}{k}_ties'] = int(ties); o[f'{how}{k}_top'] = tops
    return o, Dh, Lh, g, lv
rec = []; FA = fam('x14'); nrep = 0
for i, (a, b) in enumerate(pairs(FA, 66, G(seed, 44))):
    if i >= NPAIR: break
    for p, w in enumerate(('asym', f'new{(i + seed) % 6}')):
        A, B, ZI, ZJ = inst2(FA, a, b, w, G(seed, 45, i, p)); T, fid = turnsF(A); e = dict(a=a, b=b, p=p, pop=w)
        # exact replay of i3_check's arms for this pair (same random calls), checked against the committed record
        Dh, Lh, g = stats(T, B); lw = prior(rho) - be * g; rr = np.random.default_rng([seed, 46, i, p]); rep = dict(net=rk(Dh[HID]).mean(), label32=ask(Dh, Lh, lw, lam, 32, 'random', rr))
        for k in (4, 8, 16): rep[f'select{k}'] = ask(Dh, Lh, lw, lam, k, 'select', rr); rep[f'random{k}'] = float(np.mean([ask(Dh, Lh, lw, lam, k, 'random', rr) for _ in range(3)]))
        ref = REF[2 * i + p]; assert ref['a'] == a and ref['p'] == p; e['replay_maxdiff'] = float(max(abs(rep[k] - ref[k]) for k in rep)); nrep += e['replay_maxdiff'] < 2e-3
        rq = np.random.default_rng([979, seed, i, p])
        e['turn'], *_ = analyse(T, B, None, rq, True, fid, A)
        e['rot'], *_ = analyse(rotsF(A), B, None, rq, True)
        e['scal'], *_ = analyse(scalF(A), B, None, rq, False)
        e['scal']['same_id_a90'] = float((stats(scalF(A), B)[0][HID].argmin(1) == stats(scalF(A), B)[0][OTH[int(np.argmin(np.abs(ALF - .9)))]].argmin(1)).mean())
        # flexible use of the same labels (no 48-map family): kernel regression between raw readings, and a correction in description space
        for k in (8, 16, 32): e[f'raw{k}'] = float(ranks(loo_krr(ZI[64:64 + k], ZJ[64:64 + k], ZI[:64]), ZJ[:64]).mean()); e[f'corr{k}'] = float(ranks(A[:64] + loo_krr(A[64:64 + k], B[64:64 + k] - A[64:64 + k], A[:64]), B[:64]).mean())
        rec.append(e)
    # positive control on the practised population: a known wrong turn g imposed before surface I (items, labels and pool), invisible to the pools; the right turn is INV[g]
    g0 = int(np.random.default_rng([90, seed, i]).choice(OTH)); h0 = INV[g0]; A, B, ZI, ZJ = inst2(FA, a, b, 'asym', G(seed, 945, i), g0); T, fid = turnsF(A); A2, B2, _, _ = inst2(FA, a, b, 'asym', G(seed, 945, i))
    e = dict(a=a, b=b, p=2, pop='asym+turn', g=g0, h0=h0, untouched_net=float(ranks(A2[:64], B2[:64]).mean())); e['turn'], *_ = analyse(T, B, h0, np.random.default_rng([980, seed, i]), True, fid, A); rec.append(e)
    print(seed, i, round(time.time() - t0), 's', flush=True)
json.dump(dict(seed=seed, rho=rho, beta=be, lam=lam, LAM=LAM, LAM2=LAM2, replay_ok=nrep, replay_n=2 * min(NPAIR, 66), rec=rec), open(f'{OUTD}/probe_{seed}.json', 'w'), default=lambda v: v.item() if hasattr(v, 'item') else str(v))
print(seed, 'done', round(time.time() - t0), 's; replay ok', nrep, flush=True)
