"""Own check of finding 3 (first ten formulas) of REVIEW_X17_GATE_A.md, own code on the saved raw counts. (own_check.py was stopped and gave no result.)"""
import pickle, glob, numpy as np
S = [pickle.load(open(f, 'rb'))[0] for f in sorted(glob.glob('results/X17/gateA/seq_1?.pkl'))]; c = lambda x: np.minimum(np.asarray(x, float), 1e6)
for order in ('columns in order of arrival',):
    a = {k: np.concatenate([c(s[k]) for s in S]) for k in ('none', 'contents', 'links', 're-dealt links')}
    for k in ('contents', 'links', 're-dealt links'): r = a[k][:, :10].sum(1) / a['none'][:, :10].sum(1); print(f'{k}: first ten formulas against no memory, {len(r)} orders: mean of ratios {r.mean():.2f}, median {np.median(r):.2f}, ratio of sums {a[k][:, :10].sum() / a["none"][:, :10].sum():.2f}, largest {np.sort(r)[::-1][:3].round(1)}')
R = [pickle.load(open(f, 'rb'))['unfamiliar'] for f in sorted(glob.glob('results/X17/gateA/run_nat_50_s?.pkl'))]; print(len(R), len(R[0]), R[0][0][0], {k: (np.asarray(v).shape if hasattr(v, '__len__') else v) for k, v in (R[0][0][1].items() if isinstance(R[0][0][1], dict) else enumerate(R[0][0][1]))})
