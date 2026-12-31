import sys, pickle, numpy as np
Z, Y = pickle.load(open(sys.argv[1], 'rb')); r = np.random.default_rng(0); q = r.integers(0, 12, (4000, 12)); FINDS = (3, 10, 30, 100)
f = lambda v: f'{np.mean(v):.3f} [{np.quantile(np.array(v)[q].mean(1), .025):.3f},{np.quantile(np.array(v)[q].mean(1), .975):.3f}]'
col = lambda k: np.array([z[k] for z in Z]); g = lambda k, n: np.array([z['out'][k, n].mean() for z in Z])
print('DUPLICATES (mean over 12 worlds, second half against whole first half)')
for k in ('true_exact', 'true_ren', 'false_exact', 'false_ren', 'triv', 'true_distinct'): print(f'  {k:<14}{col(k).mean():.2f}', np.round(col(k), 2))
print('CEILINGS, share of price without judge'); 
for k in ('floor', 'g', 'steer', 'steer_limit', 'tables'): print(f'  {k:<12}', f(col(k)), np.round(col(k), 2))
for z in Z: print('   steering:', z['w'], z['steer_what'], f"precision {z['steer_prec']:.3f}, share of all finds {z['steer_share']:.2f}")
print('JUDGES')
for k in ('plain', 'naive', 'trust', 'shrink', 'experienced'): print(f'  {k:<12}', *(f(g(k, n)) for n in FINDS))
print('SAVING OF EXPERIENCE against'); 
for k in ('naive', 'plain', 'shrink'): print(f'  {k:<12}', *(f(g(k, n) - g('experienced', n)) for n in FINDS))
print('  no judge below 10 finds, then naive / then plain; at 3:', f(1 - g('experienced', 3)))
print('  best of three rivals per number (no judge, plain, shrink) by mean:', *(f'{min(1, g("plain", n).mean(), g("shrink", n).mean()) - g("experienced", n).mean():.3f}' for n in FINDS))
ops = sorted({x for z in Z for x in z['w'][:3]}); 
for n in (3, 10): d = g('naive', n) - g('experienced', n); L = {x: d[[x not in z['w'] for z in Z]].mean() for x in ops}; print(f'  leave one operation out, naive - experienced after {n}: {min(L.values()):.3f} to {max(L.values()):.3f}')
unseen = {'twice', 'mirror', 'minus', 'half', 'same'}; print('  number of operations not in practice worlds, and saving after 3, 10:', [(sum(x in unseen for x in z['w']), round(float(a), 2), round(float(b), 2)) for z, a, b in zip(Z, g('naive', 3) - g('experienced', 3), g('naive', 10) - g('experienced', 10))])
print('SHORT CHECK with experienced judge'); 
print('  price', *(f(g('short', n)) for n in FINDS)); print('  wrong', *(f(g('short_wrong', n)) for n in FINDS)); print('  finds kept by the judge', *(f'{g("short_found", n).mean():.2f}' for n in FINDS))
print('  minus perfect judge who does not prove (g/p only):', *(f(g('short', n) - col('g')) for n in FINDS), '| worlds where the short check is cheaper, after 30:', int((g('short', 30) < col('g')).sum()))
print('  perfect judge + learned list walked on true ones:', f(col('g') + g('short_steps', 30)))
print('  then every accepted pair proved:', *(f(g('short_then_proof', n)) for n in FINDS), '| minus experienced judge alone', *(f(g('short_then_proof', n) - g('experienced', n)) for n in FINDS)); print('  proved, minus perfect judge', *(f(g('short_then_proof', n) - col('floor')) for n in FINDS))
fr = lambda n, X=Z: np.array([z['out']['fresh', n].mean(0) for z in X])
for n in FINDS:
    A, B = fr(n), fr(n, Y); wn = g('short_wrong', n); r0 = next(i for i in range(40) if A[:, i, 1].mean() <= wn.mean()); wy = np.mean([z['out']['short_wrong', n].mean() for z in Y]); r1 = next(i for i in range(40) if B[:, i, 1].mean() <= wy)
    each = [next((i for i in range(40) if A[j, i, 1] <= wn[j]), 39) for j in range(12)]
    print(f'  RIVAL fresh random assignments, same judge, after {n}: one number for all worlds r={r0 + 1}: {A[:, r0, 0].mean():.3f}, wrong {A[:, r0, 1].mean():.3f}, minus learned {f(A[:, r0, 0] - g("short", n))}; number taken from practice r={r1 + 1}: {A[:, r1, 0].mean():.3f}, wrong {A[:, r1, 1].mean():.3f}; same error in each world: {f(np.array([A[j, e, 0] for j, e in enumerate(each)]) - g("short", n))}, r {[e + 1 for e in each]}')
print('  RIVAL without any judge or learning, r = 5, 10, 20, 40: price, wrong', *(f"{np.mean([z['fresh_all'][i - 1, 0] for z in Z]):.3f}, {np.mean([z['fresh_all'][i - 1, 1] for z in Z]):.3f};" for i in (5, 10, 20, 40)))
print('WHEN DOES A WRONG FIND COST TOO MUCH (after 30): price of one wrong find, in units of a find without judge, at which it equals experienced judge with proof / perfect judge with proof')
e = g('short_wrong', 30); od = (e / (1 - e)).mean(); b = col('base'); print(f"  {((g('experienced', 30) - g('short', 30)).mean()) / od:.1f} / {((col('floor') - g('short', 30)).mean()) / od:.1f}; in proofs: {((g('experienced', 30) - g('short', 30)) * b / col('N')).mean() / od:.1f} / {((col('floor') - g('short', 30)) * b / col('N')).mean() / od:.1f}")
print('ERROR LAW: slip of false pairs against s/F')
for k in ('slip', 'slip_newpair', 'slip_newterms'): print(f'  {k:<14}', *(f"{np.nanmean([(z['out'][k, n]).mean() for z in Z]) / np.mean([(z['out']['s', n] / z['out']['F', n]).mean() for z in Z]):.2f}" for n in FINDS), ' mean slip', *(f"{np.nanmean([(z['out'][k, n]).mean() for z in Z]):.5f}" for n in FINDS))
print('  share of test pairs new, with new terms', *(f"{np.mean([z['out']['share_newpair', n].mean() for z in Z]):.2f}/{np.mean([z['out']['share_newterms', n].mean() for z in Z]):.2f}" for n in FINDS))
w = {n: g('wrong', n) for n in FINDS}; s = {n: g('s', n) for n in FINDS}; print('  wrong', *(f'{w[n].mean():.3f}' for n in FINDS), 's', *(f'{s[n].mean():.2f}' for n in FINDS), ' n x wrong/(1-wrong) of the mean', *(f'{n * w[n].mean() / (1 - w[n].mean()):.2f}' for n in FINDS))
W = np.array([[z['out']['wrong', n].mean() for n in FINDS] for z in Z]); S = np.array([[z['out']['s', n].mean() for n in FINDS] for z in Z]); n = np.array(FINDS)
rules = {'s/(s+n)': S / (S + n), '1/(1+n)': np.ones((12, 1)) / (1 + n), 's/(2n)': np.minimum(S / 2 / n, 1), 's/(s+2n)': S / (S + 2 * n), '3.1/(3.1+n) from practice': np.ones((12, 1)) * 3.1 / (3.1 + n), '3/(3+n)': np.ones((12, 1)) * 3 / (3 + n)}
yw = np.array([[z['out']['wrong', k].mean() for k in FINDS] for z in Y]).mean(0); print('  practice worlds: n x odds', np.round(n * yw / (1 - yw), 2))
for k, v in rules.items(): rt = W.mean(0) / v.mean(0); print(f'  {k:<28} found/foretold', np.round(rt, 2), '| in the registered band .4 to 1.1 at 10, 30, 100:', bool(((rt[1:] > .4) & (rt[1:] < 1.1)).all()), '| mean |log ratio| over worlds', round(float(np.nanmean(np.abs(np.log(np.maximum(W[:, 1:], 1e-3) / v[:, 1:])))), 2))
ok = [c for c in np.arange(.5, 30, .1) if all(.4 < W.mean(0)[i] / (c / (c + n[i])) < 1.1 for i in (1, 2, 3))]; print(f'  constants c for which c/(c+n) passes the registered band: {ok[0]:.1f} to {ok[-1]:.1f}')
c1 = np.corrcoef(S[:, 1:].ravel() / 1, (n * W / (1 - W))[:, 1:].ravel())[0, 1]; print('  between worlds: correlation of list length with n x odds at 10, 30, 100:', *(f'{np.corrcoef(S[:, i], (n * W / (1 - W))[:, i])[0, 1]:.2f}' for i in (1, 2, 3)))
