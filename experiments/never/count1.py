"""Count 1 (exploratory, 23 December 2026): the same for a random sample of five-state machines, in stages, so that dear checks see only what is still open. No learner."""
import sys, os, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
n, walks, seed, OUT = int(sys.argv[1]), int(float(sys.argv[2])), int(sys.argv[3]), sys.argv[4]; os.makedirs(OUT, exist_ok=True); t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True)
keep, nprob, stat = [], 0, collections.Counter()
for part in range(max(1, walks // 200000)):
    m, k, w = N.sample(n, 600, seed * 1000 + part, min(walks, 200000)); m = m[k == 0]; nprob += len(m); r, c = N.loops(m, 600); stat.update(r.tolist()); m = m[r == 0]; r, c = N.loops(m, 10000); stat.update({f'late {a}': int((r == a).sum()) for a in (-1, 1, 2, 3)}); m = m[r == 0]
    if len(m): keep.append(np.unique(m, axis=0))
H = np.unique(np.concatenate(keep), axis=0); say(f'{n} states: {walks} walks, problems {nprob}, loops', dict(stat)); say('left over, different machines', len(H), f'= 1 in {nprob / max(len(H), 1):.0f} problems')
first = np.full(len(H), -1); lab = []; open_ = np.arange(len(H))
def stage(name, d, tag):
    global open_
    for sd in (0, 1):
        if not len(open_): return
        ok, mv = N.check(H[open_], d, sd); hit = ok.any(1); first[open_[hit]] = len(lab); lab.append((name, sd)); open_ = open_[~hit]
    say(f'after {name}: open {len(open_)}')
stage('1 class (other side exact)', N.automata(1), 0)
for k in (1, 2, 3, 4): stage(f'last {k} symbols', N.suffix(k)[None], 0)
for k in (2, 3, 4): stage(f'all automata with {k} classes', N.automata(k), 0)
np.savez_compressed(f'{OUT}/count1_{n}.npz', m=H, first=first, nprob=nprob, open=open_); say('open = 1 in', f'{nprob / max(len(open_), 1):.0f}', 'problems'); print([N.text(x) for x in H[open_][:12]])
