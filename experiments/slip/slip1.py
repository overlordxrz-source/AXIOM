"""SLIP1: at the first wrong digit of a sum, was the right digit still inside the model, beyond what its output shows?  research/preregistrations/SLIP1.md
/usr/bin/python3 slip1.py pilot OUT | write OUT DIGITS N | states OUT NPZ       (mlx, local 3B model)
python3 slip1.py read NPZ | fake                                               (sklearn; fake: made-up data with a known answer)"""
import json, os, random, re, sys, time
H = os.path.dirname(os.path.abspath(__file__)); STEPS = (8, 15, 22, 29, 36, 40, 43)
def problem(seed, digits, steps=6):
    r = random.Random(seed); lo, hi = 10 ** (digits - 1), 10 ** digits - 1; a = r.randint(lo, hi); out = [a]; ops = []
    for _ in range(steps):
        while True:
            b = r.randint(lo, hi); s = r.choice("+-"); c = a + b if s == "+" else a - b
            if lo <= c <= 9 * hi: break
        ops.append((s, b)); a = c
    return out[0], ops
def prompt(a, ops):
    return (f"Start with {a}. Then do these steps in order: " + ", ".join(f"{'add' if s == '+' else 'subtract'} {b}" for s, b in ops) +
            ". Write one line per step and nothing else, each line exactly in the form 12 + 34 = 46 or 46 - 12 = 34, always beginning with the result of the line before.")
LINE = re.compile(r"^\s*(\d+) ([+-]) (\d+) = (\d+)\s*$")
def slip(a, ops, text):
    """-> (state, line number, place of the first wrong digit or None, true result). Wrong only counts against the numbers written in the same line"""
    prev = a
    for k, ((s, b), l) in enumerate(zip(ops, text.split("\n"))):
        m = LINE.match(l)
        if not m or int(m[1]) != prev or m[2] != s or int(m[3]) != b: return "form or copy", k, None, None
        c = prev + b if s == "+" else prev - b; w = m[4]; t = str(c)
        if w != t:
            if len(w) != len(t): return "length", k, None, t
            return "slip", k, next(i for i in range(len(t)) if t[i] != w[i]), t
        prev = c
    return "right", len(ops), None, None
def write(out, digits, n, first=0):
    sys.path.insert(0, os.path.join(H, "..", "solver")); import gen, room
    room.rest(start=True); m, tok = gen.load(); have = {json.loads(l)["seed"] for l in open(out)} if os.path.exists(out) else set()
    with open(out, "a") as f:
        for seed in range(first, first + n):
            if (digits, seed) in have or seed in have: continue
            room.rest(); a, ops = problem(seed * 100 + digits, digits); (text, k, end), = gen.ask(m, tok, gen.chat(prompt(a, ops), False), 1, 400, 0, temp=0)
            f.write(json.dumps(dict(seed=seed, digits=digits, a=a, ops=ops, text=text.strip("\n"), tokens=k, end=end)) + "\n"); f.flush()
def states(src, npz):
    import numpy as np; sys.path[:0] = [os.path.join(H, "..", "solver"), os.path.join(H, "..", "inner")]; import gen, nb, mlx.core as mx
    m, tok, c = nb.load(); mx.set_cache_limit(10 ** 9); D = [tok.encode(str(d), add_special_tokens=False) for d in range(10)]; assert all(e.tokens == ['\u2581', str(d)] for d, e in enumerate(D)); D = [e.ids[1] for e in D]
    X, Z, seen, y, w, g, isslip, off = [], [], [], [], [], [], [], 0
    for l in open(src):
        t = json.loads(l); a, ops = t["a"], t["ops"]; st, k, p, true = slip(a, ops, t["text"])
        r = random.Random(t["seed"]); lines = t["text"].split("\n"); rows = []
        for j in range(min(k + (st == "slip"), len(ops))):
            q = LINE.match(lines[j]); res = q[4]; base = len("\n".join(lines[:j])) + (j > 0) + lines[j].rindex(res)
            for i in range(len(res)):
                bad = st == "slip" and j == k
                if bad and i > p: break
                rows.append((bad and i == p, base + i, q, i, int(true[i]) if bad else int(res[i]), int(res[i])))
        rows = [x for x in rows if x[0]] + r.sample([x for x in rows if not x[0]], min(6, sum(not x[0] for x in rows)))
        if not rows: continue
        pre = gen.chat(prompt(a, ops), False); P = tok.encode(pre, add_special_tokens=False).ids; E = tok.encode(pre + t["text"], add_special_tokens=False); ids = E.ids; assert ids[:len(P)] == P      # in one piece: encoding the text alone puts a word sign before its first digit that the model never wrote
        mx.clear_cache(); S, h = nb.states(m, ids, 2, True); z = m.lm_head(h)[0].astype(mx.float32)
        for bad, at, q, i, truth, wrote in rows:
            pos = next(n for n, (s, e) in enumerate(E.offsets) if n >= len(P) and s <= len(pre) + at < e); assert ids[pos] == D[wrote], (E.tokens[pos], wrote); n = pos - 1
            zz = np.array(z[n][mx.array(D)]); off += int(zz.argmax() != wrote)
            X.append(np.stack([np.array(S[s][0, n].astype(mx.float32)) for s in STEPS]).astype(np.float16)); Z.append(zz)
            L = len(q[4]); A, B = q[1].rjust(L + 1, "0")[-L - 1:], q[3].rjust(L + 1, "0")[-L - 1:]; A, B = A + "0", B + "0"
            seen.append([int(q[2] == "-")] + [int(A[i + 1 + u]) for u in (0, 1)] + [int(B[i + 1 + u]) for u in (0, 1)] + [i, L]); y.append(truth); w.append(wrote); g.append(t["seed"]); isslip.append(bad)
    np.savez(npz, X=np.stack(X), Z=np.stack(Z), seen=np.array(seen), y=np.array(y), w=np.array(w), g=np.array(g), slip=np.array(isslip)); print("rows", len(y), "slips", sum(isslip), "| written digit was not the likeliest of the ten:", off)
def read(X, Z, seen, y, w, g, slip, say=print):
    import numpy as np, warnings; from sklearn.linear_model import LogisticRegression; from sklearn.decomposition import PCA; warnings.filterwarnings("ignore")
    one = lambda v, k: np.eye(k)[np.asarray(v)]; W = one(w, 10); Zc = Z - Z.max(1, keepdims=True)
    base = np.concatenate([one(seen[:, 0], 2)] + [one(seen[:, j], 10) for j in range(1, 5)] + [one(np.minimum(seen[:, 5], 9), 10), W], 1)
    V = {"seen": [base], "output": [np.concatenate([Zc / 5, W], 1)], "inside": [X[:, s].astype(np.float32) for s in range(X.shape[1])]}
    G = np.unique(g); np.random.RandomState(1).shuffle(G); fold = {k: i % 5 for i, k in enumerate(G)}; F = np.array([fold[k] for k in g]); hit = {k: np.zeros(len(y)) for k in V}; pick = []
    def fit(A, tr, te, C, yy):
        if A.shape[1] > 300: mu, sd = A[tr].mean(0), A[tr].std(0) + 1e-3; P = PCA(150, random_state=0).fit((A[tr] - mu) / sd); a, b = P.transform((A[tr] - mu) / sd), P.transform((A[te] - mu) / sd); k = a.std(0) + 1e-6; a, b = np.c_[a / k, W[tr]], np.c_[b / k, W[te]]
        else: a, b = A[tr], A[te]
        sw = np.where(slip[tr], (~slip[tr]).sum() / max(1, slip[tr].sum()), 1.0); c = LogisticRegression(C=C, max_iter=400).fit(a, yy[tr], sample_weight=sw); p = np.full((len(b), 10), -99.0); p[:, c.classes_] = c.predict_log_proba(b); p[np.arange(len(b)), w[te]] = -1e9; return p.argmax(1)
    def run(yy, names):
        for f in range(5):
            tr, te = np.where(F != f)[0], np.where((F == f) & slip)[0]; inn = np.where((F != f) & (F != (f + 1) % 5))[0]; va = np.where((F == (f + 1) % 5) & slip)[0]
            for n in names:
                best = max(((fit(A, inn, va, C, yy) == yy[va]).mean(), -i, C) for i, A in enumerate(V[n]) for C in (.003, .03, .3)); hit[n][te] = fit(V[n][-best[1]], tr, te, best[2], yy) == yy[te]
                if n == "inside": pick.append(-best[1])
    run(y, V); s = slip; say("slips", int(s.sum()), "| guessing among nine digits .111"); say({k: round(float(v[s].mean()), 3) for k, v in hit.items()}, "| step picked in each fifth:", [STEPS[p] for p in pick] if X.shape[1] == len(STEPS) else pick)
    o = np.argsort(-Z, 1); say("place of the right digit in the output's own order at the slip:", {k + 1: round(float((o[s, k] == y[s]).mean()), 3) for k in range(5)})
    riv = max(("seen", "output"), key=lambda k: hit[k][s].mean()); d = hit["inside"][s] - hit[riv][s]; se = d.std() / np.sqrt(len(d)); say(f"inside minus {riv}: {d.mean():+.3f} [{d.mean()-1.96*se:+.3f}, {d.mean()+1.96*se:+.3f}]")
    keep = {k: v.copy() for k, v in hit.items()}; r = np.random.RandomState(2); yy = y.copy(); q = np.where(s)[0]; yy[q] = [r.choice([d for d in range(10) if d != w[i]]) for i in q]; run(yy, ["inside"]); say("control, right digits of the slips dealt at random:", round(float((hit["inside"][s]).mean()), 3), "(must be near .111)")
    return keep, d
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pilot":
        for d in (3, 4, 5, 6, 7): write(sys.argv[2], d, 100 if False else 12, first=900000 + 1000 * d)
        T = [json.loads(l) for l in open(sys.argv[2])]
        for d in (3, 4, 5, 6, 7): print(d, "digits:", {k: sum(slip(t["a"], t["ops"], t["text"])[0] == k for t in T if t["digits"] == d) for k in ("right", "slip", "length", "form or copy")}, flush=True)
    elif c == "write": write(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif c == "states": states(sys.argv[2], sys.argv[3])
    elif c == "read": import numpy as np; read(**dict(np.load(sys.argv[2])))
    elif c == "fake":
        import numpy as np
        for hidden in (0, 1):
            r = np.random.RandomState(5); n = 2600; g = np.repeat(np.arange(n // 4), 4); y = r.randint(0, 10, n); s = np.arange(n) % 4 == 0; w = np.where(s, (y + r.choice([1, 9, 2, 5], n)) % 10, y)
            Z = r.randn(n, 10); Z[np.arange(n), w] += 6; Z[np.arange(n), y] += np.where(r.rand(n) < .4, 3, 0); M = r.randn(10, 400); X = np.stack([r.randn(n, 400) * 1.5 + M[w] + (hidden * M[y] if k == 1 else 0) for k in range(3)], 1).astype(np.float16)
            seen = np.c_[r.randint(0, 2, n), r.randint(0, 10, (n, 4)), r.randint(0, 5, n), np.full(n, 5)]; print("--- right digit inside:", bool(hidden)); read(X, Z, seen, y, w, g, s)
