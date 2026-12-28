"""My minor test (list from memory) against the author's circuit test on 6 facts: random patterns and near-ports."""
import sys, collections, time; sys.dont_write_bytecode = True; sys.path.append('/Users/overlord/Projects/AXIOM/experiments/interact')
from own import *; from t2 import mat_port
import knowing
r = random.Random(5); fb = forbidden(6); c = collections.Counter(); t0 = time.time()
while time.time() - t0 < 60:
    if r.random() < .3: M = minimal([r.randrange(1, 64) for _ in range(r.randint(2, 9))])
    else:
        p = r.choice((2, 3, 5)); d = r.choice((2, 3, 4)); cols = [[r.randrange(p) for _ in range(d)] for _ in range(7)]
        if not any(cols[6]): continue
        M = list(mat_port(cols, p, 6)[0]); k = r.randrange(3)
        if k == 1 and len(M) > 1: M.pop(r.randrange(len(M)))
        if k == 2: M = list(minimal(M + [r.randrange(1, 64)]))
        if not M: continue
        M = tuple(sorted(M))
    c[(bad_minor(M, 6, fb) is None, knowing.port_by_axioms(M, 6))] += 1
print("(no forbidden minor, port by the author's circuit test):", dict(c))
