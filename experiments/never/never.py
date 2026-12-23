"""Thin Python side of never.c. Machines are int8 arrays of length 2n (see never.c)."""
import ctypes, numpy as np, os, subprocess, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, 'never.c'); LIB = os.path.join(os.environ.get('NEVER_BUILD', os.path.join(HERE, '..', '..', 'scratch', 'never')), 'never.dylib')
if not os.path.exists(LIB) or os.path.getmtime(LIB) < os.path.getmtime(SRC): os.makedirs(os.path.dirname(LIB), exist_ok=True); subprocess.run(['cc', '-O2', '-shared', '-fPIC', '-o', LIB, SRC], check=True)
L = ctypes.CDLL(LIB); P = np.ctypeslib.ndpointer; i8, u8, i32, i64 = np.int8, np.uint8, np.int32, np.int64; cl, ci = ctypes.c_long, ctypes.c_int
L.list_machines.argtypes = [ci, cl, ci, ctypes.c_void_p, ctypes.c_void_p, cl, P(i64)]; L.loops_many.argtypes = [P(i8), cl, ci, cl, P(i8), P(i64)]; L.check_many.argtypes = [P(i8), cl, ci, ci, P(u8), cl, ci, P(u8), P(i32)]
L.automata.argtypes = [ci, ctypes.c_void_p, cl]; L.automata.restype = cl; L.closure.argtypes = [P(i8), ci, P(u8), ci, P(i64)]; L.closure.restype = ci; L.run_one.argtypes = [P(i8), cl, P(i32), P(i32)]; L.run_one.restype = cl; L.mirror.argtypes = [P(i8), ci, P(i8)]
L.sample.argtypes = [ci, cl, ctypes.c_uint64, cl, P(i8), P(i32), P(np.float32)]
def sample(n, T, seed, count): m = np.zeros((count, 2 * n), i8); k = np.zeros(count, i32); w = np.zeros(count, np.float32); L.sample(n, T, seed, count, m, k, w); return m, k, w
def list_machines(n, T, depth=4):
    st = np.zeros(8, i64); L.list_machines(n, T, depth, None, None, 0, st); m = np.zeros((st[0], 2 * n), i8); b = np.zeros(st[0], i32); L.list_machines(n, T, depth, m.ctypes.data, b.ctypes.data, len(m), st); return m, b, dict(problems=int(st[0]), stop=int(st[1]), nodes=int(st[2]), longest=int(st[3]), branches=int(st[4]))
L.nodes_at.argtypes = [ci, cl, ci, ctypes.c_void_p, cl]; L.nodes_at.restype = cl; L.list_below.argtypes = [P(i8), ci, cl, ctypes.c_void_p, cl, P(i64)]
def nodes_at(n, T, depth): c = L.nodes_at(n, T, depth, None, 0); m = np.zeros((c, 2 * n), i8); L.nodes_at(n, T, depth, m.ctypes.data, c); return m
def below(node, T): st = np.zeros(8, i64); node = np.ascontiguousarray(node, i8); n = len(node) // 2; L.list_below(node, n, T, None, 0, st); m = np.zeros((max(st[0], 1), 2 * n), i8); L.list_below(node, n, T, m.ctypes.data, len(m), st); return m[:st[0]], dict(problems=int(st[0]), stop=int(st[1]), nodes=int(st[2]), longest=int(st[3]))
def loops(m, T): m = np.ascontiguousarray(m, i8); r = np.zeros(len(m), i8); c = np.zeros(len(m), i64); L.loops_many(m, len(m), m.shape[1] // 2, T, r, c); return r, c
def automata(k): c = L.automata(k, None, 0); d = np.zeros((c, 2 * k), u8); L.automata(k, d.ctypes.data, c); return d
def check(m, d, side): m = np.ascontiguousarray(m, i8); d = np.ascontiguousarray(d, u8); ok = np.zeros((len(m), len(d)), u8); mv = np.zeros((len(m), len(d)), i32); L.check_many(m, len(m), m.shape[1] // 2, side, d, len(d), d.shape[1] // 2, ok, mv); return ok, mv
def closure(tr, d): mv = np.zeros(1, i64); r = L.closure(np.ascontiguousarray(tr, i8), len(tr) // 2, np.ascontiguousarray(d, u8), len(d) // 2, mv); return r, int(mv[0])
def mirror(tr): o = np.zeros(len(tr), i8); L.mirror(np.ascontiguousarray(tr, i8), len(tr) // 2, o); return o
def stops(tr, T): q, s = np.zeros(1, i32), np.zeros(1, i32); return L.run_one(np.ascontiguousarray(tr, i8), T, q, s)
def text(tr): return '_'.join(''.join('---' if x < 0 else f"{x & 1}{'R' if x & 2 else 'L'}{chr(65 + (x >> 2))}" for x in tr[2 * q:2 * q + 2]) for q in range(len(tr) // 2))
def parse(t): return np.array([-1 if c == '---' else int(c[0]) | (2 if c[1] == 'R' else 0) | (ord(c[2]) - 65) << 2 for q in t.split('_') for c in (q[:3], q[3:])], i8)
def suffix(k):   # last-k-symbols automaton, newest symbol = low bit
    n = 1 << k; return np.array([((a << 1) | w) & (n - 1) for a in range(n) for w in (0, 1)], u8)
def product(a, b):   # reachable part of the product, canonical numbering
    idx = {(0, 0): 0}; order = [(0, 0)]; d = []
    for x, y in order:
        for w in (0, 1):
            z = (int(a[2 * x + w]), int(b[2 * y + w]))
            if z not in idx: idx[z] = len(order); order.append(z)
            d.append(idx[z])
    return np.array(d, u8)
L.lazy_many.argtypes = [P(i8), cl, ci, ci, ci, ci, cl, P(i8), P(i64), P(i8)]
def lazy(m, Kmax, budget=10**9, vorder=0, korder=0): m = np.ascontiguousarray(m, i8); r = np.zeros((len(m), 3), i8); c = np.zeros((len(m), 2), i64); d = np.zeros((len(m), 32), i8); L.lazy_many(m, len(m), m.shape[1] // 2, Kmax, vorder, korder, budget, r, c, d); return r, c, d
