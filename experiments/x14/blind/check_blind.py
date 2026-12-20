"""DO NOT READ BEFORE X14 IS SCORED.
Checks for blind.py.  Usage: check_blind.py instances seed_base [only=name,name|all].  Adapted from X12's checker.
Every generator seed derives from seed_base (instances base+i, speed base+1000+i, roles base+2000+i, variety base+3000+i).
R1 and R1b are run on BOTH populations: uniform, and the lopsided one (decoder retrained on it).  R2 uses uniform only;
its lopsided value is reported.  Tiers (no pass/fail), by affine-16 unexplained variance, median instance, uniform:
mild < 0.10 <= medium < 0.30 <= strong.  Thresholds fixed before run 1:
 R1 recover : every instance, every attribute: R2 >= 0.97 on 2000 fresh x, decoder fitted on 20000 examples
              (local-linear 24-nearest-neighbour; if it misses, a torch MLP on the same data gets a try).
 R1b no twins: 60 fresh x per instance; from the 8 most similar readings whose x is > 0.15 away, damped Gauss-Newton
              searches the cube for a twin still > 0.15 away (largest coordinate).  Best twin's rms reading gap must be
              >= 0.02 channel sd for every x tried (0 = exact ambiguity).
 R2 not easy: affine ridge on 16 examples (best penalty chosen ON THE TEST SET, i.e. in its favour; mean of 8
              draws): mean-over-attributes unexplained variance >= 0.02 AND >= 5x the decoder's, in >= 90% of instances.
 R3 sane    : finite, |reading|<1e4, no constant channel (sd > 1e-3 x median channel sd and > 1e-6),
              make+100 items < 3 ms (median of 60), same seed -> same output, repeat/subset/single/reversed
              batches agree to 1e-9 relative, input not modified.
 R4 roles   : f.roles is a permutation; all six occur over 60 seeds; and forcing the identity permutation with the
              same constants reproduces f through x[:, roles].
 R5 varied  : typical gap between two instances with the same roles at the same x, in units of the channel sd
              pooled over the pair: median over pairs >= 0.3.
Also reported, no threshold: decoder R2 with 1% (of channel sd) noise; affine R2 on 20000 examples; collisions
(fraction of fresh x whose nearest reading among the 20000 belongs to an x more than 0.15 away, and the max gap).
"""
import sys, time, traceback
import numpy as np
from scipy.spatial import cKDTree
import blind

NTR, NTE, K = 20000, 2000, 24
BASE = int(sys.argv[2]) if len(sys.argv) > 2 else 0
CTRL = "robot_arm"                # family the negative controls are built on
TIERS = {}
ERRORS = []


def draw(rng, n):
    return rng.uniform(0.05, 0.95, (n, 3))


def lopsided(rng, n):
    m = rng.random(n) < .7
    return .05 + .9 * np.stack([rng.beta(1, 3.5, n), rng.beta(6, 2, n), np.where(m, rng.beta(8, 22, n), rng.beta(30, 5, n))], 1)


def r2(y, yh):
    return 1 - ((y - yh) ** 2).mean(0) / y.var(0)


def local_linear(tree, A, X, B):
    """Ridge-regularised local affine fit in the K nearest training readings (dual form)."""
    _, idx = tree.query(B, k=K)
    N, T = A[idx], X[idx]
    mu, tm = N.mean(1, keepdims=True), T.mean(1, keepdims=True)
    N, T = N - mu, T - tm
    G = np.einsum("nic,njc->nij", N, N)
    tr = np.trace(G, axis1=1, axis2=2)[:, None, None]
    G = G + (1e-3 * tr / K + 1e-12) * np.eye(K)
    k = np.einsum("nic,nc->ni", N, B - mu[:, 0])
    return np.einsum("ni,nit->nt", np.linalg.solve(G, k[..., None])[..., 0], T) + tm[:, 0], idx[:, 0]


def mlp(A, X, B):
    import torch
    torch.manual_seed(0); torch.set_num_threads(1)
    A, B, Y = (torch.tensor(v, dtype=torch.float32) for v in (A, B, (X - 0.5) / 0.26))
    net = torch.nn.Sequential(torch.nn.Linear(24, 256), torch.nn.GELU(), torch.nn.Linear(256, 256), torch.nn.GELU(),
                              torch.nn.Linear(256, 256), torch.nn.GELU(), torch.nn.Linear(256, 3))
    steps = 6000
    opt = torch.optim.Adam(net.parameters(), 2e-3)
    sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        i = torch.randint(len(A), (256,))
        loss = ((net(A[i]) - Y[i]) ** 2).mean()
        opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    with torch.no_grad():
        return net(B).double().numpy() * 0.26 + 0.5


def affine(A, X, B, Y, lams):
    mu, tm = A.mean(0), X.mean(0)
    U, S, V = np.linalg.svd(A - mu, full_matrices=False)
    best = None
    for l in lams:
        W = V.T @ ((S / (S * S + l))[:, None] * (U.T @ (X - tm)))
        r = r2(Y, (B - mu) @ W + tm)
        if best is None or r.mean() > best.mean():
            best = r
    return best


def twins(f, X, A, mu, s, Y):
    """Smallest rms standardised reading gap to a point more than 0.15 away, over the given Y."""
    g = lambda x: (f(x) - mu) / s
    T = g(Y)
    D = ((T[:, None] - A[None, :4000]) ** 2).mean(2)
    D[np.abs(Y[:, None] - X[None, :4000]).max(2) <= 0.15] = np.inf
    st = np.argsort(D, 1)[:, :8]
    x, y, t = X[st.ravel()].copy(), np.repeat(Y, 8, 0), np.repeat(T, 8, 0)
    best = np.sqrt(np.take_along_axis(D, st, 1).min(1))
    cur, lam = ((g(x) - t) ** 2).mean(1), np.full(len(x), 1e-2)
    for _ in range(20):
        r = g(x)
        J = np.stack([(g(x + 1e-5 * e) - r) / 1e-5 for e in np.eye(3)], 2)
        H = np.einsum("nci,ncj->nij", J, J)
        H = H + (lam * np.trace(H, axis1=1, axis2=2) + 1e-9)[:, None, None] * np.eye(3)
        step = np.linalg.solve(H, np.einsum("nci,nc->ni", J, t - r)[..., None])[..., 0]
        z = np.clip(x + np.clip(step, -0.1, 0.1), 0.05, 0.95)
        new = ((g(z) - t) ** 2).mean(1)
        ok = new < cur
        x[ok], cur[ok] = z[ok], new[ok]
        lam = np.where(ok, lam / 4, lam * 5)
        far = np.abs(x - y).max(1) > 0.15
        best = np.minimum(best, np.sqrt(np.where(far, cur, np.inf)).reshape(-1, 8).min(1))
    return float(best.min())


class Forced:
    """rng whose permutation(3) is drawn (stream stays in step) but replaced by the identity."""
    def __init__(self, seed): self.r = np.random.default_rng(seed)
    def __getattr__(self, n): return getattr(self.r, n)
    def permutation(self, v):
        out = self.r.permutation(v)
        return np.arange(3) if np.isscalar(v) and v == 3 else out


def instance(make, seed):
    """Per-instance measurements for R1, R2, R3."""
    rng = np.random.default_rng([seed, 77])
    f = make(np.random.default_rng(seed))
    X, Y = draw(rng, NTR), draw(rng, NTE)
    A, B = np.asarray(f(X)), np.asarray(f(Y))
    m = dict(roles=tuple(int(i) for i in f.roles), shape=A.shape == (NTR, 24) and B.shape == (NTE, 24))
    m["finite"] = bool(np.isfinite(A).all() and np.isfinite(B).all())
    m["maxabs"] = float(np.nanmax(np.abs(A)))
    sd = A.std(0)
    m["const"] = int((~((sd > 1e-3 * np.median(sd)) & (sd > 1e-6))).sum())
    # determinism and batch independence
    scale = np.where(sd > 0, sd, 1) + np.abs(A).max(0)
    Yc = Y[:200].copy()
    ref = f(Yc)
    alts = [f(Yc), make(np.random.default_rng(seed))(Yc), f(Yc[::-1])[::-1], np.concatenate([f(Yc[i:i + 1]) for i in range(40)]),
            f(Yc[:17]), B[:200]]
    m["batch"] = max(float(np.nanmax(np.abs(a - ref[:len(a)]) / scale)) for a in alts)
    m["exact"] = all(np.array_equal(a, ref[:len(a)]) for a in alts)
    m["pure"] = np.array_equal(Yc, Y[:200])
    if not (m["finite"] and m["shape"]):
        m["full"] = m["full2"] = m["noisy"] = m["aff16"] = m["affall"] = np.full(3, np.nan)
        m["coll"] = m["gap"] = m["twin"] = m["twin2"] = m["aff2"] = np.nan; m["dec"] = m["dec2"] = "none"
        return m
    mu, s = A.mean(0), np.where(sd > 1e-9, sd, 1)
    A, B = (A - mu) / s, (B - mu) / s
    tree = cKDTree(A)
    m["twin"] = twins(f, X, A, mu, s, Y[:60])
    P, near = local_linear(tree, A, X, B)
    m["full"], m["dec"] = r2(Y, P), "local"
    d = np.abs(X[near] - Y).max(1)
    m["coll"], m["gap"] = float((d > 0.15).mean()), float(d.max())
    if m["full"].min() < 0.97:
        alt = r2(Y, mlp(A, X, B))
        if alt.min() > m["full"].min():
            m["full"], m["dec"] = alt, "mlp"
    An = A + 0.01 * rng.normal(size=A.shape)
    m["noisy"] = r2(Y, local_linear(cKDTree(An), An, X, B + 0.01 * rng.normal(size=B.shape))[0])
    lams = 10.0 ** np.arange(-4, 3.1, 0.5)
    # second population: same instance, fresh lopsided items, decoder refitted
    X2, Y2 = lopsided(rng, NTR), lopsided(rng, NTE)
    A2, B2 = np.asarray(f(X2)), np.asarray(f(Y2))
    m["finite"] = m["finite"] and bool(np.isfinite(A2).all() and np.isfinite(B2).all())
    m["full2"], m["twin2"], m["dec2"], m["aff2"] = np.full(3, np.nan), np.nan, "none", np.nan
    if m["finite"]:
        mu2, s2 = A2.mean(0), np.where(A2.std(0) > 1e-9, A2.std(0), 1)
        A2, B2 = (A2 - mu2) / s2, (B2 - mu2) / s2
        m["twin2"] = twins(f, X2, A2, mu2, s2, Y2[:60])
        m["full2"], m["dec2"] = r2(Y2, local_linear(cKDTree(A2), A2, X2, B2)[0]), "local"
        if m["full2"].min() < 0.97:
            alt = r2(Y2, mlp(A2, X2, B2))
            if alt.min() > m["full2"].min():
                m["full2"], m["dec2"] = alt, "mlp"
        m["aff2"] = 1 - np.mean([affine(A2[i:i + 16], X2[i:i + 16], B2, Y2, lams).mean() for i in range(0, 128, 16)])
    m["aff16"] = np.mean([affine(A[i:i + 16], X[i:i + 16], B, Y, lams) for i in range(0, 128, 16)], 0)
    m["affall"] = affine(A, X, B, Y, [1e-3])
    return m


def speed(make):
    X, ts = draw(np.random.default_rng(1), 100), []
    for i in range(70):
        rng = np.random.default_rng(BASE + 1000 + i)
        t = time.perf_counter(); make(rng)(X); ts.append(time.perf_counter() - t)
    return 1e3 * float(np.median(ts[10:]))


def role_check(make):
    X, seen, bad = draw(np.random.default_rng(2), 50), set(), 0
    for seed in range(BASE + 2000, BASE + 2060):
        f, g = make(np.random.default_rng(seed)), make(Forced(seed))
        r = np.asarray(f.roles)
        if sorted(r.tolist()) != [0, 1, 2]:
            bad += 1; continue
        seen.add(tuple(r.tolist()))
        a = f(X)
        bad += not np.allclose(a, g(X[:, r]), rtol=1e-9, atol=1e-9 * np.abs(a).max())
    return len(seen), bad


def variety(make):
    X = draw(np.random.default_rng(3), 400)
    R = [make(Forced(BASE + 3000 + i))(X) for i in range(40)]
    out = []
    for i in range(0, 40, 2):
        a, b = R[i], R[i + 1]
        sd = np.sqrt((a.var(0) + b.var(0)) / 2) + 1e-12
        out.append(float(np.median(np.sqrt((((a - b) / sd) ** 2).mean(1)))))
    return float(np.median(out)), float(min(out))


def check(name, make, n):
    """Returns the set of failed requirements; prints one block."""
    fails, M = set(), []
    for i in range(n):
        try:
            M.append(instance(make, BASE + i))
        except Exception as e:
            ERRORS.append((name, i, repr(e))); fails.add("ERROR")
    if not M:
        print(f"\n== {name}\n   every instance crashed: {ERRORS[-1][2]}\n   FAIL ['ERROR']"); return fails, None
    S = lambda k: np.array([m[k] for m in M])
    byattr = lambda k: S(k).reshape(len(M), 3)
    full, aff = byattr("full"), byattr("aff16")
    fails |= {"R1"} if not (full >= 0.97).all() else set()
    if not S("twin").min() >= 0.02: fails.add("R1b")
    if not (byattr("full2") >= 0.97).all(): fails.add("R1:lopsided")
    if not S("twin2").min() >= 0.02: fails.add("R1b:lopsided")
    ef, ea = 1 - full.mean(1), 1 - aff.mean(1)
    hard = (ea >= 0.02) & (ea >= 5 * ef)
    fails |= {"R2"} if not hard.mean() >= 0.9 else set()
    if not (S("finite").all() and S("shape").all() and S("maxabs").max() < 1e4): fails.add("R3:finite/scale")
    if S("const").max() > 0: fails.add("R3:constant")
    if not S("batch").max() < 1e-9: fails.add("R3:batch/determinism")
    if not S("pure").all(): fails.add("R3:input modified")
    ms = roles = var = None
    try:
        ms = speed(make); roles = role_check(make); var = variety(make)
        if ms >= 3: fails.add("R3:slow")
        if roles != (6, 0): fails.add("R4")
        if not var[0] >= 0.3: fails.add("R5")
    except Exception as e:
        ERRORS.append((name, "extra", repr(e))); fails.add("ERROR")
    q = lambda a: " ".join(f"{v:.4f}" for v in a)
    ro = S("roles")
    byrole = np.mean([aff[i][ro[i]] for i in range(len(M))], 0)
    print(f"\n== {name}   ({len(M)}/{n} instances ran)")
    print(f"   R1 decoder R2  worst instance u,v,w: {q(full.min(0))} | median {q(np.median(full, 0))} | by MLP: {int((S('dec') == 'mlp').sum())}")
    print(f"      with 1% noise: worst {q(byattr('noisy').min(0))} | median {q(np.median(byattr('noisy'), 0))}")
    print(f"      collisions>0.15: worst {S('coll').max():.4f} mean {S('coll').mean():.5f} | largest gap {S('gap').max():.3f}"
          f" | R1b closest twin: worst {S('twin').min():.3f} sd, median {np.median(S('twin')):.3f} sd")
    print(f"   LOPSIDED R1 worst {q(byattr('full2').min(0))} | median {q(np.median(byattr('full2'), 0))} | by MLP: {int((S('dec2') == 'mlp').sum())}"
          f" | R1b closest twin: worst {S('twin2').min():.3f} sd, median {np.median(S('twin2')):.3f} sd | affine-16 unexplained median {np.median(S('aff2')):.3f}")
    une = float(np.median(ea)); TIERS[name] = (une, "mild" if une < 0.10 else "medium" if une < 0.30 else "strong")
    print(f"   TIER {TIERS[name][1]} (affine-16 unexplained, median {une:.3f}) | unexplained/decoder error min {(ea / ef).min():.0f}")
    print(f"   R2 affine-16 R2 median u,v,w: {q(np.median(aff, 0))} | mean-attr median {np.median(aff.mean(1)):.3f} range {aff.mean(1).min():.3f}..{aff.mean(1).max():.3f}"
          f" | by role {q(byrole)} | harder in {hard.mean():.0%}")
    print(f"      affine on 20000: mean-attr median {np.median(byattr('affall').mean(1)):.3f}")
    print(f"   R3 max|r| {S('maxabs').max():.4g} const {S('const').max()} batch dev {S('batch').max():.1e} (bit-identical in {S('exact').mean():.0%}) time {ms if ms is None else round(ms, 2)} ms")
    print(f"   R4 role orders seen, mismatches: {roles} | R5 gap between instances median, min: {var if var is None else tuple(round(v, 2) for v in var)}")
    print(f"   {'PASS' if not fails else 'FAIL ' + str(sorted(fails))}", flush=True)
    return fails, np.array([full[i][ro[i]] for i in range(len(M))])     # by role


# ---- negative controls: each must fail for exactly the stated reason ----
def edited(edit, base=CTRL):
    def make(rng):
        f = blind.FAMILIES[base](rng)
        def g(x):
            x = np.array(x, float); edit(x, f.roles); return f(x)
        g.roles = f.roles
        return g
    return make
def _drop(x, r): x[:, r[1]] = 0.5
def _fold(x, r): x[:, r[0]] = np.abs(x[:, r[0]] - 0.5)
def post(fn):
    def make(rng):
        f = blind.FAMILIES[CTRL](rng)
        g = lambda x: fn(f(x)); g.roles = f.roles
        return g
    return make
def _const(r): r = r.copy(); r[:, 5] = 3.0; return r
def _nan(r): r = r.copy(); r[r[:, 0] > np.median(r[:, 0]), 3] = np.nan; return r
def linear(rng):
    roles, W = rng.permutation(3), rng.normal(size=(3, 24))
    f = lambda x: np.asarray(x)[:, roles] @ W
    f.roles = roles
    return f
def frozen(rng):
    roles = rng.permutation(3)
    g = blind.FAMILIES[CTRL](Forced(0))
    f = lambda x: g(np.asarray(x)[:, roles])
    f.roles = roles
    return f
def wrong_roles(rng):
    f = blind.FAMILIES[CTRL](rng)
    g = lambda x: f(x); g.roles = np.roll(f.roles, 1)
    return g
def slow(rng):
    time.sleep(0.004); return blind.FAMILIES[CTRL](rng)
def crash(rng): raise RuntimeError("deliberate")
_noise = np.random.default_rng(9)

# The R4 test compares two runs, so irreproducible output fails it too: expected for "hidden randomness".
LOST = {"R1", "R1b", "R1:lopsided", "R1b:lopsided"}
CONTROLS = [  # name, maker, exact expected failures, roles expected to be lost
    ("drops role 1", edited(_drop), LOST, [1]),
    ("folds role 0 to |t-0.5|", edited(_fold), LOST, [0]),
    ("batch-centred output", post(lambda r: r - r.mean(0)), {"R3:batch/determinism"}, []),
    ("hidden randomness", post(lambda r: r + 1e-3 * _noise.normal(size=r.shape)), {"R3:batch/determinism", "R4"}, []),
    ("constant channel", post(_const), {"R3:constant"}, []),
    ("NaN readings", post(_nan), None, []),
    ("too easy: linear", linear, {"R2"}, []),
    ("same constants every time", frozen, {"R5"}, []),
    ("wrong roles label", wrong_roles, {"R4"}, []),
    ("slow", slow, {"R3:slow"}, []),
    ("crashes", crash, {"ERROR"}, []),
]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 36
    only = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] != "all" else None
    print(__doc__); print("seed_base", BASE, "instances", n)
    t0 = time.time()
    res = {k: check(k, v, n)[0] for k, v in blind.FAMILIES.items() if not only or k in only}
    real_errors = len(ERRORS)
    if only:
        return
    print("\n#### NEGATIVE CONTROLS (3 instances each; must be REJECTED for the stated reason) ####")
    good = 0
    for name, mk, want, lost in CONTROLS:
        got, full = check("control: " + name, mk, 3)
        ok = (got == want) if want is not None else "R3:finite/scale" in got
        if lost:                                          # losing an attribute also caps the decoder, so R2 may follow
            ok = got - {"R2"} == want
        if want == LOST:
            ok = ok and all(((full[:, a] < 0.5).all() if a in lost else (full[:, a] >= 0.97).all()) for a in range(3))
        good += ok
        print(f"   -> {'rejected for the intended reason' if ok else 'CONTROL DID NOT BEHAVE'} (wanted {want or 'R3:finite/scale among them'})", flush=True)
    passed = sum(not v for v in res.values())
    print(f"\n#### TOTAL families passed {passed}/{len(res)} at {n} instances | controls rejected as intended {good}/{len(CONTROLS)}"
          f" | crashes in families {real_errors} (control crashes {len(ERRORS) - real_errors})")
    for k, v in res.items():
        print(f"   {k:16s} {TIERS.get(k, ('', ''))[1]:7s} {'PASS' if not v else 'FAIL ' + str(sorted(v))}")
    for e in ERRORS[:real_errors]:
        print("   error:", e)
    print(f"#### OVERALL {'PASS' if passed == len(res) and good == len(CONTROLS) and real_errors == 0 else 'FAIL'}   ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
