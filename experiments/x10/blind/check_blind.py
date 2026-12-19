"""Numerical check of every requirement on blind.py, with negative controls that must be rejected
and a positive control for the small-expression search. Exit status 0 only if all is as required."""
import hashlib, os, sys, time
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blind

t0 = time.time()
LO, HI = 0.05, 0.95
SEEDS = range(101, 107)                       # six instance draws (five required)
draw = lambda rng, n: rng.uniform(LO, HI, (n, 3))
count = dict(checks=0, failed=0)


def verdict(name, tests, want_reject=None):
    """tests: list of (label, ok). A control passes only if the test named want_reject fails."""
    assert want_reject is None or want_reject in [l for l, _ in tests]
    bad = [l for l, ok in tests if not ok]
    ok = want_reject in bad if want_reject else not bad
    count["checks"] += 1 if want_reject else len(tests)
    count["failed"] += (not ok) if want_reject else len(bad)
    msg = ("REJECTED as required: " if ok else "CONTROL NOT REJECTED ") if want_reject else ("PASS" if ok else "FAIL: ")
    print(f"   -> {name}: {msg}{', '.join(bad)}", flush=True)


# ------------------------------------------------------------------ decoders
def r2(p, y):
    return 1 - ((p - y) ** 2).mean(0) / y.var(0)


def knn(A, y, B, k=8):
    out = np.empty((len(B), 3)); a2 = (A * A).sum(1)
    for s in range(0, len(B), 500):
        b = B[s:s + 500]
        d = a2[None] - 2 * b @ A.T
        j = np.argpartition(d, k, 1)[:, :k]
        out[s:s + 500] = y[j].mean(1)
    return out


def quad(A):
    i, j = np.triu_indices(A.shape[1])
    return np.concatenate([np.ones((len(A), 1)), A, A[:, i] * A[:, j]], 1)


def ridge(A, y, B):
    P = quad(A)
    return quad(B) @ np.linalg.solve(P.T @ P + 1e-3 * np.eye(P.shape[1]), P.T @ y)


def mlp(A, y, B, h=96, epochs=40, bs=200, seed=0):
    """24-96-96-3 tanh network, Adam with cosine decay."""
    rng = np.random.default_rng(seed)
    m, s = y.mean(0), y.std(0); T = (y - m) / s
    sz = [A.shape[1], h, h, 3]
    W = [rng.normal(0, 1 / np.sqrt(sz[i]), (sz[i], sz[i + 1])) for i in range(3)] + [np.zeros((1, sz[i + 1])) for i in range(3)]
    M = [np.zeros_like(q) for q in W]; V = [np.zeros_like(q) for q in W]
    fwd = lambda X: (lambda h1: (h1, np.tanh(h1 @ W[1] + W[4])))(np.tanh(X @ W[0] + W[3]))
    t, total = 0, epochs * (len(A) // bs)
    for _ in range(epochs):
        for idx in rng.permutation(len(A)).reshape(-1, bs):
            t += 1; X = A[idx]; h1, h2 = fwd(X)
            e = 2 * (h2 @ W[2] + W[5] - T[idx]) / bs
            d2 = e @ W[2].T * (1 - h2 ** 2); d1 = d2 @ W[1].T * (1 - h1 ** 2)
            G = [X.T @ d1, h1.T @ d2, h2.T @ e, d1.sum(0, keepdims=True), d2.sum(0, keepdims=True), e.sum(0, keepdims=True)]
            lr = 3e-3 * 0.5 * (1 + np.cos(np.pi * t / total))
            for q, gq, mq, vq in zip(W, G, M, V):
                mq += 0.1 * (gq - mq); vq += 0.001 * (gq * gq - vq)
                q -= lr * (mq / (1 - 0.9 ** t)) / (np.sqrt(vq / (1 - 0.999 ** t)) + 1e-8)
    return (fwd(B)[1] @ W[2] + W[5]) * s + m


def decode(f, seed):
    rng = np.random.default_rng(9000 + seed)
    y, yt = draw(rng, 20000), draw(rng, 2000)
    A, B = f(y), f(yt)
    m, s = A.mean(0), A.std(0); s = np.where(s > 1e-9, s, 1)
    A, B = (A - m) / s, (B - m) / s
    res = {}
    for nm, d in (("knn", knn), ("quad", ridge), ("mlp", mlp)):   # simplest that reaches the bar
        res[nm] = r2(d(A, y, B), yt)
        if res[nm].min() >= 0.98: break
    best = max(res, key=lambda q: res[q].min())
    return best, res[best]


# ------------------------------------------------------------------ format checks
CORN = np.stack(np.meshgrid(*[[LO, HI]] * 3), -1).reshape(-1, 3)


def check_format(name, make, want_reject=None):
    worst, used, aff, single, mixed, amax, finite, det, roles, shape, lead = 1.0, [], [], [], [], 0, True, True, set(), True, set()
    need = 1.0
    for s in SEEDS:
        f = make(np.random.default_rng(s)); g = make(np.random.default_rng(s))
        rng = np.random.default_rng(500 + s)
        x = np.concatenate([CORN, draw(rng, 8000)]); y = f(x)
        shape &= y.shape == (len(x), 24)
        finite &= bool(np.isfinite(y).all()); amax = max(amax, np.abs(y).max())
        det &= np.array_equal(y, f(x)) and np.array_equal(y, g(x)) and np.allclose(f(x[:50]), y[:50])
        best, r = decode(f, s); used.append(best); worst = min(worst, r.min())
        sd = y.std(0); live = sd > 1e-9
        X1 = np.c_[np.ones(len(x)), x]
        res = y - X1 @ np.linalg.lstsq(X1, y, rcond=None)[0]
        aff.append(np.median(1 - res[:, live].var(0) / y[:, live].var(0)))
        # total effect of each attribute on each channel: resample that attribute only
        T = np.empty((3, 24))
        for j in range(3):
            z = x.copy(); z[:, j] = rng.uniform(LO, HI, len(x))
            T[j] = 0.5 * ((f(z) - y) ** 2).mean(0) / np.where(live, sd ** 2, 1)
        mixed.append((np.sort(T, 0)[1] > 0.01).mean())  # channels moved by >= 2 attributes
        need = min(need, T.max(1).min())
        roles.add(getattr(f, "roles", None)); lead.add("uvw"[T.mean(1).argmax()])
    print(f"{name:20s} worst R2 {worst:.4f} ({'/'.join(used)})  median affine R2 {max(aff):.3f}  mixed channels {min(mixed):.2f}"
          f"  least attr effect {need:.3f}  max|y| {amax:.0f}  role orders {len(roles)}  strongest attribute {'/'.join(sorted(lead))}")
    verdict(name, [("shape", shape), ("finite", finite), ("size<1e3", amax < 1e3), ("deterministic", det),
                   ("decodable>=0.98", worst >= 0.98), ("not affine", max(aff) < 0.9),
                   ("not single-attribute channels", min(mixed) >= 0.5), ("all attributes used", need > 0.01),
                   ("roles vary", len(roles) >= 3 and len(lead) >= 2)], want_reject)


# ------------------------------------------------------------------ small expressions
def ops(A, B):
    """All A_i op B_j, rows are expressions."""
    with np.errstate(all="ignore"):
        for a in A:
            yield a + B; yield a - B; yield a * B; yield a / B


def small_tables(x):
    S1 = np.concatenate([x.T, 1 - x.T])
    cat = lambda *gs: np.concatenate([b for g in gs for b in g])
    S2 = cat(ops(S1, S1)); S3 = cat(ops(S1, S2), ops(S2, S1))
    yield from (S1, S2, S3)
    for A, B in ((S1, S3), (S2, S2), (S3, S1)):
        yield from ops(A, B)


def best_small(keys, npairs=3000, seed=77):
    """Highest order agreement (either direction) of each key with any expression of <= 4 leaves."""
    rng = np.random.default_rng(seed)
    x = draw(rng, 2 * npairs)
    K = np.stack([np.sign(k(x)[:npairs] - k(x)[npairs:]) for k in keys], 1).astype(np.float32)
    best, n = np.zeros(len(keys)), 0
    for tab in small_tables(x):
        n += len(tab)
        with np.errstate(invalid="ignore"):           # inf - inf from a division by zero
            d = tab[:, :npairs] - tab[:, npairs:]
        sg = np.where(np.isfinite(d) & (np.abs(d) > 1e-12), np.sign(d), 0).astype(np.float32)
        best = np.maximum(best, 0.5 + 0.5 * np.abs(sg @ K / npairs).max(0))
    return best, n


# ------------------------------------------------------------------ rule checks
def check_rule(name, key, small, want_reject=None):
    rng = np.random.default_rng(4242); n = 40000
    a, b = draw(rng, n), draw(rng, n); ka, kb = key(a), key(b)
    fin = bool(np.isfinite(ka).all() and np.isfinite(key(CORN)).all() and ka.shape == (n,))
    tie = (np.abs(ka - kb) <= 1e-12 * (1 + np.abs(ka))).mean()
    dep = []
    for j in range(3):                          # pair decisions changed by resampling one attribute
        a2, b2 = a.copy(), b.copy(); a2[:, j], b2[:, j] = draw(rng, n)[:, 0], draw(rng, n)[:, 0]
        dep.append((np.sign(key(a2) - key(b2)) != np.sign(ka - kb)).mean())
    c = rng.uniform(LO, HI - 0.05, (4000, 1, 3)); P = c + rng.uniform(0, 0.05, (4000, 12, 3))
    k = key(P.reshape(-1, 3)).reshape(4000, 12)
    flat = (np.ptp(k, axis=1) <= 1e-12 * (1 + np.abs(k).max(1))).mean()
    print(f"{name:22s} best small expr {small:.4f}  ties {tie:.4f}  dependence u/v/w {dep[0]:.2f}/{dep[1]:.2f}/{dep[2]:.2f}  flat boxes {flat:.4f}")
    verdict(name, [("finite", fin), ("not a small expression (<0.98)", small < 0.98), ("ties<1%", tie < 0.01),
                   (">=2 attributes", sorted(dep)[1] > 0.05), ("no flat region", flat < 0.005)], want_reject)


def main():
    src = open(os.path.join(HERE, "blind.py"), "rb").read()
    print("blind.py sha256", hashlib.sha256(src).hexdigest(), " numpy", np.__version__)
    print("\nFORMATS")
    verdict("exactly 8 formats", [("count", len(blind.FORMATS) == 8)])
    for nm, mk in blind.FORMATS.items(): check_format(nm, mk)

    def bad_affine(rng):
        A, c = rng.normal(size=(3, 24)), rng.normal(size=24)
        return lambda x: x @ A + c

    def bad_monotone(rng):
        j, p = rng.permutation(np.arange(24) % 3), rng.uniform(0.2, 6, 24)
        return lambda x: x[:, j] ** p

    def bad_lossy(rng):
        A, c = rng.normal(size=(2, 24)) * 4, rng.normal(size=24)
        return lambda x: np.sin(np.c_[x[:, 0], x[:, 1] + x[:, 2]] @ A + c)
    print("negative controls")
    for q, why in ((bad_affine, "not affine"), (bad_monotone, "not single-attribute channels"),
                   (bad_lossy, "decodable>=0.98")): check_format(q.__name__, q, why)

    print("\nRULES")
    verdict("exactly 10 rules", [("count", len(blind.RULES) == 10)])
    bad = dict(bad_disguised_ratio=lambda x: np.exp(-x[:, 0] / x[:, 1]) ** 2,
               bad_four_leaves=lambda x: np.log((x[:, 0] + x[:, 1]) / (x[:, 2] * (1 - x[:, 0]))),
               bad_plateau=lambda x: np.maximum(x[:, 0] * np.exp(x[:, 1] ** 2 * x[:, 2]), 0.6),
               bad_one_attribute=lambda x: np.exp(x[:, 0]) + np.sin(x[:, 0]))
    why = dict(bad_disguised_ratio="not a small expression (<0.98)", bad_four_leaves="not a small expression (<0.98)",
               bad_plateau="no flat region", bad_one_attribute=">=2 attributes")
    names = list(blind.RULES) + list(bad); keys = list(blind.RULES.values()) + list(bad.values())
    best, n = best_small(keys)
    print(f"searched {n} expressions of at most four leaves on 3000 pairs")
    ctl = best[names.index("bad_four_leaves")]
    verdict("positive control: the search finds a hidden four-leaf rule", [("agreement>0.999", ctl > 0.999)])
    for nm, k, s in zip(names, keys, best):
        if nm in blind.RULES: check_rule(nm, k, s)
    print("negative controls")
    for nm, k, s in zip(names, keys, best):
        if nm in bad: check_rule(nm, k, s, why[nm])

    rng = np.random.default_rng(31); a, b = draw(rng, 40000), draw(rng, 40000)
    S = np.stack([np.sign(k(a) - k(b)) for k in blind.RULES.values()])
    G = 0.5 + 0.5 * S @ S.T / S.shape[1]
    print("pairwise agreement between rules (order as listed)")
    for r in G: print("   " + " ".join(f"{q:.2f}" for q in r))
    off = G[np.triu_indices(len(G), 1)]
    verdict(f"pairwise agreement range {off.min():.3f}..{off.max():.3f}", [("in (0.05,0.95)", off.min() > 0.05 and off.max() < 0.95)])
    dup = 0.5 + 0.5 * (S[0] * np.sign(np.exp(blind.atc(a)) - np.exp(blind.atc(b)))).mean()
    verdict(f"duplicate-rule control, agreement {dup:.3f}", [("in (0.05,0.95)", dup < 0.95)], "in (0.05,0.95)")
    print(f"\n{count['checks']} checks, {count['failed']} failed, {time.time() - t0:.0f} s")
    print("OVERALL", "PASS" if count["failed"] == 0 else "FAIL")
    return count["failed"] != 0


if __name__ == "__main__":
    sys.exit(main())
