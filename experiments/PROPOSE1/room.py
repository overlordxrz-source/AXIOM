"""Is there room for a learner? Bill to reach a share of all true connections: proposing pairs blindly, sorting (no learning), a textbook list first, and being told the best laws (floor, greedy)."""
import sys, time; from world import *; from engine import WORLDS; from multiprocessing import Pool
Q = (.5, .8, .95, .99)
def upto(w): return [next((x for x, k in w.curve if k >= q - 1e-9), w.bill) for q in Q]
def t_(o, a, b): return int(TAB[o, a, b])
def textbook(o):                                           # what a practitioner would try for one operation, and for two
    x, y, z = 0, 1, 2; f = lambda a, b: t_(o, a, b); one = [(f(x, y), f(y, x)), (x, f(x, x)), (f(x, f(y, z)), f(f(x, y), z)), (x, f(x, y)), (y, f(x, y)), (f(x, x), f(y, y)), (f(x, f(y, z)), f(y, f(x, z)))]; two = []
    for p in range(3):
        if p != o: g = lambda a, b: t_(p, a, b); two += [(x, f(x, g(x, y))), (f(x, g(y, z)), g(f(x, y), f(x, z)))]
    return one, two
def book(w):
    P = [textbook(o) for o in range(3)]
    for k in (0, 1):
        for i in range(max(len(p[k]) for p in P)):
            for p in P:
                if i < len(p[k]): w.ask(*p[k][i])
def greedy(w, laws):                                       # told the laws: the one that brings most per price; a value is worked out again only when it comes to the top
    import heapq
    def value(s, t):
        if w.cls[s] == w.cls[t]: return 0.
        save = w.depth.copy(), w.bill; w.compute(s, w.N); w.compute(t, w.N); c = w.bill + 1 - save[1]; w.depth, w.bill = save; return ((T - len(np.unique(close(w.cls, instances(s, t))))) / w.goal - w.known()) / c
    H = [(-value(s, t), 0, s, t) for s, t in laws]; heapq.heapify(H); n = 0
    while H and w.known() < Q[-1]:
        v, k, s, t = heapq.heappop(H)
        if v == 0: continue
        if k == n: w.ask(s, t); n += 1
        else: heapq.heappush(H, (-value(s, t), n, s, t))
def pairs(w, r, cap=300000):
    while w.known() < .8 and w.bill < cap:
        n = r.integers(0, 4, 2); s, t = (int(r.integers(start[k], start[k + 1])) for k in n)
        if s != t: w.ask(s, t)
def run(a):
    j, (*o, m) = a; w = World(o, m, j); out = {}
    sort_terms(w, range(T), Q[-1]); out['sorting'] = upto(w); laws = w.laws; n = len(laws)
    w.reset(); book(w); k = w.known(); sort_terms(w, range(T), Q[-1]); out['textbook, then sorting'] = upto(w)
    w.reset(); greedy(w, laws); out['told the best laws'] = upto(w); told = [show(s) + '=' + show(t) for s, t in w.laws]
    w.reset(); pairs(w, np.random.default_rng(j)); out['random pairs'] = upto(w)[:2]
    return o, m, n, out, told, k
if __name__ == '__main__':
    with Pool(6) as P: Z = P.map(run, list(enumerate(WORLDS['practice'])), 1)
    for o, m, n, out, told, k in Z:
        print(*o, m, f'proof {m ** 3} per operation; laws found by sorting {n}; textbook alone knows {k:.2f}; told {len(told)}:', ' '.join(told[:7]))
        for a, v in out.items(): print(f'    {a:<24}', v)
    for i, q in enumerate(Q): print(f'mean to {q:.0%}:', {a: round(np.mean([z[3][a][i] for z in Z])) for a in Z[0][3] if i < len(Z[0][3][a])}, '| floor / sorting', round(np.mean([z[3]['told the best laws'][i] / z[3]['sorting'][i] for z in Z]), 2), '| textbook / sorting', round(np.mean([z[3]['textbook, then sorting'][i] / z[3]['sorting'][i] for z in Z]), 2))
