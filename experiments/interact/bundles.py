"""bundles.py: facts that consist of several numbers (KNOWING.md, Theorem 8).
Claim: if every fact holds one number for each smallest set it belongs to, EVERY pattern has a world with price 1 on it and never outside. Checked for all patterns over 3 and 4 facts by exact ranks.
Control: the same readings with one number per fact (all numbers of a fact made equal) must fail for the patterns without a map."""
import itertools
from knowing import *
def table(F, m, one):
    at = {}; [at.setdefault((i, i if one else (i, s)), len(at)) for s in F for i in range(m) if s >> i & 1]; w = len(at) + 1; rows = []
    for s in F: x = [0] * w; x[-1] = 1; [x.__setitem__(at[i, i if one else (i, s)], 1 + n1(s) * i + s % 7) for i in range(m) if s >> i & 1]; rows.append(x)
    out = []
    for K in range(1 << m):
        keep = [c for (i, _), c in at.items() if not K >> i & 1] + [w - 1]; q = [0] * (len(keep) - 1) + [1]
        if any(inspan(rank_basis([[x[c] for c in keep]]), q) for x in rows): out.append(1)
        else: out.append(2 if inspan(rank_basis([[x[c] for c in keep] for x in rows]), q) else None)      # 2: found with more than one reading
    return out
for m in (3, 4):
    A = patterns(m); want = lambda F: [1 if any(s & K == s for s in F) else None for K in range(1 << m)]; big = sum(table(F, m, False) == want(F) for F in A); nomap = [F for F in A if not port_by_axioms(F, m)]; small = sum(table(F, m, True) == want(F) for F in nomap)
    print(f"{m} facts: {big} of {len(A)} patterns exactly as claimed with bundles; most numbers in one fact {max(sum(s >> i & 1 for s in F) for F in A for i in range(m))}; control, one number per fact, patterns without a map: {small} of {len(nomap)}")
