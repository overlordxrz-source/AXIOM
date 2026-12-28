import ctypes, itertools, os, random
from fractions import Fraction as Fr
P = 2147483647
_l = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "leak.so")); _l.leak.restype = ctypes.c_int
n1 = lambda x: bin(x).count("1")
def minimal(A): A = sorted(set(A), key=n1); out = []; [out.append(a) for a in A if not any(b & a == b for b in out)]; return out
def outside(F, m):
    """largest sets that contain no smallest set of F"""
    ok = [K for K in range(1 << m) if not any(s & K == s for s in F)]; S = set(ok)
    return [K for K in ok if all(K >> i & 1 or (K | 1 << i) not in S for i in range(m))]
def leak(W, m, Ls, tmax=7):
    a = (ctypes.c_int64 * (len(W) * m))(*[(x.numerator * pow(x.denominator, -1, P) if isinstance(x, Fr) else x) % P for w in W for x in w]); n = ctypes.c_long()
    t = _l.leak(len(W), m, a, len(Ls), (ctypes.c_int * len(Ls))(*Ls), tmax, ctypes.byref(n)); return (t or 99), n.value
# matroids as circuit lists (bit masks)
def rank3(n, lines):
    L = [sum(1 << x for x in l) for l in lines]; tri = [sum(1 << x for x in t) for l in lines for t in itertools.combinations(l, 3)]; T = set(tri)
    return list(T) + [sum(1 << x for x in f) for f in itertools.combinations(range(n), 4) if not any(t & sum(1 << x for x in f) == t for t in T)]
def rank4(n, planes):
    T = {sum(1 << x for x in p) for p in planes}; return list(T) + [k for f in itertools.combinations(range(n), 5) for k in [sum(1 << x for x in f)] if not any(t & k == t for t in T)]
def port(C, q):
    """smallest sets, facts renumbered without q"""
    d = lambda c: (c & ((1 << q) - 1)) | (c >> (q + 1) << q); return minimal([d(c & ~(1 << q)) for c in C if c >> q & 1])
def dual(C, n):
    full = (1 << n) - 1; return minimal([K for K in range(1, 1 << n) if all(n1(K & c) != 1 for c in C)])
FANO = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
AG = [t for t in itertools.combinations(range(9), 3) if all(sum(f(x) for x in t) % 3 == 0 for f in (lambda x: x % 3, lambda x: x // 3))]
MACLANE = [t for t in AG if 8 not in t]
PAPPUS = [(0,1,2),(3,4,5),(6,7,8),(0,4,8),(0,5,7),(1,3,8),(1,5,6),(2,3,7),(2,4,6)]
NONPAPPUS = PAPPUS[:2] + PAPPUS[3:]
VAMOS = [(0,1,2,3),(0,1,4,5),(0,1,6,7),(2,3,4,5),(2,3,6,7)]          # pairs 01,23,45,67; 4567 not a plane
AG32 = [t for t in itertools.combinations(range(8), 4) if t[0] ^ t[1] ^ t[2] ^ t[3] == 0]
F8 = AG32[1:]
def nullity_table(C, n):
    r = [0] * (1 << n); ind = [True] * (1 << n)
    for K in range(1 << n): ind[K] = not any(c & K == c for c in C)
    for K in range(1, 1 << n): r[K] = n1(K) if ind[K] else max(r[K & ~(1 << i)] for i in range(n) if K >> i & 1)
    return [n1(K) - r[K] for K in range(1 << n)]
