"""usage: nosmall.py a.pkl,b.pkl out.pkl : after the verdict, not registered. Leaves out fields with fewer than 15 tables (slice B: five tables of biology that carried one twelfth of the weight)"""
import sys, pickle, numpy as np
from load import load
meta, q, G = load(sys.argv[1]); k = np.array([g != 'small fields' for g in G]); new = np.cumsum(k) - 1; w = k[q['t']]; q = {a: v[w] for a, v in q.items()}; q['t'] = new[q['t']]; pickle.dump(([m for m, a in zip(meta, k) if a], q, []), open(sys.argv[2], 'wb')); print('left out', int((~k).sum()), 'tables')
