"""1. What the drawers themselves cost if their look-ups are charged (tree: one step per value; one by one: every comparison). 2. What the learned order says at the end of world 20."""
from rules import *
def sortL(w, order, target):
    reps = np.zeros(T, int); RV = np.zeros((T, w.N), np.int8); n = 0; w.seen = set(); have = w.known(); tree = pair = 0; res = None
    for t in order:
        if have >= target: break
        w.bill += 1
        if w.cls[t] in w.seen: continue
        hit = False
        if n:
            x = RV[:n] != w.V[t]; a = x.any(1); d = np.where(a, x.argmax(1) + 1, w.N); w.compute(t, int(d.max())); tree += int(d.max()); pair += int(d.sum())
            for i in np.flatnonzero(d > w.depth[reps[:n]]): w.compute(reps[i], int(d[i]))
            if not a.all(): hit = True; w.learn(reps[np.flatnonzero(~a)[0]], t); w.seen = set(w.cls[reps[:n]].tolist()); have = w.known()
        if hit: continue
        reps[n] = t; RV[n] = w.V[t]; n += 1; w.seen.add(int(w.cls[t]))
    return w.bill, tree, pair, len(w.laws)
def go(seed):
    r = np.random.default_rng(seed); met = set(); out = []; O = {n: order(n) for n in ('old random', 'lex', 'frozen', 'len2 many letters@1') if n != 'lex'}; O['lex'] = range(T)
    for i in range(20):
        w = Made(r, met); row = []
        for o in O.values(): w.reset(); row.append(sortL(w, o, .95))
        out.append(row)
    return list(O), out
def learned(seed):
    r = np.random.default_rng(seed); met = set(); k = Store()
    for i in range(20): w = Made(r, met); k.think = 0; o = k.order(); sort_terms(w, o, .99, k.note); k.past.append(0); k.known += w.known(); k.spent += w.bill
    o = k.order(); return list(dict.fromkeys(KIND[t] for t in o))
if __name__ == '__main__':
    with Pool(6) as P: A = P.map(go, range(100, 106), 1); Q_ = P.map(learned, range(500, 520), 1)
    Z = np.array([a[1] for a in A], float)[:, 10:]; print('practice worlds 11-20')
    for i, n in enumerate(A[0][0]):
        x, y = Z[:, :, i], Z[:, :, 0]; print(f'{n:<22} bill {x[:, :, 0].mean():8.0f} tree look-ups {x[:, :, 1].mean():8.0f} one by one {x[:, :, 2].mean():12.0f} laws {x[:, :, 3].mean():.0f} | geomean to random: as billed {np.exp(np.log(x[..., 0] / y[..., 0]).mean()):.2f}, with tree {np.exp(np.log(x[..., :2].sum(-1) / y[..., :2].sum(-1)).mean()):.2f}, one by one {np.exp(np.log((x[..., 0] + x[..., 2]) / (y[..., 0] + y[..., 2])).mean()):.2f}')
    s2 = [[q for q in o if q[0] == 2] for o in Q_]; s3 = [[q for q in o if q[0] == 3] for o in Q_]
    print('learned order after 20 worlds, 20 lives. All of length <=2 before any of length 3:', sum(max(o.index(q) for q in o if q[0] < 3) < min(o.index(q) for q in o if q[0] == 3) for o in Q_), '; first length-2 kind has three letters:', sum(x[0][-3] == 3 for x in s2), '; first two:', sum(x[0][-3] == 3 and x[1][-3] == 3 for x in s2), '; mean place (0-1) of length-2 kinds by letters', {l: round(np.mean([np.mean([i / (len(x) - 1) for i, q in enumerate(x) if q[-3] == l]) for x in s2]), 2) for l in (1, 2, 3)}, 'length-3 kinds', {l: round(np.mean([np.mean([i / (len(x) - 1) for i, q in enumerate(x) if q[-3] == l]) for x in s3]), 2) for l in (1, 2, 3)})
    from collections import Counter; print('first six kinds, most common:', Counter(x[0] for x in s2).most_common(5)); print(Q_[0][:16])
