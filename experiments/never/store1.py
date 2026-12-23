"""Store 1 (exploratory, 23 December 2026): do automata found on some branches prove hard machines on other branches? No learner yet."""
import sys, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
z = np.load(sys.argv[1]); H, br, need, d, r, cost = z['m'], z['branch'], z['need'], z['d'], z['res'], z['cost']; t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True)
u = np.random.default_rng(3).permutation(np.unique(br)); A = set(u[:len(u) // 2].tolist()); tr = np.array([b in A for b in br]); fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8)
def store(mask, lo, hi):   # distinct automata found on the training half, most frequent first
    c = collections.Counter(tuple(fill(d[i], need[i]).tolist()) for i in np.where(mask & (need >= lo) & (need <= hi))[0]); return [k for k, _ in c.most_common()], c
def apply(mach, S):   # ok and moves of every stored automaton on every machine, better side counted as two tries
    ok = np.zeros((len(mach), 2 * len(S)), bool); mv = np.zeros((len(mach), 2 * len(S)), np.int64); by = collections.defaultdict(list)
    for j, a in enumerate(S): by[len(a) // 2].append(j)
    for k, js in by.items():
        D = np.array([S[j] for j in js], np.uint8)
        for sd in (0, 1): o, v = N.check(mach, D, sd); ok[:, [2 * j + sd for j in js]] = o; mv[:, [2 * j + sd for j in js]] = v
    return ok, mv
for lo, hi in ((3, 3), (4, 4), (5, 5), (6, 7)):
    S, c = store(tr, lo, hi); say(f'found on training branches, {lo} to {hi} classes: {sum(c.values())} machines, {len(S)} different automata; most frequent', [v for _, v in c.most_common(8)])
S, c = store(tr, 1, 7); say('all different automata in store', len(S))
for q in (3, 4, 5, 6, 7, 99):
    te = np.where(~tr & (need == q))[0][:600]
    if not len(te): continue
    ok, mv = apply(H[te], S); hit = ok.any(1); order_by_train = None; f = np.where(hit, ok.argmax(1), -1); cm = np.cumsum(mv, 1); share = [round(float(ok[:, :2 * k].any(1).mean()), 3) for k in (1, 3, 10, 30, 100, len(S))]
    say(f'needs {q}: {len(te)} held-out machines, proved by some stored automaton {hit.mean():.2f}; by the first 1/3/10/30/100/all most frequent {share}; moves until proof, median {np.median(cm[np.arange(len(te)), f][hit]) if hit.any() else -1:.0f} (without memory {np.median(cost[te, 0]):.0f})')
