"""I-2, toy check of the theory note (research/ideas/I2_I3_THEORY.md). Seconds, exact constructions, no networks.
python i2_toy.py -> results/IDEAS/i2_toy.txt
Instances on which EVERY source is wrong and the plurality of whole answers is also wrong ("all-fail"). Which combiners can still be right, and which cannot?
Expected before running (from the propositions, not from data): oracle selection and whole-answer plurality score 0 on all-fail by definition;
componentwise plurality with 3 sources scores high, with 2 sources about chance on disagreements; a target-free Dawid-Skene estimate of competence
matches the known-competence vote with 3 sources but not with 2; the product rule beats every combiner of final answers when the truth is unproposed."""
import numpy as np
R = np.random.default_rng(1700); N, K, V = 40000, 3, 10
def sources(m, q):
    """truth y (N,K); m sources, source i correct on component j with probability q[i][j], else a uniformly wrong value"""
    y = R.integers(V, size=(N, K)); S = []
    for i in range(m):
        ok = R.random((N, K)) < np.array(q[i]); wrong = (y + R.integers(1, V, size=(N, K))) % V; S.append(np.where(ok, y, wrong))
    return y, np.stack(S, 1)                                       # (N,K), (N,m,K)
def allfail(y, S):
    whole = (S == y[:, None]).all(2)                               # (N,m): source right on the whole answer
    keys = [tuple(map(tuple, s)) for s in S]; plur = np.array([max(set(k), key=k.count) if max(k.count(x) for x in k) > 1 else None for k in keys], dtype=object)
    pok = np.array([p is not None and tuple(p) == tuple(t) for p, t in zip(plur, y)])
    return ~whole.any(1) & ~pok
def vote(S, w=None):
    """componentwise weighted plurality; w (m,K) log-odds weights; ties broken at random"""
    n, m, k = S.shape; w = np.ones((m, k)) if w is None else w; out = np.empty((n, k), int)
    for j in range(k):
        sc = np.zeros((n, V))
        for i in range(m): sc[np.arange(n), S[:, i, j]] += w[i, j]
        sc += R.random(sc.shape) * 1e-6; out[:, j] = sc.argmax(1)
    return out
def logodds(p): return np.log(p * (V - 1) / (1 - p))
def dawid_skene(S, it=50):
    """one-coin Dawid-Skene per source and component, target-free EM"""
    n, m, k = S.shape; p = np.full((m, k), .6)
    for _ in range(it):
        for j in range(k):
            ll = np.zeros((n, V))
            for i in range(m): hit = (np.arange(V)[None] == S[:, i, j][:, None]); ll += np.where(hit, np.log(p[i, j]), np.log((1 - p[i, j]) / (V - 1)))
            post = np.exp(ll - ll.max(1, keepdims=True)); post /= post.sum(1, keepdims=True)
            for i in range(m): p[i, j] = np.clip(post[np.arange(n), S[:, i, j]].mean(), .02, .98)
    return p
L = ['Toy check of I-2 (theory note research/ideas/I2_I3_THEORY.md). Answers have 3 components with 10 values each; scores are % of instances fully right.', '']
for name, q in (('3 sources, equal competence .6', [[.6] * 3] * 3), ('3 sources, each good on one component (.9) and poor elsewhere (.35)', [[.9, .35, .35], [.35, .9, .35], [.35, .35, .9]]),
                ('2 sources, each good on one component (.9), poor elsewhere (.35)', [[.9, .35, .35], [.35, .9, .35]])):
    y, S = sources(len(q), q); F = allfail(y, S); m = len(q); acc = lambda o: (100 * (o == y).all(1)[F].mean(), 100 * (o == y).all(1).mean())
    rnd = S[np.arange(N)[:, None], R.integers(m, size=(N, K)), np.arange(K)[None]]
    ds = dawid_skene(S); rows = [('oracle selection of one source (per instance)', (0.0, 100 * (S == y[:, None]).all(2).any(1).mean())),
        ('random recombination (each component from a random source)', acc(rnd)), ('componentwise plurality (target-free)', acc(vote(S))),
        ('vote weighted by Dawid-Skene competence (target-free)', acc(vote(S, logodds(ds)))), ('vote weighted by the true competence (needs labels or transfer)', acc(vote(S, logodds(np.array(q)))))]
    L.append(f'{name}: all-fail instances {100 * F.mean():.1f}% of {N}'); L += [f'  {r:<66} all-fail {a:5.1f}   overall {b:5.1f}' for r, (a, b) in rows]
    L.append(f'  Dawid-Skene estimate of competence (rows: sources): {np.round(ds, 2).tolist()}'); L.append('')
# distributions: the truth is never anyone's first choice, and at least 2 labels are proposed by nobody
L.append('Distributions over 8 labels, 3 sources. Truth gets weight a from every source; source i puts its top weight on decoy i; rest spread at random.')
for a in (.30, .25, .20):
    ok = {k: [] for k in ('plurality of first choices', 'equivariant combiner of first choices (upper bound 1/u)', 'sum rule', 'product rule')}; n = 0
    for _ in range(20000):
        P = np.zeros((3, 8))
        for i in range(3): r = R.dirichlet(np.ones(6)) * (1 - a - (a + .1)); P[i, 0] = a; P[i, 1 + i] = a + .1; P[i, [j for j in range(1, 8) if j != 1 + i]] += r[:6]
        top = P.argmax(1)
        if (top == 0).any(): continue
        n += 1; u = 8 - len(set(top)); c = np.bincount(top, minlength=8); ok['plurality of first choices'].append(c.max() > 1 and c.argmax() == 0)
        ok['equivariant combiner of first choices (upper bound 1/u)'].append(1 / u if u > 0 else 0); ok['sum rule'].append(P.sum(0).argmax() == 0); ok['product rule'].append(np.log(P + 1e-12).sum(0).argmax() == 0)
    L.append(f'  a = {a:.2f}: {n} instances where no source puts the truth first; ' + '; '.join(f'{k} {100 * np.mean(v):.1f}' for k, v in ok.items()))
L += ['', 'Controls: oracle selection and plurality must score 0 on all-fail (by definition); random recombination is the chance level of recombining; the 2-source rows are the predicted failure (two views do not identify competence).']
open('results/IDEAS/i2_toy.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
