"""PROPOSE2, the second learner without the leak. learner2.py gave the net the gain so far as a share of ALL connections of the world (w.known() divides by w.goal, which no rule may see).
Here that one trait is the number of classes merged, divided by a constant (mean goal of the training worlds 31200-31259, same for every world). The net is not trained again. Practice worlds only."""
from learner2 import *
def goal_(s): return Clean(s).goal
def policy3(net, alpha, tier, G, every=60):
    def run(w, r):
        e = Eye2(w); w.known_ = 0.; count = lambda: T - len(np.unique(w.cls)); have = 0
        while True:
            lp, g, c = parts(net, e.look2()); v = lp + alpha * g - c - (50. * TIER if tier == 'queue' else 50. * SIZE[MAIN] if tier == 'size' else 0); seen = np.zeros(T, bool); seen[list(w.seen)] = True; live = np.flatnonzero(~seen[w.cls[MAIN]] & ~e.tried[MAIN])
            if not len(live): return
            k = len(w.laws)
            for i in live[np.argsort(-v[live])][:every]:
                t = int(MAIN[i])
                if w.cls[t] in w.seen: continue
                yield t; hit = len(w.laws) > k; e.tried[t] = True; e.hit[t] = hit
                if hit: now = count(); e.gain[t] = (now - have) / G; have = now; break
    return run
V3 = [(1., None), (.5, None), (1., 'size')]
def judge3(a): s, G = a; w = Mended(s); net = load2(); return [bill_m(w, RM['queue, success x deepest parts'])] + [bill_m(w, policy3(net, *v, G)) for v in V3]
if __name__ == '__main__':
    t0 = time.time()
    with Pool(6) as P: G = float(np.mean(P.map(goal_, range(31200, 31260)))); B = np.array(P.map(judge3, [(s, G) for s in range(120)], 2), float)
    assert np.isfinite(B).all(); np.save(os.path.join(OUT2, 'noleak_practice.npy'), B); print(f'constant {G:.0f}; practice worlds 0-119, no leak'); report(B, V3); print(f'{time.time() - t0:.0f} s')
