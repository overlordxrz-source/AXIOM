"""Python side of learn.c."""
import ctypes, numpy as np, os, subprocess, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import never as N
S = os.path.join(N.HERE, 'learn.c'); O = os.path.join(os.path.dirname(N.LIB), 'learn.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < max(os.path.getmtime(S), os.path.getmtime(N.SRC)): subprocess.run(['cc', '-O2', '-w', '-shared', '-fPIC', '-o', O, S], check=True)
E = ctypes.CDLL(O); E.search_many.restype = ctypes.c_long; NA, NB = 8 * 8 * 16 * 81, 8 * 96; p = lambda a: a.ctypes.data_as(ctypes.c_void_p) if a is not None else None; cl, ci = ctypes.c_long, ctypes.c_int
def search(m, Kmax=7, korder=1, budget=3 * 10**6, mode=0, order2=2, sa=None, sb=None, seed=1, log=0, logfrom=1):
    m = np.ascontiguousarray(m, np.int8); r = np.zeros((len(m), 3), np.int8); c = np.zeros((len(m), 3), np.int64); d = np.zeros((len(m), 32), np.int8); g = np.zeros((log, 4), np.int64) if log else None; sa = None if sa is None else np.ascontiguousarray(sa, float); sb = None if sb is None else np.ascontiguousarray(sb, float)
    k = E.search_many(p(m), cl(len(m)), ci(m.shape[1] // 2), ci(Kmax), ci(korder), cl(budget), ci(mode), ci(order2), p(sa), p(sb), ctypes.c_uint64(seed), ci(logfrom), p(g), cl(log), p(r), p(c), p(d)); return r, c, d, (g[:k] if log else None)
