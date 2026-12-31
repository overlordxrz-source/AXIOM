"""PROPOSE2, the best simple rules found by hand, without training (chosen on practice seeds 0-59, confirmed on 60-119; see results/PROPOSE2/rules/NOTE.md). Use: bill(w, FOUND[name]) with clean.bill.
QUEUE (all three): short terms first; within a length the terms in x and y only before those with z, then those whose letters first appear in the order x, y, z before the others, then terms with one letter last. Terms that leave a letter out (z without y, y without x ...) are only renamings and wait until everything else is done. Terms already known equal to a sorted one are passed over (a rule may look at w.cls).
They look at w.cls, w.laws, w.depth and their own past only."""
import sys, os, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from clean import *
def seq(t): return (t,) if t < 3 else seq(L[t]) + seq(R[t])
def bare(t): return -1 if t < 3 else (int(OP[t]), bare(L[t]), bare(R[t]))
SEQ = [seq(t) for t in range(T)]; LET = np.array([len(set(s)) for s in SEQ]); HASZ = np.array([2 in s for s in SEQ])
OUT = np.array([sorted(set(s)) != list(range(len(set(s)))) for s in SEQ])          # leaves a letter out
FIRST = np.array([list(dict.fromkeys(s)) == list(range(len(set(s)))) for s in SEQ])          # letters first appear in the order x, y, z
_b = {}; BARE = np.array([_b.setdefault(bare(t), len(_b)) for t in range(T)])          # the operations and brackets, letters forgotten
QUEUE = (((OUT * 4 + SIZE) * 2 + HASZ) * 2 + ~FIRST) * 2 + (LET == 1); LP, RP = np.maximum(L, 0), np.maximum(R, 0)
def merged(v):                                             # every term with its letters replaced
    m = np.zeros(T, int); m[:3] = v
    for n in (1, 2, 3): s = np.arange(start[n], start[n + 1]); m[s] = TAB[OP[s], m[L[s]], m[R[s]]]
    return m
FORMS = np.stack([merged(v) for v in ((0, 1, 1), (0, 1, 0), (0, 0, 2))])          # z:=y, z:=x, y:=x
def rule(deepest=False, success=False, jump=False):
    def order(w, r):
        z = r.random(T); todo = np.ones(T, bool); mine = []; nl = 0; c = w.cls; hit, tried = np.zeros(T), np.zeros(T); key = drawers = None; long = 0
        while True:
            i = np.flatnonzero(todo)
            if not len(i): return
            i = i[QUEUE[i] == QUEUE[i].min()]
            if jump and SIZE[i[0]] > 1:
                if key is None or SIZE[i[0]] != long: long = SIZE[i[0]]; f = c[FORMS]; key = (f[0] * T + f[1]) * T + f[2]; drawers = set(key[mine].tolist()); cand = np.flatnonzero(todo & (LET == 3) & FIRST & (SIZE == SIZE[i[0]])); sure = cand[np.isin(key[cand], list(drawers))]
                sure = sure[todo[sure]]
                if len(sure): i = sure
            s = z[i] * 1e-3 + ((np.minimum(w.depth[LP[i]], w.depth[RP[i]]) + 1.) if deepest else 0)
            if success: s = s * (hit[BARE[i]] + 1) / (tried[BARE[i]] + 2)
            t = int(i[s.argmax()]); todo[t] = False; mine.append(t); yield t
            won = len(w.laws) != nl; hit[BARE[t]] += won; tried[BARE[t]] += 1
            if won: nl = len(w.laws); c = w.cls; seen = np.zeros(T, bool); seen[c[mine]] = True; todo &= ~seen[c]; key = None
            elif key is not None and int(key[t]) not in drawers: drawers.add(int(key[t])); sure = np.concatenate([sure, cand[key[cand] == key[t]]])
    return order
FOUND = {'queue, deepest parts, sure ones jump': rule(True, False, True),          # Take the QUEUE, inside a group always the term whose parts have been computed deepest. A three-letter term jumps to the front of its length once all three forms with two letters made equal are known to equal the same forms of a term in a drawer.
         'queue, success x deepest parts': rule(True, True),          # Take the QUEUE, inside a group the term with the highest (hits + 1) / (tries + 2) of its operations-and-brackets so far, times the depth of its parts.
         'queue only': rule()}          # Take the QUEUE, ties shuffled.
