"""Is 'every tree for f (cut where f is first settled) has a leaf where g is untouched (D(g|leaf) = D(g))'
sufficient for 'no saving' in worlds WITH a promise? Random small promise families; generic minimax (finite.World)."""
import sys, random, itertools
sys.path.insert(0, '.')
from finite import World
def exists_touching_tree(W, S, f, g, B, memo):
    key = (S,)
    if key in memo: return memo[key]
    if W.const(S, f): v = W.D(S, (g,)) < B
    else: v = any(all(exists_touching_tree(W, c, f, g, B, memo) for c in ch) for ch in W.splits(S))
    memo[key] = v; return v
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
tried = bad = sav = 0; ex = []
for it in range(4000):
    nb = rng.choice([3, 4]); pts = list(itertools.product((0, 1), repeat=nb))
    k = rng.randint(4, min(12, len(pts))); insts = rng.sample(pts, k)
    W = World(insts)
    f = tuple(rng.randint(0, 1) for _ in insts); g = tuple(rng.randint(0, 1) for _ in insts)
    if len(set(f)) < 2 or len(set(g)) < 2: continue
    A, B, C, EF, EG = W.costs(f, g); tried += 1
    if A + B - C > 0:
        sav += 1
        if not exists_touching_tree(W, W.full, f, g, B, {}):
            bad += 1
            if len(ex) < 3: ex.append((insts, f, g, A, B, C))
print("promise worlds tried", tried, "with a saving", sav, "; of these, every f-tree has an untouched leaf:", bad)
for e in ex: print(e)
