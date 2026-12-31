"""The registered test (research/preregistrations/NEXTQ.md)."""
import json, sys, time
import numpy as np
from world import Asked
from fields_practice import PRACTICE
from fields_new import NEW, nofield
from learn import sample, train
sys.stdout.reconfigure(line_buffering=True); t0 = time.time()


def take(f, r, want):
    """problems whose best price is at least 1.2 and whose result is not nearly always the same"""
    out = []
    while len(out) < want:
        W, F = f(r); W = np.asarray(W, float); F = np.asarray(F).astype(int); u = F[W > 0]
        if len(u) < 4 or np.bincount(u).max() / len(u) >= .97: continue
        A = Asked(W, F)
        if A.V[-1] >= 1.2: out.append(A)
    return out


def data(f, r, want): return [sample(A, r) for A in take(f, r, want)]


def main(problems, per, steps):
    far = [d for k, f in enumerate(PRACTICE.values()) for d in data(f, np.random.default_rng(1000 + k), per)]
    none = data(nofield, np.random.default_rng(2000), 7 * per); r = np.random.default_rng(3000)
    mixed = []
    for X, ok, L in far:                                       # control: losses dealt out by lot among the open questions of each state
        L = L.copy()
        for i in range(len(L)): j = np.where(ok[i])[0]; L[i, j] = L[i, r.permutation(j)]
        mixed.append((X, ok, L))
    nets = {"far fields": train(far, 1, steps), "no field": train(none, 1, steps), "dealt by lot": train(mixed, 1, steps)}; print(f"trained {time.time() - t0:.0f} s")
    cols = ["lot", "decides", "tells", "sum", "sum30", "list", "far fields", "no field", "dealt by lot", "own field"]; res = {}
    print("extra price in % of the best way\nfield       best | " + " | ".join(f"{c:>12}" for c in cols))
    for k, (name, f) in enumerate(NEW.items()):
        own = train(data(f, np.random.default_rng(4000 + k), 7 * per), 1, steps); r = np.random.default_rng(5000 + k); Z = []
        for num, A in enumerate(take(f, np.random.default_rng(6000 + k), problems)):
            T = A.traits(); s = T["infl"] + T["gain"]; g = gain_sampled(A, 30, r) if num < 20 else None      # slow: 20 problems for each field
            v = [A.lot(), A.follow(T["infl"]), A.follow(T["gain"]), A.follow(s), A.follow(g) if g is not None else np.nan, A.list_(s[-1])] + [A.follow(n(A)) for n in nets.values()] + [A.follow(own(A))]
            Z.append([A.V[-1]] + v)
        Z = np.array(Z); res[name] = Z.tolist(); m = 100 * np.nanmean(Z[:, 1:] / Z[:, :1] - 1, 0)
        print(f"{name:11} {Z[:, 0].mean():.2f} | " + " | ".join(f"{x:12.2f}" for x in m) + f"   {time.time() - t0:.0f} s")
    return cols, res


def gain_sampled(A, K, r):
    """the sum measured from K worlds drawn by lot in each state: share of worlds in which the question decides + uncertainty taken away in the sample"""
    n = A.n; out = np.zeros(A.op.shape); L = A.F.max() + 1; x = np.arange(1 << n); dig = (x[:, None] >> np.arange(n)) & 1
    from world import grid
    d, op, lev, leaf = grid(n); flip = np.stack([(A.F != A.F[x ^ (1 << i)]) & (A.W[x ^ (1 << i)] > 0) for i in range(n)], 1)
    for s in np.where(A.live)[0]:
        W = A.W * ((d[s] == 2) | (d[s] == dig)).all(1); y = r.choice(1 << n, K, p=W / W.sum()); c = np.bincount(A.F[y], minlength=L)
        h = lambda c: -np.sum([v * np.log2(v / c.sum()) for v in c if v]) / K
        for q in np.where(A.ok[s])[0]:
            z = dig[y, q] == 1; a = np.bincount(A.F[y][z], minlength=L); out[s, q] = flip[y, q].mean() + h(c) - h(a) - h(c - a)
    return out + 1e-6 * r.random(out.shape)


def verdict(cols, res):
    C = {c: i + 1 for i, c in enumerate(cols)}; ex = {f: 100 * np.nanmean(np.array(Z)[:, 1:] / np.array(Z)[:, :1] - 1, 0) for f, Z in res.items()}
    e = lambda f, c: ex[f][C[c] - 1]; F = list(res)
    got = {f: 1 - e(f, "sum") / e(f, "lot") for f in F}; best = {f: min(e(f, c) for c in ("decides", "tells", "sum")) for f in F}
    mean = lambda c: np.mean([e(f, c) for f in F]); b = np.mean(list(best.values()))
    print("\nmean over fields:", {c: round(float(mean(c)), 2) for c in cols}, "| best simple measure of each field, seen afterwards:", round(float(b), 2))
    print("C1 share of the avoidable got by the sum:", {f: round(float(v), 2) for f, v in got.items()}); k = sum(v >= .8 for v in got.values()); print("   at least .80 in", k, "of 10 ->", "HOLDS" if k >= 8 else "FAILS")
    w = sum(e(f, "far fields") < best[f] for f in F); q = mean("far fields") / b; print(f"C2 far-fields network below the best simple measure in {w} of 10; mean ratio {q:.2f} ->", "HOLDS" if w >= 8 and q <= 2 / 3 else "FAILS")
    s = (b - mean("far fields")) / (b - mean("own field")); print(f"C3 share of the own-field gain reached from far fields: {s:.2f} ->", "HOLDS" if s >= .75 else "FAILS")
    o = (b - mean("no field")) / (b - mean("far fields")); print(f"C4 share of the far-fields gain reached from no field at all: {o:.2f} ->", "general law of asking" if o >= .75 else "fields share something that rules by lot lack" if o <= .25 else "both")
    print(f"control, dealt by lot: {mean('dealt by lot'):.2f} against by lot {mean('lot'):.2f}")


if __name__ == "__main__":
    cols, res = main(100, 80, 3000); json.dump(dict(cols=cols, res=res), open("../../results/NEXTQ/test.json", "w")); verdict(cols, res); print(f"{time.time() - t0:.0f} s")
