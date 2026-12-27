"""SHELF4: a shelf of strangers' texts (4,000 passages of manuals by lot) with HOLE1's 38 far notes and 8 passages known to hold a rule planted in it.  At which place does the inner step of the local model put the notes of a story's own kind, against shared words, and against notes of other kinds (which are written in the same style)?
/usr/bin/python3 long.py states | python3 long.py rank [fake]"""
import json, os, re, sys, time, random, subprocess; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H] + [os.path.join(H, "..", d) for d in ("hole", "inner", "known")]; import numpy as np; import shelf3 as x, hole1 as h
STEPS = (0, 8, 15, 29); F = x.S + "long_states.npy"; R4 = os.path.join(H, "..", "..", "results", "SHELF4", ""); os.makedirs(R4, exist_ok=True)
# passages of the manuals that hold a rule of one of the stories, found by me with search words before any inner state was made
KNOWN = [("order", "git-apply.1", "For atomicity, git apply by default fails the whole patch"), ("order", "git-push.1", "Either all refs are updated, or on error"), ("order", "git-fetch.1", "Either all refs are updated, or on error"), ("land", "git-update-index.1", "existing entries that conflict with the entry being added are automatically removed"), ("fund", "curl.1", "for all forthcoming retries it doubles the waiting time"), ("fund", "oqmgr.8", "exponential backoff Mail that cannot"), ("fund", "zmq_setsockopt.3", "The interval grows exponentionally"), ("fund", "oqmgr.8", "The queue manager implements exponential backoff")]
def texts():
    P = json.load(open(x.S + "passages.json")); K = list(h.F); N = json.load(open(x.O + "far.json")); Z = []
    for k, src, w in KNOWN: q = [p for p in P if p["src"].endswith(src) and w in p["text"]]; assert q, w; Z.append((k, q[0]))
    known = {q["text"] for _, q in Z}; lot = random.Random(11).sample([p for p in P if p["text"] not in known], 4000)
    kind = [n["kind"] for n in N] + [k for k, _ in Z] + [None]*len(lot); return K, N, Z, kind, [h.holed(k) for k in K] + [n["text"] for n in N] + [q["text"] for _, q in Z] + [p["text"] for p in lot]
def others():
    q = [l.split(None, 2) for l in subprocess.run(["ps", "-Ao", "pid,pcpu,command"], capture_output=True, text=True).stdout.split("\n")[1:] if l.strip()]
    return sum(float(b.replace(",", ".")) > 70 and int(a) != os.getpid() and not re.search("WindowServer|Roblox|Claude|claude|Virtualization|kernel_task|mds|Google|Safari|backupd|photoanalysisd", c) for a, b, c in q)
def room():
    """waits until fewer than two heavy programs of others have run for half a minute"""
    n = w = 0
    while n < 6: n = n + 1 if others() < 2 else 0; w += n == 0; time.sleep(5)
    return w
def states():
    T = texts()[4]; room(); import inner2 as I; from nb import load; import mlx.core as mx; m, t, c = load(); mx.set_cache_limit(10**9); ids = [[c["bos_token_id"]] + t.encode(s, add_special_tokens=False).ids[:320] for s in T]; o = sorted(range(len(T)), key=lambda i: len(ids[i])); G = []; g = []
    for i in o:
        if g and (len(g) + 1)*len(ids[i]) > 1200: G.append(g); g = []
        g.append(i)
    G.append(g); print(len(T), "texts", sum(map(len, ids)), "tokens", len(G), "batches", time.strftime("%H:%M"), flush=True); A = np.zeros((len(T), len(STEPS), c["hidden_size"]), np.float32); done = x.S + "long_done.txt"; k0 = 0; a = time.time(); wait = 0
    if os.path.exists(done): k0 = int(open(done).read()); A = np.load(F)
    for k in range(k0, len(G)):
        if others() >= 2: b = time.time(); room(); wait += time.time() - b
        A[G[k]] = I.batch(m, [ids[j] for j in G[k]], STEPS)
        if k % 25 == 24: np.save(F, A); open(done, "w").write(str(k + 1)); mx.clear_cache(); print(k + 1, "of", len(G), round(time.time() - a), "s, of these waited for others", round(wait), flush=True)
    assert np.isfinite(A).all() and (np.abs(A).sum((1, 2)) > 0).all(); np.save(F, A); open(done, "w").write(str(len(G))); print("all states kept", A.shape, round(time.time() - a), "s, waited", round(wait))
def rank(fake=None):
    """place of every planted text for the stories of its kind; stories and shelf are centred apart, as fixed in SHELF1 and HOLE1"""
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    K, N, Z, kind, T = texts(); n = len(K); kind = np.array(kind, object); plant = len(N); V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit_transform(T); M = {"words": (V[:n] @ V[n:].T).toarray()}; A = np.load(F).astype(float) if fake is None else np.random.default_rng(int(fake)).normal(size=(len(T), len(STEPS), 50))
    for i, s in enumerate(STEPS):
        a = A[:, i]; sd = a[n:].std(0) + 1e-6; z = np.concatenate([(a[:n] - a[:n].mean(0))/sd, (a[n:] - a[n:].mean(0))/sd]); z /= np.linalg.norm(z, axis=1, keepdims=True); M[f"step {s}"] = z[:n] @ z[n:].T
    lot = np.array([k is None for k in kind]); size = lot.sum(); t = 2.201; f = lambda v: (np.mean(v), t*np.std(v, ddof=1)/len(v)**.5); res = {}
    print("passages by lot", size, "| place = 1 + how many of them lie nearer to the story than the planted text; blind middle", size//2)
    for q, m in M.items():
        pl = lambda i, j: 1 + (m[i, lot] > m[i, j]).sum() + .5*(m[i, lot] == m[i, j]).sum()
        own = {k: [pl(i, j) for j in range(plant) if kind[j] == k] for i, k in enumerate(K)}; oth = {k: [pl(i, j) for j in range(plant) if kind[j] != k] for i, k in enumerate(K)}; L = lambda d: np.array([np.log10(d[k]).mean() for k in K]); res[q] = (L(own), L(oth)); g = f(L(own) - L(oth))
        print(f"{q:8s} own notes: middle place {np.median(sum(own.values(), [])):.0f}, per kind {[int(np.median(own[k])) for k in K]}, among the first 20: {np.mean(np.array(sum(own.values(), [])) <= 20):.2f} | notes of other kinds: middle place {np.median(sum(oth.values(), [])):.0f} | own against other kinds, factor {10**g[0]:.2f} [{10**(g[0]-g[1]):.2f}, {10**(g[0]+g[1]):.2f}] | known passages of the manuals: {[(k, int(pl(K.index(k), plant + e))) for e, (k, _) in enumerate(Z)]}")
    d = f(res["step 29"][0] - res["words"][0]); own29 = res["step 29"][0]
    print(f"step 29 against words, own notes: factor {10**d[0]:.2f} [{10**(d[0]-d[1]):.2f}, {10**(d[0]+d[1]):.2f}] (below 1: nearer to the front)"); g = f(res["step 29"][0] - res["step 29"][1]); front = 10**np.median(own29)
    print("middle kind, step 29:", round(front), "of", size, "->", "FINDS" if front <= 20 and 10**(g[0]+g[1]) < 1 and 10**(d[0]+d[1]) < 1 else "FRONT PART ONLY" if 10**(g[0]+g[1]) < 1 and front <= 200 else "STYLE OR NOTHING" if 10**(g[0]+g[1]) >= 1 else "TOO FAR BACK")
if __name__ == "__main__": dict(states=states, rank=rank)[sys.argv[1]](*sys.argv[2:])
