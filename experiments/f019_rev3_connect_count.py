"""Exploratory count (not registered): are the optimal monotone lattice paths connected under corner flips?
Two paths are flip-adjacent iff their edge sets differ in exactly 2 edges each (one unit square)."""
import sys, random
sys.path.insert(0, '.')
from experiments.f019 import d2_paths

def components(opt):
    idx = list(range(len(opt))); seen = set(); comps = 0
    for s in idx:
        if s in seen: continue
        comps += 1; stack = [s]; seen.add(s)
        while stack:
            u = stack.pop()
            for v in idx:
                if v not in seen and len(opt[u] ^ opt[v]) == 4:
                    seen.add(v); stack.append(v)
    return comps

for k in (5, 6):
    paths, ne = d2_paths(k)
    # controls
    assert components(paths) == 1, "uniform weights: all paths must be flip-connected"
    for W in (2, 3, 5, 9):
        rng = random.Random(777000 + 10 * k + W)       # exploratory seed, not F019's
        tied = disc = 0; sizes = []
        for _ in range(300):
            p = [rng.randint(1, W) for _ in range(ne)]
            costs = [sum(p[e] for e in x) for x in paths]
            v = min(costs); opt = [x for x, c in zip(paths, costs) if c == v]
            if len(opt) < 2: continue
            tied += 1; c = components(opt); disc += c > 1; sizes.append(len(opt))
        print(f"k={k} W={W} tied={tied} disconnected={disc} ({disc/max(tied,1):.3f}) mean|Opt|={sum(sizes)/max(len(sizes),1):.1f}")
# planted positive control: k=5, cheap along top row+right column and left column+bottom row, expensive interior
k = 5; paths, ne = d2_paths(k)
opt = [paths[0], paths[-1]]
print("planted two far-apart paths -> components", components(opt), "(expect 2)")
