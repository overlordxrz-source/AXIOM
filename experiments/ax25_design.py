"""AX25 design: enumerate all 65,536 mixers h(b,c,d,e) and pick cells that separate leap from total influence
and from threshold form (AX24 review, Attack 3). Exact integer/float arithmetic on 32-row truth tables.
Positive controls: 1,882 threshold functions of 4 variables; the seven AX24 cells reproduce their structure."""
from itertools import product, permutations
import json
import sys

import numpy as np

T5 = np.array([[r >> i & 1 for i in range(5)] for r in range(32)])          # columns a,b,c,d,e
T4 = np.array([[r >> i & 1 for i in range(4)] for r in range(16)])          # columns b,c,d,e
IDX4 = T4 @ (2**np.arange(4))
CHI = 1-2.*(np.array([[bin(m & r).count('1') % 2 for r in range(32)] for m in range(32)]))
SIZE = np.array([bin(m).count('1') for m in range(32)])


def mixed(tt):
    """Truth table (32,) of y = a XOR h(b,c,d,e), h given as 16-bit integer indexed by b+2c+4d+8e."""
    hv = np.array([tt >> i & 1 for i in range(16)])
    return T5[:, 0] ^ hv[T5[:, 1:] @ (2**np.arange(4))]


def spec(y):
    return (CHI.astype(np.int64) @ (1-2*y.astype(np.int64)))/32   # exact integers, then one exact division by 32


def leap(c):
    need = {m for m in range(32) if abs(c[m]) > 1e-12}
    seen, used, L = 0, 0, 0
    for m in need:
        used |= m
    while seen != used:
        s = min((m & ~seen for m in need if m & ~seen), key=lambda x: bin(x).count('1'))
        L, seen = max(L, bin(s).count('1')), seen | s
    return L


def ltf_tables(n, W):
    """All threshold-function truth tables on n variables with integer weights in [-W, W]."""
    T = np.array([[r >> i & 1 for i in range(n)] for r in range(2**n)])
    out = set()
    for w in product(range(-W, W+1), repeat=n):
        s = T @ np.array(w)
        for t in np.unique(s):
            out.add(int(((s >= t).astype(int) << np.arange(2**n)).sum()))
    out.add(0)
    return out


def describe(tt, ltf4, ltf5):
    y = mixed(tt)
    c = spec(y)
    nz = [m for m in range(32) if abs(c[m]) > 1e-12]
    used = 0
    for m in nz:
        used |= m
    o = min(SIZE[m] for m in nz)
    yint = int((y.astype(int) << np.arange(32)).sum())
    best = max(32-bin(yint ^ t).count('1') for t in ltf5)/32 if ltf5 is not None else None
    return dict(h=tt, depends=bin(used).count('1'), leap=leap(c), influence=float((SIZE*c**2).sum()),
                first_order=int(o), first_coefficient=float(max(abs(c[m]) for m in nz if SIZE[m] == o)),
                low_mass=float(sum(c[m]**2 for m in range(32) if SIZE[m] <= 2)),
                noise_005=float(.5-.5*sum((.9**SIZE[m])*c[m]**2 for m in range(32))),
                threshold_h=tt in ltf4, best_ltf=best, mean_h=bin(tt).count('1')/16)


def npn_key(tt):
    """Canonical form under permutations and negations of b,c,d,e and negation of h (a XOR is absorbed)."""
    hv = np.array([tt >> i & 1 for i in range(16)])
    best = None
    for p in permutations(range(4)):
        for neg in range(16):
            x = T4[:, list(p)] ^ np.array([neg >> i & 1 for i in range(4)])
            v = hv[x @ (2**np.arange(4))]
            for f in (v, 1-v):
                k = int((f << np.arange(16)).sum())
                best = k if best is None or k < best else best
    return best


def h_of(f):
    return int(sum(int(f(*T4[r])) << r for r in range(16)))


AX24 = dict(I=lambda b, c, d, e: 0, A=lambda b, c, d, e: b & c, C=lambda b, c, d, e: b & ((c & d) | (c & e) | (d & e)),
            D=lambda b, c, d, e: b & (c ^ d ^ e), G=lambda b, c, d, e: b ^ c ^ (d & e), E=lambda b, c, d, e: b ^ c,
            F=lambda b, c, d, e: b ^ c ^ d ^ e)


def main():
    ltf4 = ltf_tables(4, 3)
    assert len(ltf4) == 1882, len(ltf4)                 # positive control: known count of 4-variable LTFs
    ltf5 = ltf_tables(5, 5)
    assert len(ltf5) == 94572, len(ltf5)                # positive control: known count of 5-variable LTFs
    anchors = {k: describe(h_of(f), ltf4, ltf5) for k, f in AX24.items()}
    want = dict(I=(1, 1.), A=(1, 2.), C=(1, 2.25), D=(3, 3.), G=(3, 4.), E=(3, 3.), F=(5, 5.))
    for k, (L, inf) in want.items():                    # positive control: AX24 table and review values
        assert (anchors[k]['leap'], round(anchors[k]['influence'], 6)) == (L, inf), (k, anchors[k])
    rows = [describe(t, ltf4, None) for t in range(2**16)]
    five = [r for r in rows if r['depends'] == 5]
    l1 = [r for r in five if r['leap'] == 1]
    summary = dict(all=len(rows), five=len(five), leap1=len(l1),
                   leap1_inf_ge3=sum(r['influence'] >= 3 for r in l1),
                   leap1_inf_ge3_threshold=sum(r['influence'] >= 3 and r['threshold_h'] for r in l1),
                   leap1_inf_lt3_nonthreshold=sum(r['influence'] < 3 and not r['threshold_h'] for r in l1),
                   leap3_inf_min=min(r['influence'] for r in five if r['leap'] == 3))
    # Pool matched to C and D on everything AX24 fixed: 5 inputs, first clue at order 1 of size 1/2.
    pool = [r for r in l1 if r['first_order'] == 1 and r['first_coefficient'] == .5 and not r['threshold_h']]
    # Q cannot keep the 1/2 clue: with it, leap-1 non-threshold influence tops out at 3. Q matches G's influence (4)
    # at leap 1 with a first clue of size 1/8 instead.
    wide = [r for r in l1 if r['first_order'] == 1 and not r['threshold_h']]
    groups = dict(P=(pool, lambda r: r['influence'] == 3.), Q=(wide, lambda r: r['influence'] == 4.),
                  R=(pool, lambda r: r['influence'] < 2.75))
    cells = {}
    for g, (src, keep) in groups.items():               # rule: smallest truth table, then smallest from a new NPN class
        cand = sorted((r for r in src if keep(r)), key=lambda r: r['h'])
        seen, picked = set(), []
        for r in cand:
            k = npn_key(r['h'])
            if k not in seen:
                seen.add(k)
                picked.append(r)
            if len(picked) == 2:
                break
        for i, r in enumerate(picked):
            cells[g+str(i+1)] = describe(r['h'], ltf4, ltf5) | dict(pool_size=len(cand), npn=npn_key(r['h']))
    print(json.dumps(dict(summary=summary, anchors=anchors, cells=cells), indent=1))


if __name__ == '__main__':
    main()
