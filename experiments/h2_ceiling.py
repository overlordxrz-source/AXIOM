"""H2 ceiling: best possible single deletion from the evidence (z, u, sigma) on AX14's generator. python -m experiments.h2_ceiling check | pilot FILE | run FILE"""
import itertools, json, sys, time
from collections import Counter
from math import factorial, prod
from pathlib import Path
import numpy as np
from experiments.ax14_h2 import LAWS, choose, gain, generate, stats
COEF = json.loads(Path('results/AX14_h2/summary.json').read_text())['coefficients']['context']
OLD = dict(AX14_A=LAWS['heldA'], AX14_B=LAWS['heldB'], AX17_A=[1.4]+[0]*7, AX17_B=[.15]*4+[.45]*2+[.9]*2)
POOL = [LAWS['fit1'], LAWS['fit4']]                                                # the two laws AX14's judge was trained on
LEVELS = [round(.1*i, 1) for i in range(16)]
BROAD = [[a]*k+[b]*(8-k) for a, b in itertools.combinations(LEVELS, 2) for k in range(1, 8)]+[[a]*8 for a in LEVELS]   # every law with at most two magnitudes on a grid


def new_laws(seed=8800):
    """Twelve laws never used here: six with two off-grid magnitudes (like BROAD), six with eight different magnitudes (outside BROAD)."""
    r = np.random.default_rng(seed); out = {}
    while len(out) < 6:
        k, (a, b) = int(r.integers(1, 8)), r.uniform(0, 1.5, 2)
        if abs(a-b) >= .3: out[f'two{len(out)}'] = [float(a)]*k+[float(b)]*(8-k)
    for i in range(3): out[f'normal{i}'] = [float(x) for x in abs(r.normal(0, .8, 8))]
    for i in range(3): out[f'exp{i}'] = [float(x) for x in r.exponential(.6, 8)]
    for i in range(4): k = int(r.integers(1, 4)); out[f'sparse{i}'] = [float(r.uniform(.5, 1.5))]*k+[0.]*(8-k)      # a separate group: most slots empty
    return out


def posterior(d, law, log=False):
    """Exact E[beta_j | z, u, sigma] and log evidence when the eight magnitudes are a random arrangement of `law` with random signs."""
    y, s = (d['z']+d['u'])/2, d['sigma']**2/2; kinds = Counter(law); m = np.array(list(kinds)); n = tuple(kinds.values()); T = len(m)
    q = y[..., None]*m/s[..., None]; L = -m**2/(2*s[..., None])+np.logaddexp(q, -q)-np.log(2); c = L.max(2, keepdims=True); W = L-c if log else np.exp(L-c)      # slot j, kind t
    mul, add, zero = (np.add, np.logaddexp, -np.inf) if log else (np.multiply, np.add, 0.)      # log: used only if the plain sums underflow
    def sweep(order):
        S = [{(0,)*T: np.zeros(len(y)) if log else np.ones(len(y))}]
        for j in order:
            new = {}
            for st, v in S[-1].items():
                for t in range(T):
                    if st[t] < n[t]: k = st[:t]+(st[t]+1,)+st[t+1:]; new[k] = add(new.get(k, zero), mul(v, W[:, j, t]))
            S.append(new)
        return S
    F, B = sweep(range(8)), sweep(range(7, -1, -1)); Z = F[8][n]
    if not log and Z.min() < 1e-250: return posterior(d, law, True)
    mean = np.zeros_like(y); E = m*np.tanh(q)
    for j in range(8):
        for st, v in F[j].items():
            for t in range(T):
                r = tuple(n[i]-st[i]-(i == t) for i in range(T))
                if min(r) >= 0: w = mul(mul(v, W[:, j, t]), B[7-j][r]); mean[:, j] += (np.exp(w-Z) if log else w/Z)*E[:, j, t]
    return mean, (Z if log else np.log(Z))+c[..., 0].sum(1)-np.log(factorial(8)/prod(map(factorial, n)))


MEM = (0, 1, 4, 16, 64)


def mixture(d, laws, mem=(0,)):
    """Law unknown, uniform over `laws`. With memory m the judge also used the evidence (z, u, sigma) of the m previous episodes of the same law, never any truth. Episodes wrap around."""
    P = [posterior(d, l) for l in laws]; ev = np.array([p[1] for p in P]); out = []
    for m in mem:
        w = sum(np.roll(ev, k, 1) for k in range(m+1)); w = np.exp(w-w.max(0)); w /= w.sum(0); out.append(sum(a[:, None]*p[0] for a, p in zip(w, P)))
    return out


def scale_only(d, m):
    """Same memory as broad{m}, but learns one number: mean squared signal, estimated by the average of z*u over the episode and the m before it. Then Gaussian shrinkage."""
    e = (d['z']*d['u']).mean(1); t = np.maximum(sum(np.roll(e, k) for k in range(m+1))/(m+1), 0)[:, None]; return t/(t+d['sigma']**2/2)*(d['z']+d['u'])/2


def scores(d, law, broad=True):
    z, u = d['z'], d['u']; g = lambda m: z**2-2*z*m; i = np.arange(len(z)); sh = i.copy()
    for s in np.unique(d['sigma']): k = np.flatnonzero(d['sigma'][:, 0] == s); sh[k] = np.roll(k, 1)                                         # shuffled second look, noise scale kept
    X = np.stack([np.ones_like(z), z**2, np.broadcast_to(d['sigma']**2, z.shape), z*u], -1)
    S = dict(fixed=g(u), agree=-z*u, learned=X@np.array(COEF), told=g(posterior(d, law)[0]), pool=g(mixture(d, POOL)[0]), shuffled=g(posterior(dict(d, u=u[sh]), law)[0]),
             wrong=g(posterior(d, [1.5-x for x in law])[0]), first_look=g(one_look(d, law)), oracle=d['truth'])
    S.update({f'scale{m}': g(scale_only(d, m)) for m in MEM})
    if broad: S.update({f'broad{m}': g(x) for m, x in zip(MEM, mixture(d, BROAD, MEM))})
    return S


def one_look(d, law):
    """Told the law, second look withheld: y = z with variance sigma^2."""
    return posterior(dict(z=d['z'], u=d['z'], sigma=d['sigma']*2**.5), law)[0]


def win(x): return x['mean'] >= .01 and x['lower'] > 0


def evaluate(d, law, broad=True):
    S = scores(d, law, broad); i = np.arange(len(d['z'])); V = {}; pred = {}
    for k, s in S.items(): a = choose(s); V[k] = np.where(a < 0, 0., d['truth'][i, a]); pred[k] = np.where(a < 0, 0., s[i, a])
    return dict(law=law, mean={k: stats(v) for k, v in V.items()}, acts={k: int((choose(s) >= 0).sum()) for k, s in S.items()},
                over_fixed={k: stats(v-V['fixed']) for k, v in V.items()}, over_agree={k: stats(v-V['agree']) for k, v in V.items()}, broad_over_scale={m: stats(V[f'broad{m}']-V[f'scale{m}']) for m in MEM} if broad else {}, promised_minus_got={k: stats(pred[k]-V[k]) for k in ('told', 'pool', *([f'broad{m}' for m in MEM] if broad else []))})


def check():
    r = np.random.default_rng(1)
    for law in ([1, 1, 1, 0, 0, .5, .5, .5], [1.]*4+[0.]*4, [.7]*8):                  # exact sum over all arrangements and signs
        d = {k: v[:6] for k, v in generate(99, law).items()}; mean, ev = posterior(d, law); A = sorted(set(itertools.permutations(law))); num = np.zeros((6, 8)); den = np.zeros(6)
        y, s = (d['z']+d['u'])/2, d['sigma'][:, 0]**2/2
        for a in A:
            a = np.array(a); l = np.exp(-(y-a)**2/(2*s[:, None]))/2; h = np.exp(-(y+a)**2/(2*s[:, None]))/2; p = (l+h).prod(1); den += p; num += p[:, None]*a*(l-h)/(l+h)
        lm, le = posterior(d, law, True); assert np.allclose(lm, mean, atol=1e-10) and np.allclose(le, ev, atol=1e-9); assert np.allclose(mean, num/den[:, None], atol=1e-10); assert np.allclose(ev, np.log(den/len(A))+(y**2).sum(1)/(2*s), atol=1e-8)
    d = generate(98, LAWS['heldB']); d['sigma'] = np.full_like(d['sigma'], .01); e = r.standard_normal((2, *d['z'].shape))*.01; d['z'], d['u'] = d['beta']+e[0], d['beta']+e[1]; d['truth'] = gain(d['z'], d['beta'])
    q = evaluate(d, LAWS['heldB'], False); assert all(abs(q['mean'][k]['mean']-q['mean']['oracle']['mean']) < 1e-3 for k in ('told', 'fixed')) , q['mean']
    # the broad judge on its own population: laws drawn from BROAD. Must be calibrated and beat everything that is not told the law.
    rows = [generate(int(x), BROAD[i]) for x, i in zip(range(97000, 97400), r.integers(len(BROAD), size=400))]; d = {k: np.concatenate([x[k][:20] for x in rows]) for k in rows[0]}
    t = evaluate(d, LAWS['fit4']); print('own population: broad over fixed, agree', t['over_fixed']['broad0'], t['over_agree']['broad0'], 'promised minus got', t['promised_minus_got']['broad0'])
    assert abs(t['promised_minus_got']['broad0']['mean']) < 4*t['promised_minus_got']['broad0']['se'] and t['over_fixed']['broad0']['lower'] > 0 and t['over_agree']['broad0']['lower'] > 0
    print('checks passed')


def summary(R):
    A = R['laws']; L = {k: v for k, v in A.items() if not k.startswith('sparse')}; Q = {k: v for k, v in A.items() if k not in L}; T = [k for k in L if k.startswith('two')]; O = [k for k in L if k not in T]; names = list(next(iter(L.values()))['mean'])
    share = lambda p, K: sum(L[k]['over_fixed'][p]['mean'] for k in K)/sum(L[k]['over_fixed']['told']['mean'] for k in K)
    W = {p: sum(win(L[k]['over_fixed'][p]) for k in L) for p in names}; S = {str(m): sum(win(L[k]['broad_over_scale'][str(m)]) for k in L) for m in MEM}
    ctl = all(v['mean']['told']['mean'] > v['mean'][c]['mean'] for v in A.values() for c in ('shuffled', 'wrong'))
    sp = {m: dict(over_fixed=sum(win(v['over_fixed'][f'broad{m}']) for v in Q.values()), over_scale=sum(win(v['broad_over_scale'][str(m)]) for v in Q.values())) for m in MEM}
    return dict(laws=len(L), controls_lose_everywhere=ctl, sparse_laws=len(Q), sparse_broad_wins=sp, wins_over_fixed=W, broad_wins_over_scale=S, share_of_told={p: dict(two=share(p, T), eight=share(p, O)) for p in ('pool', 'learned', *(f'{a}{m}' for a in ('broad', 'scale') for m in MEM))} if T else {},
                mean_over_fixed={p: sum(L[k]['over_fixed'][p]['mean'] for k in L)/len(L) for p in names},
                hits=dict(C1=W['told'] >= 9, C2=W['broad0'] >= 9, C3=W['pool'] >= 9, C4=W['broad16'] >= 9, C5=W['learned'] <= 4, C6=W['scale16'] >= 9, C7=S['16'] >= 9, C8=bool(T) and min(share('broad64', T), share('broad64', O)) >= .8, C9=sp[16]['over_scale'] >= 3))


if __name__ == '__main__':
    if sys.argv[1] == 'check': check()
    elif sys.argv[1] == 'score': print(json.dumps(summary(json.loads(Path(sys.argv[2]).read_text())), indent=1))
    else:
        laws, s0 = (OLD, 8700) if sys.argv[1] == 'pilot' else (new_laws(), 8801); t0 = time.time(); out = {}
        for i, (k, l) in enumerate(laws.items()): out[k] = evaluate(generate(s0+i, l), l)
        with open(sys.argv[2], 'x') as f: json.dump(dict(numpy=np.__version__, seconds=time.time()-t0, laws=out), f, indent=1)
