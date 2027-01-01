"""Full cost when everything is known beforehand (thinking free) but connections only count once the drawers of the bill have seen them.
greedy: told all true connections, take the law with most newly known per price; then the same terms are run through sort_free, the unchanged bill. An achievable cost, not a proven minimum.
low: proven lower limit for that bill: if all true laws without z together know < 95%, at least one term with z must be worked out to the end (m**3).
floor.py first last"""
from common import *; import heapq, time
MS = set(MAIN.tolist())
def work(w, t): return max(0, 0)
def one(a):
    s, budget = a; w = Mended(s); t0 = time.time(); log = []
    S = bill_m(w, S3, note=lambda t,g,c: log.append((t,g,c))); slaws = list(w.laws)
    good = {x for l in slaws for x in l}; good |= {int(NAMES[j,t]) for t in good for j in range(6)}; keep = [t for t,g,c in log if t in good]; rest = [t for t,g,c in log if t not in good]
    H_ = bill_m(w, keep + rest + list(MAIN))
    full = np.where(HASZ, w.N, w.M); stat = np.zeros(T)
    for t in range(3, T): stat[t] = len(parts_(t))*full[t]
    tomain = {}                                            # any term -> (MAIN term, naming)
    for t in MAIN:
        for j in range(6): tomain.setdefault(int(NAMES[j,t]), int(t))
    # cheapest member of each true class
    cheap = {}
    for u in np.argsort(stat, kind='stable'):
        if int(u) in tomain: cheap.setdefault(int(w.true[u]), int(u))
    cand = []
    for t in MAIN:
        t = int(t)
        u = cheap[int(w.true[t])]
        if u != t: cand.append((u, t))
        for j in range(1, 6):
            f = int(NAMES[j,t])
            if f != t and w.true[f] == w.true[t]: cand.append((f, t))
    sset = {tomain.get(int(x), -1) for l in slaws for x in l}
    cand = list(dict.fromkeys((a,b) for a,b in cand if SIZE[b] <= 2 or b in sset or not HASZ[b])) + [l for l in slaws if int(l[0]) in tomain and int(l[1]) in tomain]
    # all laws without z
    w.reset(); nz = [(u,t) for t in range(T) if not HASZ[t] for u in [int(np.flatnonzero((w.true == w.true[t]) & ~HASZ)[0])] if u != t]
    low = w.M*0
    w.cls = close(w.cls, np.concatenate([instances(u,t) for u,t in nz], 1) if nz else np.zeros((2,0),int)); nzk = w.known(); low = w.N if nzk < .95 else 0
    w.reset(); classes = T
    def price(a, b):
        d = w.depth.copy(); x = w.bill
        for q in {tomain[int(a)], tomain[int(b)]}: w.compute(q, int(full[q]))
        c = w.bill - x + 1; w.depth = d; w.bill = x; return c
    def val(a, b):
        if w.cls[a] == w.cls[b]: return 0.
        return (classes - len(np.unique(close(w.cls, instances(a,b))))) / price(a,b)
    # optimistic first bound: cheap gain estimate unavailable, so every candidate is valued once within the time budget, cheap ones first
    cand.sort(key=lambda p: price(*p)); H = []
    for p in cand:
        if time.time()-t0 > budget and H: break
        H.append((-val(*p), 0, p))
    nval = len(H); heapq.heapify(H); n = 0; order = []
    while H and w.known() < .95:
        v,k,p = heapq.heappop(H)
        if v == 0: continue
        if k == n:
            for q in (tomain[int(p[0])], tomain[int(p[1])]):
                w.compute(q, int(full[q]))
                if q not in order: order.append(q)
            w.cls = close(w.cls, instances(*p)); classes = len(np.unique(w.cls)); n += 1
        else: heapq.heappush(H, (-val(*p), n, p))
    G = bill_m(w, order + keep + rest + list(MAIN)); assert (w.true[w.cls] == w.true).all()
    return S, H_, G, min(G, H_), low, nzk < .95, n, nval, len(cand), 3*w.M, time.time()-t0
if __name__ == '__main__':
    a, b = map(int, sys.argv[1:3]); bud = float(sys.argv[3]); assert 0 <= a < b <= 120
    with Pool(3) as P: B = np.array(P.map(one, [(s, bud) for s in range(a, b)], 1), float)
    np.save(f'floor_{a}_{b}.npy', B); s = B.sum(0)
    print(f'worlds {a}-{b-1}: of S: hindsight {s[1]/s[0]:.3f}, told greedy {s[2]/s[0]:.3f}, better of both {s[3]/s[0]:.3f}, lower limit {s[4]/s[0]:.3f} (needs z in {int(s[5])}), reading {s[9]/s[0]:.4f}; laws {s[6]/len(B):.0f}, valued {s[7]:.0f} of {s[8]:.0f}; longest world {B[:,10].max():.0f} s')
