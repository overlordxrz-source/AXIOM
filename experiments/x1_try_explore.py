"""X1 exploratory (post hoc, NOT registered): 'try then verify' against X1's 'detect then apply' (SYS).
TRY: read action vectors at s only (k queries), solve by LIN, verify; else grp_solve and verify (no detector); else BFS.
Same instances and seeds as the X1 confirmatory run; the frozen runner is imported unchanged."""
import json
import random
import sys

from experiments import x1_transfer as X


def try_route(box):
    out = dict(detector=None)
    d = [box.apply(box.s, i) ^ box.s for i in range(box.k)]
    acts, _ = X.lin_solve(d, box.s ^ box.t, box.k)
    if X.verified(box, acts):
        out.update(detector='LIN', ok=True)
        return out
    acts = X.grp_solve(box, box.s, box.t)
    if X.verified(box, acts):
        out.update(detector='GRP', ok=True)
        return out
    acts = X.bfs(box)
    out.update(detector='BFS', ok=X.verified(box, acts) if acts is not None else None)
    return out


def main(n, seed):
    for k, pres, m in X.cells(True):
        for idx in range(n):
            rng = random.Random(f'{seed}-{k}-{pres}-{m}-{idx}')        # identical instance to X1's
            box = X.Box(k, pres, rng, m)
            r = try_route(box)
            r.update(k=k, pres=pres, m=m, idx=idx, route='TRY', queries=box.q)
            print(json.dumps(r), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
