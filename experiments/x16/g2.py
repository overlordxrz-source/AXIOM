"""X16, gate 2: evaluation. python g2.py SEED -> results/X16/gate2/eval_{SEED}.json   (X16_STANDIN=1: X14's networks stand in for the new ones, to test the code)
Populations: asym (practised by `home`), spec's own one, and twelve fresh ones (newpop(300..311)) that no code has drawn before registration. Networks: home (X14 true), home_none, spec, varied, and for seeds 0-2 varied_none, varied_long."""
import os, sys; sys.path.insert(0, 'experiments/x16'); OUT2 = os.environ.get('X16_OUT', 'results/X16/gate2'); from g0 import *
from train16 import SPEC
STAND = os.environ.get('X16_STANDIN') == '1'; NF = 12; FRESH0 = 900 if STAND else 300; WORLD.update({f'fresh{j}': newpop(FRESH0 + j) for j in range(NF)}); _r = np.random.default_rng(1651)
from scipy.special import ndtri, ndtr
for j in range(NF): QX[f'fresh{j}'] = np.sort(WORLD[f'fresh{j}'](_r, 200000), 0); Tw[f'fresh{j}'] = [Twist(p, s, f'fresh{j}') for p, s in H]
def rotations(seed):
    """48 random rotations of the three Gaussianised ranks (the first is the identity): the review's control for the 48 turns"""
    r = np.random.default_rng([1662, seed]); o = [np.eye(3)]
    while len(o) < 48: q, s = np.linalg.qr(r.normal(size=(3, 3))); q = q * np.sign(np.diag(s)); o.append(q if np.linalg.det(q) > 0 else -q)
    return o
def rotate(w, x, Rs):
    """items rotated in the population's Gaussianised ranks, mapped back through its quantiles"""
    Q = QX[w]; _g = (np.arange(len(Q)) + .5) / len(Q); z = ndtri(np.clip(np.stack([np.interp(x[:, j], Q[:, j], _g) for j in range(3)], 1), 1e-6, 1 - 1e-6)); o = []
    for R in Rs: u = ndtr(z @ R.T); o.append(np.stack([np.interp(u[:, j], _g, Q[:, j]) for j in range(3)], 1))
    return np.concatenate(o)
def load(seed):
    o = {}; get = lambda f: (lambda n: (n.load_state_dict(torch.load(f)), n.eval())[1])(E.Phi()); o['home'], o['home_none'] = get(f'results/X14/net/{seed}_true.pt'), get(f'results/X14/net/{seed}_none.pt')
    for a in ('spec', 'varied') + (('varied_none', 'varied_long') if seed < 3 else ()): o[a] = get(f'results/X14/net/{(seed + 1) % 6}_{"none" if "none" in a else "true"}.pt' if STAND else f'results/X16/net/{seed}_{a}.pt')
    return o
def instance(nets, M, a, b, w, r, ids, gwt, Rs, C=64, NQ=200):
    I, J = Face(M[a], r), Face(M[b], r); W = WORLD[w]; u, v, x = W(r, 1024), W(r, 1024), W(r, 64); A_, qi, qj = W(r, 2048), W(r, 2 * NQ), W(r, 2 * NQ); turned = np.concatenate([q(x) for q in Tw[w]]); rot = rotate(w, x, Rs); e = dict(a=a, b=b, pop=w, r={}); sg = lambda k, c: np.where(k[:c] < k[c:], 1., -1.); ans = np.concatenate([A_[:C], A_[1024:1024 + C]]); kA, ki, kj = (E.kmany(ids, v_) for v_ in (ans, qi, qj))
    sI, sJ = I.stat(u[:128]), J.stat(v[:128]); SI, SJ = I.stat(u), J.stat(v)
    for m, net in nets.items():
        P = phi(net, I.z(np.concatenate([x, ans, qi]), sI), I.z(u[:64], sI)); Q = phi(net, J.z(np.concatenate([x, qj, turned, rot]), sJ), J.z(v[:64], sJ)); A, B, T, RT = P[:64], Q[:64], Q[64 + 2 * NQ:64 + 2 * NQ + 48 * 64], Q[64 + 2 * NQ + 48 * 64:]; S = np.stack([ranks(A, T[64 * h:64 * h + 64]) for h in range(48)]); h = int(S[:, :32].mean(1).argmax()); SR = np.stack([ranks(A, RT[64 * h:64 * h + 64]) for h in range(48)]); hr = int(SR[:, :32].mean(1).argmax())
        big = float(ranks(phi(net, I.z(x, SI), I.z(u, SI)), phi(net, J.z(x, SJ), J.z(v, SJ))).mean()); fa, fi, fj = P[64:64 + 2 * C], P[64 + 2 * C:], Q[64:64 + 2 * NQ]; c, s = np.concatenate([fa, fj]).mean(0), fa.std(0).mean() + 1e-9; LA, Li, Lj = (lift((v_ - c) / s) for v_ in (fa, fi, fj))
        ok = learn(LA[:C] - LA[C:], sg(kA, C), np.concatenate([Li[:NQ] - Li[NQ:], Lj[:NQ] - Lj[NQ:]])) > 0; tr = np.concatenate([sg(ki, NQ), sg(kj, NQ)]) > 0; acc = [[100 * float((ok == tr)[f * NQ:(f + 1) * NQ, 10 * j:10 * j + 10].mean()) for j in range(3)] for f in (0, 1)]
        e['r'][m] = dict(match=float(ranks(A, B).mean()), match1024=big, nat2=float(S[HID, 32:].mean()), best2=float(S[h, 32:].mean()), rot2=float(SR[hr, 32:].mean()), within=R3(acc[0]), across=R3(acc[1]))
    if gwt: UI, UJ = I.z(u[:128], sI), J.z(v[:128], sJ); A, B = conventional(ns(UI), ns(UJ), I.z(x, sI), J.z(x, sJ), r)['gw']; e['r']['gw'] = dict(match=float(ranks(A, B).mean()))
    return e
def main(seed, n):
    nets = load(seed); Rs = rotations(seed); Z = np.load('results/X16/far_rules.npz'); a_ = askedrules(seed); ids = torch.cat([a_[10:], a_[:10], torch.tensor(Z[f'far{seed}'])]); rec = []; t = time.time()
    for grp, M in (('old', KINDS), ('new', fam('x14'))):
        for i, (a, b) in enumerate(pairs(M, n, np.random.default_rng([1660, seed, grp == 'old']))):
            for k, w in enumerate(('asym', SPEC[seed % 3], f'fresh{(i + seed) % NF}', f'fresh{(i + seed + 5) % NF}')): rec.append(dict(grp=grp, i=i, **instance(nets, M, a, b, w, np.random.default_rng([1661, seed, grp == 'old', i, k]), ids, i % 2 == 0, Rs)))
        print(seed, grp, round(time.time() - t), 's', flush=True)
    json.dump(rec, open(f'{OUT2}/eval_{seed}.json', 'x'))
if __name__ == '__main__': main(int(sys.argv[1]), int(os.environ.get('X16_N', '66')))
