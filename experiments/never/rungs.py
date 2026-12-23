"""Rungs (exploratory count, no learner): do partial versions of the reaction rule already pay on easy machines, and not on hard ones? Rules and forecast (#36) fixed before the run. Each rule: one depth, longest stay 50, both sides, at most 1,000 classes. rungs.py part of"""
import sys, os, subprocess, ctypes, time, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
S = 'experiments/never/rungs.cpp'; O = os.path.join(os.path.dirname(N.LIB), 'rungs.dylib')
if not os.path.exists(O) or os.path.getmtime(O) < os.path.getmtime(S): subprocess.run(['c++', '-O2', '-shared', '-fPIC', '-std=c++17', '-o', O + str(os.getpid()), S], check=True); os.replace(O + str(os.getpid()), O)
R = ctypes.CDLL(O); p = lambda a: a.ctypes.data_as(ctypes.c_void_p); R.check32.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_long]
RULES = [('no class at all', 0, 1), ('A1 exit from start state', 4, 1), ('A2 exits from all states', 8, 1), ('A3 + left-over followed, start state', 24, 2), ('A4 + left-over followed, all states', 40, 2), ('A5 the same, depth 3', 40, 3), ('nearest cell', 1, 1), ('last 2 cells', 3, 2), ('last 3 cells', 3, 3), ('last 4 cells', 3, 4), ('last 6 cells', 3, 6), ('length mod 2', 64, 1), ('length mod 3', 128, 1), ('marks mod 2', 256, 1), ('marks mod 3', 512, 1), ('A2 and marks mod 2', 264, 1), ('A2 and last 3 cells', 11, 3), ('left-over only, all states, no exits', 32, 2)]
def solve(x, rule, k):
    c = np.zeros(1, np.int64)
    for t in (np.ascontiguousarray(x, np.int8), np.ascontiguousarray(N.mirror(x), np.int8)):
        d = np.zeros(2000, np.int32); na = R.ruled(p(t), len(t) // 2, rule, k, 50, 1000, p(d), p(c))
        if na and R.check32(p(t), len(t) // 2, p(d), na, 3 * 10 ** 7) == 1: return 1, int(c[0])
    return 0, int(c[0])
if __name__ == '__main__':
    t0 = time.time(); part, of = int(sys.argv[1]), int(sys.argv[2]); z = np.load('scratch/never/count2/count2_5_1.npz'); L = np.load('scratch/never/left7.npz'); rng = np.random.default_rng(11); G = {f'need {q}': z['m'][rng.permutation(np.where(z['need'] == q)[0])[:120]] for q in (2, 3, 4, 5, 6, 7)}; G['left, 8 or more'] = L['m'][L['need'] == 99]; m, k, _ = N.sample(5, 3000, 7, 600000); G['stops (control)'] = m[k > 25][:120]
    for g, M in G.items():
        for j, (nm, rule, dep) in enumerate(RULES): r = [solve(x, rule, dep) for x in M[part::of]]; print('R', j, g.replace(' ', '_'), sum(a for a, _ in r), len(r), sum(c for _, c in r))
    print(f'# {time.time() - t0:.0f}s')
