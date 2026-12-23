"""Loop 3, third count: share of problems whose needed facts ALL stand in the first 16 (or 32) of an order, from X18's places; and, for the 300 sampled problems, how many of those the engine can solve."""
import sys; sys.path.insert(0, 'experiments/x18'); from score import *
d = Data('results/X18/record.npz', sys.argv[1], 'clean'); one = lambda k: np.maximum.reduceat(d.P[:, k], d.ptr[:-1]); tr = track(d); L = np.array([one(0), one(1), one(2), d.bill(tr['recent'])]); out = []; say = lambda s: (out.append(s), print(s))
sol = {k: set() for k in ('need', 'none')}; al = set()
for l in open('results/LOOP3/room300.tsv'):
    a, e, r, t = l.split('\t'); i, f, k = a.split(':'); al.add(int(i)); (sol[k].add(int(i)) if r == '1' and k in sol else None)
pos = {int(i): k for k, i in enumerate(d.ids)}; g = [pos[i] for i in sorted(sol['need'])]; say(f'sample: {len(al)} problems; engine closes {len(sol["need"])} with the needed facts, {len(sol["none"])} with none, {len(sol["need"] | sol["none"])} with either')
for m in (16, 32, 64):
    say(f'all needed facts in the first {m}: ' + ', '.join(f'{n} {np.mean(x <= np.log2(m) + 1e-9):.1%}' for n, x in zip(('C', 'S', 'L', 'mixture'), L)) + f'; any of C, S, L: {np.mean(L[:3].min(0) <= np.log2(m) + 1e-9):.1%}; among the {len(g)} the engine can close: ' + ', '.join(f'{n} {np.mean(x[g] <= np.log2(m) + 1e-9):.0%}' for n, x in zip(('C', 'S', 'L', 'mixture'), L)) + f', any {np.mean(L[:3, g].min(0) <= np.log2(m) + 1e-9):.0%}')
open('results/LOOP3/bundle.txt', 'w').write('\n'.join(out) + '\n')
