import pickle, numpy as np
from collections import Counter
def load(files):
    meta = []; Q = {}
    for f in files.split(','):
        m, q, _ = pickle.load(open(f, 'rb')); q['t'] = q['t'] + len(meta); meta += m
        for k, v in q.items(): Q.setdefault(k, []).append(v)
    Q = {k: np.concatenate(v) for k, v in Q.items()}; c = Counter(m[0] for m in meta); return meta, Q, ['small fields' if c[m[0]] < 15 else m[0] for m in meta]
def rooms(files): return [r for f in files.split(',') for r in pickle.load(open(f, 'rb'))[2]]
