"""Count 2 (exploratory, 23 December 2026): whole branches of the five-state machines, drawn at random; how many classes does the smallest proof need, and what does finding it cost without memory? No learner."""
import sys, os, time, numpy as np, collections; sys.path.insert(0, 'experiments/never'); import never as N
n, depth, nb, seed, Kmax, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; os.makedirs(OUT, exist_ok=True); t0 = time.time(); say = lambda *a: print(*a, f'[{time.time() - t0:.0f}s]', flush=True)
nodes = N.nodes_at(n, 600, depth); pick = np.random.default_rng(seed).permutation(len(nodes))[:nb]; keep, br, tot, stop, stat, longest = [], [], 0, 0, collections.Counter(), 0
for i, j in enumerate(pick):
    m, st = N.below(nodes[j], 600); tot += len(m); stop += st['stop']; longest = max(longest, st['longest']); r, c = N.loops(m, 600); stat.update(r.tolist()); m = m[r == 0]
    if len(m): r, c = N.loops(m, 20000); stat.update({f'late {a}': int((r == a).sum()) for a in (-1, 1, 2, 3)}); m = m[r == 0]; keep.append(m); br.append(np.full(len(m), j))
H, br = np.concatenate(keep), np.concatenate(br); say(f'{n} states: {nb} of {len(nodes)} branches (after {depth} moves), problems {tot}, stopping machines {stop}, longest run seen {longest}, loops', dict(stat)); say('left over', len(H), f'= 1 in {tot / max(len(H), 1):.0f}')
r, c, d = N.lazy(H, Kmax, budget=3 * 10**6, vorder=2, korder=1); need = np.where(r[:, 0] == 1, r[:, 2], 99); say('smallest proof, classes:', {int(k): int(v) for k, v in zip(*np.unique(need, return_counts=True))}, 'budget hit', int((r[:, 0] == -1).sum()))
for q in sorted(set(need.tolist())): x = c[need == q]; say(f'  needs {q}: {len(x)} machines in {len(set(br[need == q].tolist()))} branches; moves median {np.median(x[:, 0]):.0f}, mean {x[:, 0].mean():.0f}; choices mean {x[:, 1].mean():.0f}')
np.savez_compressed(f'{OUT}/count2_{n}_{seed}.npz', m=H, branch=br, res=r, cost=c, d=d, need=need)
