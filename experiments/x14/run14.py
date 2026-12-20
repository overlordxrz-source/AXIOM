"""python run14.py trainA SEED {true,none,same,met} STEPS DIR | trainB SEED {chain1,chain2,mid1,mid2,cut,direct1} STEPS DIR | evalB SEED DIR ARM... | evalA SEED DIR {asym,sym,new} (new: the side test, items from a population unlike the practised one, one per seed) ; output json beside the networks or in $X14_OUT"""
import os, sys, json, time; sys.path.insert(0, 'experiments/x14'); from x14 import *
OUT = os.environ.get('X14_OUT', 'results/X14'); ENV = {k: v for k, v in os.environ.items() if k.startswith('X14_')}          # a counted run sets none
def compose(nets, seed, n, world='asym'):
    """part B: new instances of trained kinds, every pair of kinds across the halves. The SAME readings are put to every network.
    matching: percentile of the partner J(twist1(x)), J(twist2(x)) or J(x) of an item on I, each among the 64 of its own sort. near12: how often twist 1's partner is nearer than twist 2's
    transfer: 64 answered comparisons on I, then 200 questions about readings of J; the right answers follow from twist 1, from twist 2, or from the natural relation"""
    from test14 import pct, unit, lift, learn; G, N = groups(seed), nodes(seed); T = [twist(seed, 1), twist(seed, 2)]; W = WORLD[world]; ids = askedrules(seed); rec = []
    from explicit import Explicit; X = Explicit(seed, world) if FIXED else None; rows = list(nets) + (['explicit1', 'explicit2'] if FIXED else [])          # explicit: no network, one fitted map per link, applied in turn
    ph = lambda net, r, U, kd: net(torch.tensor(np.asarray(r, np.float32))[None], torch.tensor(U[:NS])[None], *([torch.tensor([NAMES.index(kd)])] if LABEL else []))[0].numpy().astype(float); R = lambda v, k: np.where(E.kmany(ids, v[:k]) < E.kmany(ids, v[k:]), 1., -1.)
    for a in (0, 1):
        for b in (2, 3):
            for p in range(4):
                for q in range(4):
                    for k in range(n):
                        r = np.random.default_rng([seed, 1411, a, b, p, q, k]); I, J = show(N[G[a][p]], world, r, FIXED), show(N[G[b][q]], world, r, FIXED); x, xa, z = W(r, 64), W(r, 128), W(r, 400); e = dict(link=f'{a}{b}', kinds=[G[a][p], G[b][q]], r={})
                        ZI, ZJ = I(np.concatenate([x, xa])), J(np.concatenate([T[0](x), T[1](x), x, z])); Ya = R(xa, 64); Yb = dict(t1=R(T[0].inv()(z), 200), t2=R(T[1].inv()(z), 200), nat=R(z, 200))
                        for m in rows:
                            if m[:8] == 'explicit': A, B = X(ZI, a, p, b, q, int(m[8])), ZJ
                            else:
                                with torch.no_grad(): A, B = ph(nets[m], ZI, I.U, G[a][p]), ph(nets[m], ZJ, J.U, G[b][q])
                            A, B = unit(A, B); P = dict(t1=B[:64], t2=B[64:128], nat=B[128:192]); d = {c: ((A[:64] - v) ** 2).sum(1) for c, v in P.items()}; fa, fb = lift(A[64:]), lift(B[192:]); h = learn(fa[:64] - fa[64:], Ya, fb[:200] - fb[200:]) > 0
                            e['r'][m] = dict(**{f'm_{c}': pct(A[:64], v) for c, v in P.items()}, near12=100 * float(np.where(d['t1'] == d['t2'], .5, d['t1'] < d['t2']).mean()), **{f'{o}_{c}': 100 * float((h == (v > 0))[:, sl].mean()) for c, v in Yb.items() for o, sl in (('a', slice(10)), ('old', slice(10, 20)))})
                        rec.append(e)
    return rec
def families():
    if os.environ.get('X14_FAKE') == '1': sys.path.insert(0, 'experiments/x12/blind')          # development: X12's spent families stand in
    else: sys.path.insert(0, 'experiments/x14/blind')
    import blind; return blind.FAMILIES
def unfamiliar(seed, d, world, n=2):
    """part A: every pair of different blind families, n times. ref = X12's `true`, trained WITH the reference surface"""
    from test14 import task, Bank; F = families(); K = list(F); ids = askedrules(seed); g = lambda *a: np.random.default_rng([seed, 1413, world == 'sym', *a]); torch.manual_seed(seed); nets = {'untrained': E.Phi().eval()}; rec = []; bank = Bank(list(KINDS.values()), world, np.random.default_rng([seed, 1412]))
    for m in ('true', 'none', 'same', 'met', 'ref'): q = torch.load(f'results/X12/net/{seed}_true.pt')[0] if m == 'ref' else torch.load(f'{d}/{seed}_{m}.pt'); net = E.Phi(); net.load_state_dict(q); nets[m] = net.eval()
    for i in range(len(K)):
        for j in range(i):
            for k in range(n): a, b = (i, j) if g(i, j, k, 3).random() < .5 else (j, i); rec.append(dict(a=K[a], b=K[b], r=task(Surf(F[K[a]], world, g(i, j, k, 0)), Surf(F[K[b]], world, g(i, j, k, 1)), world, g(i, j, k, 2), ids, nets, bank)))          # own streams: the side test sees the same instances
    return rec
if __name__ == '__main__':
    what, seed = sys.argv[1], int(sys.argv[2]); t = time.time()
    if what[:5] == 'train':
        arm, steps, d = sys.argv[3], int(sys.argv[4]), sys.argv[5]; M = list(KINDS.values()); keys = E.rules(seed, E.blind().RULES)[1]
        M = M + list(families().values()) if arm == 'met' else list(nodes(seed).values()) if what == 'trainB' else M
        net, info = train(seed, 'true' if what == 'trainB' or arm == 'met' else arm, M, graph(seed, arm) if what == 'trainB' else free(M), 'asym', keys, steps, log=500, label=LABEL and what == 'trainB'); torch.save(net.state_dict(), f'{d}/{seed}_{arm}.pt'); json.dump(dict(seed=seed, arm=arm, steps=steps, env=ENV, **info), open(f'{OUT}/train_{seed}_{arm}.json', 'w')); print(seed, arm, steps, info, flush=True)
    elif what == 'evalA': w = sys.argv[4]; rec = unfamiliar(seed, sys.argv[3], f'new{seed % NPOP}' if w == 'new' else w); json.dump(dict(seed=seed, what=f'A_{w}', env=ENV, rec=rec), open(f'{OUT}/A_{w}_{seed}.json', 'x')); print(seed, w, len(rec), round(time.time() - t), 's', flush=True)
    else:
        d, arms = sys.argv[3], sys.argv[4:]; new = Named if LABEL else E.Phi; torch.manual_seed(seed); nets = {'untrained': new().eval()}
        for m in arms: net = new(); net.load_state_dict(torch.load(f'{d}/{seed}_{m}.pt')); nets[m] = net.eval()
        rec = compose(nets, seed, 2); print('twists', [(t.p, t.s.tolist() if hasattr(t.s, 'tolist') else t.s) for t in (twist(seed, 1), twist(seed, 2))], round(time.time() - t), 's'); Q = ('m_t1', 'm_t2', 'm_nat', 'near12', 'a_t1', 'a_t2', 'a_nat'); print('link, network:', Q)
        for L, lab in (('12', 'the bridge'), ('02', 'two steps'), ('13', 'two steps'), ('03', 'three steps')):
            for m in rec[0]['r']: print(f'{L} {lab:12s}{m:10s}', [round(float(np.mean([e['r'][m][q] for e in rec if e['link'] == L])), 1) for q in Q], flush=True)
        json.dump(dict(seed=seed, what='B', env=ENV, rec=rec), open(f'{OUT}/B_{seed}.json', 'x'))
