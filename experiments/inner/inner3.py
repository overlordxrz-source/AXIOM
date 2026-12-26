"""INNER3: number of tries until the first true far relative, laws never used, step 29 fixed. research/preregistrations/INNER3.md
batches OUT (writes 13-name calls from results/INNER3/merged.json) | states OUT (/usr/bin/python3) | score OUT OLD (OLD: folder with i2_plain.npy) | fake SEED LEAD OLD"""
import json, os, random, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", "..", "results", ""); sys.path[:0] = [H, os.path.join(H, "..", "known"), os.path.join(H, "..", "layer")]
import inner2 as I
KEEP, STEP = I.KEEP, 29
RUN = os.environ.get("RUN", "INNER3"); ONLYNEW = os.environ.get("ONLYNEW") == "1"      # INNER4 = RUN=INNER4 ONLYNEW=1: the same reading, candidates only from texts of the same run
def situations():
    """merged.json: {"laws": [{"id","rule","stated": true/false,"near": [numbers of known rules],"situations": [{"id","field","name"}]}]}; union.json: every situation kept by either merger; texts and states stand in its order"""
    M = json.load(open(R + RUN + "/" + os.environ.get("MERGED", "merged.json")))["laws"]; U = [x["id"] for x in json.load(open(R + RUN + "/union.json"))]; return [dict(law=k, field=s["field"], name=s["name"], at=U.index(s["id"])) for k, l in enumerate(M) for s in l["situations"]], M
def batches(out):
    X = json.load(open(R + RUN + "/union.json")); r = random.Random(20261227); n = -(-len(X) // 13); together = {}
    for f in ("merged.json", "merged_second.json"):       # situations joined by either merger must not meet in one call
        for l in json.load(open(R + RUN + "/" + f))["laws"]:
            for s in l["situations"]: together.setdefault(s["id"], set()).update(q["id"] for q in l["situations"])
    head = json.loads(open(R + "LAYER1/write.js").read().split("const P = ", 1)[1].split("\nconst out", 1)[0])[0]["prompt"].split("\n\n1. ")[0]
    while True:      # deal the situations so that no call holds two of one law
        b = [[] for _ in range(n)]; o = list(range(len(X))); r.shuffle(o); o.sort(key=lambda i: -len(together[X[i]["id"]])); ok = True
        for i in o:
            c = [q for q in b if len(q) < 13 and not any(X[j]["id"] in together[X[i]["id"]] for j in q)]
            if not c: ok = False; break
            m = min(map(len, c)); r.choice([q for q in c if len(q) == m]).append(i)
        if ok: break
    P = []
    for k, q in enumerate(b): r.shuffle(q); P.append(dict(id=f"v_{k+1}", ids=q, prompt=head.replace("13 situations", f"{len(q)} situations") + "\n\n" + "\n".join(f"{a+1}. [{X[i]['field']}] {X[i]['name']}" for a, i in enumerate(q))))
    json.dump(P, open(out, "w"), ensure_ascii=False); print(len(X), "situations", n, "calls"); print(P[0]["prompt"])
def states(out):
    import numpy as np; from nb import load
    m, t, c = load(); T = json.load(open(R + RUN + "/texts.json")); ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids for s in T]; A = np.zeros((len(T), len(KEEP), c["hidden_size"]), np.float32); o = sorted(range(len(T)), key=lambda i: len(ids[i]))
    for i in range(0, len(o), 8): g = o[i:i + 8]; A[g] = I.batch(m, [ids[j] for j in g], KEEP)
    assert np.isfinite(A).all() and (abs(A).sum((1, 2)) > 0).all(); np.save(out + "/i3_plain.npy", A); print(A.shape)
def score(new, oldf, fake=None):
    import numpy as np; from match1 import stems; from layer1 import flip; from sklearn.feature_extraction.text import TfidfVectorizer
    S, law0, f0, _, _ = I.material(); L1 = json.load(open(R + "LAYER1/plan.json")); O = [L1["situations"][i] for i in S]; T0 = [json.load(open(R + "LAYER1/texts.json"))[i] for i in S]; P0 = np.load(oldf + "/i2_plain.npy", mmap_mode="r")[S].astype(float)
    if fake is None: X, M = situations(); at = [x["at"] for x in X]; T1 = json.load(open(R + RUN + "/texts.json")); P1 = np.load(new + "/i3_plain.npy").astype(float); assert len(T1) == len(P1); T1 = [T1[i] for i in at]; P1 = P1[at]
    else:            # made-up laws: each a made-up direction of strength LEAD at step 29 only, texts drawn from old ones
        r = np.random.default_rng(int(fake[0])); fs = sorted({x["field"] for x in O}); X = [dict(law=k, field=fs[j], name=f"q{k}x{j}zz" + "abcdefghijklm"[j] * 4) for k in range(30) for j in r.choice(len(fs), 5, replace=False)]; M = [dict(near=[], stated=bool(k % 2)) for k in range(30)]; pick = r.integers(0, len(S), len(X)); P1 = P0[pick] + r.normal(size=(len(X),) + P0.shape[1:]) * P0.std(0); T1 = [T0[(i * 7) % len(S)] for i in pick]; z = r.normal(size=(30, P0.shape[2])); P1[:, KEEP.index(STEP)] += float(fake[1]) * z[[x["law"] for x in X]] * P0.std(0)[KEEP.index(STEP)]; P1 += float(fake[2]) * r.normal(size=P0.shape[1:]) * P0.std(0) if len(fake) > 2 else 0      # third figure: a mark common to all new texts
    n, m = len(X), len(S); law = np.array([x["law"] for x in X]); fld = np.array([x["field"] for x in X] + [x["field"] for x in O]); N = [set(stems(x["name"])) for x in X]
    order = known_order(); near = np.zeros((n, m), bool)
    for a in range(n): near[a] = np.isin(law0, [order[k - 1] for k in M[law[a]]["near"]])
    other = fld[:n, None] != fld[None]; same = np.zeros((n, n + m), bool); same[:, :n] = law[:, None] == law[None]; stem = np.zeros((n, n + m), bool); stem[:, :n] = [[bool(a & b) for b in N] for a in N]
    right = same & other & ~stem; pool = other & (~same | right); pool[:, n:] &= ~near; pool[:, n:] &= not ONLYNEW; q = np.where(right.any(1))[0]; laws = np.unique(law[q]); g = np.random.default_rng(1); blind = np.array([(pool[i].sum() + 1) / (right[i].sum() + 1) for i in q])
    def sim(k): a, b = P0[:, k].mean(0), P0[:, k].std(0) + 1e-6; Z = (np.concatenate([P1[:, k], P0[:, k]]) - a) / b; Z /= np.linalg.norm(Z, axis=1, keepdims=True); return Z[:n] @ Z.T
    def place(M_, right=right, pool=pool, q=q): M_ = M_ + g.random(M_.shape) * 1e-9; return np.array([1 + int((M_[i][pool[i]] > M_[i][right[i]].max()).sum()) for i in q], float)
    per = lambda x, l=None: np.array([x[law[q] == v].mean() for v in (laws if l is None else l)])
    V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit_transform(T1 + T0); W = (V[:n] @ V.T).toarray(); C = {k: sim(i) for i, k in enumerate(KEEP)}; rk = lambda A: np.argsort(np.argsort(A, 1), 1).astype(float)
    H = {"shared words": place(W), **{f"step {k}": place(C[k]) for k in KEEP}, "words and step 29, places added": place(rk(W) + rk(C[STEP]))}
    if fake is None and os.path.exists(new + "/mac.json"): v = np.array(json.load(open(new + "/mac.json"))); v = np.concatenate([v[at], v[-m:]]); a, b = v[n:].mean(0), v[n:].std(0) + 1e-6; Z = (v - a) / b; Z /= np.linalg.norm(Z, axis=1, keepdims=True); H["macOS sentence vectors"] = place(Z[:n] @ Z.T)
    dealt = []
    for _ in range(200):
        l = law.copy()
        for w in np.unique(fld[:n]): k = np.where(fld[:n] == w)[0]; l[k] = l[g.permutation(k)]
        s = np.zeros_like(same); s[:, :n] = l[:, None] == l[None]; rr = s & other; pp = other & (~s | rr); pp[:, n:] &= ~near; pp[:, n:] &= not ONLYNEW; qq = np.where(rr.any(1))[0]; dealt.append((place(C[STEP], rr, pp, qq) / np.array([(pp[i].sum() + 1) / (rr[i].sum() + 1) for i in qq])).mean())
    print(f"new situations {n} | questions {len(q)} | laws {len(laws)} | candidates {pool[q].sum(1).min()} to {pool[q].sum(1).max()} | control: laws dealt anew need {np.mean(dealt):.2f} of the blind tries (limit .80)")
    print(f"{'blind order (exact)':34s} mean tries {per(blind).mean():6.1f}")
    for k, x in H.items(): print(f"{k:34s} mean tries {per(x).mean():6.1f}  geometric {np.exp(per(np.log(x)).mean()):6.1f}  half of the questions within {np.median(x):4.0f}  over 100: {(x > 100).mean():.2f}")
    a = per(np.log(H["step 29"]))
    for t, k in (("(1) DECIDES: step 29 against shared words", "shared words"), ("(2) step 29 against word vectors", "step 0")): d = per(np.log(H[k])) - a; se = d.std(ddof=1) / len(d) ** .5; p = flip(d); print(f"{t:44s} tries divided by {np.exp(d.mean()):.2f} (95% {np.exp(d.mean() - 1.96 * se):.2f} to {np.exp(d.mean() + 1.96 * se):.2f}), laws {(d > 0).sum()} to {(d < 0).sum()}, p {p:.5f} -> {'YES' if p <= .05 else 'not shown'}")
    s = per(H["step 29"]).mean() / per(blind).mean(); print(f"(3) step 29 needs {s:.2f} of the blind tries -> {'YES' if s <= 1 / 3 else 'no'}"); print("VOID" if len(laws) < 20 or np.mean(dealt) < .8 else "not void")
    for t, l in (("widely stated", [v for v in laws if M[v]["stated"]]), ("not", [v for v in laws if not M[v]["stated"]])):
        if l: print(f"beside, link {t}: {len(l)} laws, blind {per(blind, l).mean():.0f}, words {per(H['shared words'], l).mean():.0f}, step 29 {per(H['step 29'], l).mean():.0f}")
def known_order():
    """number in known_rules.txt -> number of the law in LAYER1's plan"""
    import re; t = open(R + "LAYER1/laws_for_sorting.txt").read(); return [int(x) for x in re.findall(r"^L(\d+)$", t, re.M)]
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "score": score(a[1], a[2])
    elif a[0] == "fake": score(None, a[-1], a[1:-1])      # fake SEED LEAD [MARK] OLD
    else: {"batches": batches, "states": states}[a[0]](*a[1:])
