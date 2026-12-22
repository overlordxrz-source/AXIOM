"""Census of the formula list, before any learner is scored. Forecast: at least 35 of 120 are plain products (.8); after the standard tests at least half need no search or have one remaining variable (.7); fewer than 50 distinct structures remain (.65)."""
import sys; sys.path.insert(0, 'experiments/x17'); from formulas import *; from collections import Counter, defaultdict
r = np.random.default_rng(1); out = []; say = lambda s: (out.append(s), print(s, flush=True)); F = load(); bad = []; rows = []
for nm, e, C in F:
    t = conv(e, C); V = sorted({n.slice.value for n in ast.walk(e) if isinstance(n, ast.Subscript)}); x = {v: r.uniform(.3, .9, 8) for v in V}; a, b = ev(t, x), raw(e, C, x)
    if not np.allclose(np.abs(a), np.abs(b), rtol=1e-7): bad.append(nm)
    u = reduce(t, r); rows.append((nm, len(V), rename(strip(M(1., t[2]))), rename(strip(u)), len(vars_(u)), size(t), size(u), u))
say(f'{len(F)} formulas parsed; my form disagrees with the source at random points for {len(bad)}: {bad}')
mono = [x for x in rows if all(a[0] == 'v' for a, _ in eval(x[2])[1])]; say(f'plain products (found by a log-linear fit, no search): {len(mono)}; distinct after renaming, all formulas: {len({x[2] for x in rows})}')
rest = [x for x in rows if x not in mono]; say(f'others {len(rest)}: remaining variables after the standard tests ' + str(dict(sorted(Counter(x[4] for x in rest).items()))) + f'; distinct reduced formulas {len({x[3] for x in rest})}')
cr = defaultdict(list)
for x in rest: cr[repr(core(eval(x[3])))].append(x)
say(f'distinct cores (every product of plain variables replaced by a hole): {len(cr)}; sizes {sorted(map(len, cr.values()), reverse=True)}')
for k, v in sorted(cr.items(), key=lambda q: -len(q[1])): say(f'  {len(v)}  {show(eval(k))}   e.g. ' + ' | '.join(sorted({show(eval(x[3])) for x in v}))[:230])
open('results/X17/gateA/census.txt', 'w').write('\n'.join(out) + '\n')
