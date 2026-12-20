import sys, numpy as np, pytest, torch; sys.path.insert(0, 'experiments/x14'); import x14; from x14 import *; from test14 import shuffle, pct, learn, lift
@pytest.fixture(autouse=True, params=['full', 'flip', 'cycle'])
def every_twist(request, monkeypatch): monkeypatch.setattr(x14, 'TWIST', request.param); return request.param
def test_twist_keeps_population_and_inverts(every_twist):
    x = WORLD['asym'](np.random.default_rng(1), 20000)
    for s in range(6):
        a, b = twist(s, 1), twist(s, 2); assert (a.p, tuple(a.s)) != (b.p, tuple(b.s)); d = lambda u, v: np.abs(u - v).mean(); assert min(d(a(x), x), d(b(x), x), d(a(x), b(x))) > .12
        if every_twist != 'flip': assert all(i != j for i, j in zip(a.p, b.p)) and all(a.p[j] != j and b.p[j] != j for j in range(3))
        for t in (a, b): y = t(x); assert np.abs(np.sort(x, 0) - np.sort(y, 0)).mean() < .004 and np.abs(np.corrcoef(y.T) - np.eye(3)).max() < .03 and np.abs(t.inv()(y) - x).max() < .01
@pytest.fixture(autouse=True, params=[False, True])
def fixed(request, monkeypatch): monkeypatch.setattr(x14, 'FIXED', request.param); nodes.cache_clear(); yield request.param; nodes.cache_clear()
def test_fixed_nodes_repeat(fixed):
    k, mk = list(nodes(3).items())[5]; r = np.random.default_rng(0); I, J = (show(mk, 'asym', r, fixed) for _ in range(2)); x = np.random.default_rng(1).random((9, 3)); same = np.allclose(I.f(act(I.h, x)), J.f(act(J.h, x))); assert same == fixed
def stream(name, n=400):
    """what the training loop draws for pairs, as bytes"""
    f, rng, W, out = graph(3, name), np.random.default_rng(5), WORLD['asym'], []; G = groups(3); inv = {v: k for k, v in nodes(3).items()}; fx = x14.FIXED; half = {k: g > 1 for g in range(4) for k in G[g]}
    for _ in range(n): x = W(rng, 24); f1, t1, f2, t2 = f(rng); I, J = show(f1, 'asym', rng, fx), show(f2, 'asym', rng, fx); out.append((inv[f1], inv[f2], I(t1(x) if t1 else x).tobytes(), J(t2(x) if t2 else x).tobytes(), I.U.tobytes() + J.U.tobytes(), half[inv[f1]] != half[inv[f2]]))
    return out
def test_counterfactual_changes_only_the_far_side_of_the_middle_link():
    a, b = stream('chain1'), stream('chain2'); n = 0
    for p, q in zip(a, b):
        assert p[:2] == q[:2] and p[4:] == q[4:]; d = (p[2] != q[2]) + (p[3] != q[3]); assert d == int(p[5]); n += d
        if d: G = groups(3); far = 0 if p[0] in G[2] + G[3] else 1; assert p[2 + far] != q[2 + far] and p[3 - far] == q[3 - far]
    assert 90 < n < 180
def test_graphs_pair_only_their_edges():
    for name, ok in dict(chain1={(0, 1), (1, 2), (2, 3)}, cut={(0, 1), (2, 3)}, mid2={(1, 2)}).items(): G = groups(3); g = {k: i for i in range(4) for k in G[i]}; assert {tuple(sorted((g[p[0]], g[p[1]]))) for p in stream(name)} == ok
def test_twin_scrambles_partners():
    r = np.random.default_rng(2); v = []
    for _ in range(200): x = WORLD['asym'](r, 64); v.append(pct(x, shuffle(r, 'asym')(x)))
    assert abs(np.mean(v) - 50) < 1.2 and pct(x, x) == 100
def test_learner_transfers_under_identity_and_not_under_noise():
    r = np.random.default_rng(3); x, z = r.random((128, 3)), r.random((400, 3)); k = lambda v: (v[:, 0] - v[:, 1] * v[:, 2])[:, None]; Y = np.where(k(x[:64]) < k(x[64:]), 1., -1.); Z = k(z[:200]) < k(z[200:]); g = lambda a, b: ((learn(lift(a[:64]) - lift(a[64:]), Y, lift(b[:200]) - lift(b[200:])) > 0) == Z).mean()
    assert g(x * 4 - 2, z * 4 - 2) > .85 and .35 < g(x * 4 - 2, r.random((400, 3)) * 4 - 2) < .65
def test_new_populations_are_unlike_the_practised_one():
    base = np.sort(WORLD['asym'](np.random.default_rng(1), 20000), 0)
    for i in range(NPOP): x = WORLD[f'new{i}'](np.random.default_rng(2), 20000); assert x.min() >= .05 and x.max() <= .95 and min(np.abs(np.sort(act(h, x), 0) - base).mean() for h in H) > .09
def test_counterfactual_inside_the_real_training_loop(every_twist, fixed, monkeypatch):
    """every array the networks are fed by train() itself: answers, pools and kind labels identical, pair readings differ only on the far side of the middle link"""
    if every_twist != 'full': pytest.skip('one twist is enough')
    seen = []; go = x14.Named.forward; monkeypatch.setattr(x14.Named, 'forward', lambda s, r, U, k: (seen[-1].append((r.numpy().copy(), U.numpy().copy(), k.numpy().copy())), go(s, r, U, k))[1]); keys = E.rules(3, E.blind().RULES)[1][:20]; M = list(nodes(3).values()); g = {NAMES.index(k): i for i in range(4) for k in groups(3)[i]}
    for a in ('chain1', 'chain2'): seen.append([]); torch.manual_seed(0); train(3, 'true', M, graph(3, a), 'asym', keys, 1, label=True)
    (A1, P1), (A2, P2) = seen; assert all((u == v).all() for u, v in zip(A1, A2)) and (P1[1] == P2[1]).all() and (P1[2] == P2[2]).all(); n = len(P1[0]) // 2
    for i in range(n): x, y = g[P1[2][i]], g[P1[2][i + n]]; cross = (x < 2) != (y < 2); d = [(P1[0][j] != P2[0][j]).any() for j in (i, i + n)]; assert d == [cross and x > 1, cross and y > 1]
def test_new_rules_are_not_training_rules():
    ids = askedrules(2); tr, _, new, _ = E.rules(2, E.blind().RULES); x = np.random.default_rng(0).random((50, 3)); assert len(ids) == 20 and not set(ids[:10].tolist()) & set(tr.tolist()) and set(ids[10:].tolist()) <= set(tr.tolist()) and np.allclose(E.kmany(ids[:10], x), np.stack([k(x) for k in new], 1))
