"""Scores the 13 registered forecasts of X14 from the raw scores: python forecasts14.py. Written before any score was read; uses the registered score14.main for every verdict."""
import sys, io, contextlib, numpy as np; sys.path.insert(0, 'experiments/x14'); import score14 as Z
P = dict(S1=.85, S2=.75, S3=.75, S4=.30, S5=.22, S6=.88, S7=.86, S8=.85, S9=.65, S10=.65, S11=.40, S12=.60, S13=.92); s6 = list(range(6))
b = io.StringIO()
with contextlib.redirect_stdout(b): V = Z.main(s6)
R = Z.load(s6); A = lambda w, n, q: np.array([np.mean([e['r'][n][q] for e in R[w, s]]) for s in s6]); B = lambda m, q: np.array([np.mean([e['r'][m][q] for e in R['B', s] if e['link'] == '03']) for s in s6])
own = lambda c: .5 * (B(c + '1', 'm_t1') - B(c + '1', 'm_t2') + B(c + '2', 'm_t2') - B(c + '2', 'm_t1')); d = B('direct1', 'm_t1') - B('direct1', 'm_t2'); no = max(('none', 'none_c'), key=lambda v: A('A_new', v, 'match').mean()); side = Z.ci(A('A_new', 'true', 'match') - A('A_new', no, 'match'))
O = dict(S1=V['1'] == 'SUPPORTED', S2=V['1 practical'] == 'SUPPORTED', S3=V['3a'] == 'SUPPORTED', S4=V['3a practical'] == 'SUPPORTED', S5=V['3a practical'] == 'REJECTED', S6=V['2'] == 'SUPPORTED', S7=V['2 replaces the natural relation'] == 'YES', S8=V['3b'] == 'SUPPORTED', S9=own('chain').mean() >= .8 * d.mean(), S10=Z.ci(own('chain') - own('explicit'))[1] > 0, S11=Z.ci(A('A_asym', 'ref', 'match') - A('A_asym', 'true', 'match'))[1] > 0, S12=side[1] <= 0 <= side[2], S13='| passed: True' in b.getvalue())
for k, p in P.items(): print(f'{k:4s} p {p:.2f}  {"true " if O[k] else "false"}  Brier {(p - bool(O[k])) ** 2:.3f}')
print(f'mean Brier {np.mean([(p - bool(O[k])) ** 2 for k, p in P.items()]):.3f} (always saying one half: 0.250)')
