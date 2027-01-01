"""THINKPRICE, the one run: seeds 43000-43119. test.py run|read"""
import sys; A = (sys.argv + [""])[1]; sys.argv = sys.argv[:1] + ["0", "0", "0"]
import rehearse as q; from think import *; FILE = ROOT / "results/THINKPRICE/test.jsonl"; q.EXTRA = (48, None); import think; think.HS = (3,)
def both(s): a = q.one(s); b = think.one(s); assert a["S"] == b["S"]; a["all"] = [b[3][0], min(b[3][3], b[3][4])]; return a
if __name__ == "__main__":
    if A == "run":
        assert not FILE.exists(), "used already"
        with Pool(4) as P, open(FILE, "w") as f:
            for d in P.imap(both, range(43000, 43120), 1): f.write(json.dumps(d) + "\n"); f.flush()
    L = [json.loads(x) for x in open(FILE)]; assert len(L) == 120; S = np.array([d["S"] for d in L]); t = np.array([d["tables"] for d in L]); g = lambda k, j: np.array([d[k][j] for d in L], float); r = np.random.default_rng(0).integers(0, 120, (10000, 120)); assert np.isfinite(S).all()
    def total(k, p): c = t + p * g(k, 0) + g(k, 1); x = c[r].sum(1) / S[r].sum(1); return c.sum() / S.sum(), np.quantile(x, .025), np.quantile(x, .975)
    def even(k): a = lambda i: (S[i].sum(-1) - t[i].sum(-1) - g(k, 1)[i].sum(-1)) / g(k, 0)[i].sum(-1); x = a(r); return a(np.arange(120)), np.quantile(x, .025), np.quantile(x, .975)
    for k, n in (("None", "rehearsal, full"), ("48", "rehearsal, M + 48 assignments"), ("all", "think everything, 3 families")):
        print(f"{n:<32}" + " ".join(f"p={p}: {total(k, p)[0]:.3f} [{total(k, p)[1]:.3f}, {total(k, p)[2]:.3f}]" for p in (0, .1, .25, .5, 1)) + " | breaks even at p = {:.3f} [{:.3f}, {:.3f}]".format(*even(k)))
    a, b, c = total("None", .1), total("None", .25), total("all", .1)
    print("R1", "holds" if a[0] <= .85 and a[2] < .95 else "fails"); print("R2", "holds" if b[2] < 1 else "fails"); print("R3", "holds" if c[1] > 1 else "fails")
