"""usage: variant.py KIND in.pkl out.pkl : after the registered verdict, not registered. Changed copies of the scored questions for verdict.py
easy   leaves out columns that another column gives almost exactly (visible correlation above .99, plain or in logs)
nolink blanks every measure of following another column or being like the nearest row: is the rest of the build worth anything?
onlylink keeps only those"""
import sys, pickle, numpy as np
kind, a, b = sys.argv[1:]; meta, q, room = pickle.load(open(a, 'rb')); link_c = [0, 1, 2, 6]; link_t = [7, 8, 9, 10, 11]
if kind == 'easy':
    k = np.maximum(q['B'][:, 0], q['B'][:, 1]) <= .99; q = {x: v[k] for x, v in q.items()}; left = np.unique(q['t']); new = -np.ones(len(meta), int); new[left] = np.arange(len(left)); q['t'] = new[q['t']]; meta = [meta[i] for i in left]; print('questions left', k.mean().round(3), 'tables', len(meta))
elif kind == 'nolink': q['B'][:, link_c] = 0; q['BT'][:, link_t] = 0
elif kind == 'onlylink': q['B'][:, [i for i in range(q['B'].shape[1]) if i not in link_c]] = 0; q['BT'][:, [i for i in range(q['BT'].shape[1]) if i not in link_t]] = 0
pickle.dump((meta, q, []), open(b, 'wb'))
