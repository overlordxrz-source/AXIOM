"""Gate C: paired comparisons left out of gate_c.py: M against untranslated, wrong, and a mixture with L doubled (a fourth place without new information). gate_c_pairs.py X18_PLACES PREFIX FAMILY"""
src = open('experiments/loop3/gate_c.py').read(); exec(src[:src.index('for m in (16, 32, 64):')]); out = []
for m in (16, 32, 64):
    ok = lambda b: (b <= np.log2(m) + 1e-9) * 1.; F = {k: ok(last([A[:, 0], A[:, 1], A[:, 2], z])) for k, z in Z.items()}; F['L doubled'] = ok(dup); line = f'first {m}: C, S, L {ok(base).mean():.1%}; '
    for k in ('same', 'wrong', 'L doubled'): e = F['M'] - F[k]; lo, hi = boot(e, fl); line += f'M minus {k} {e.mean():+.1%} [{lo:+.1%}, {hi:+.1%}]; '
    e = F['L doubled'] - ok(base); say(line + f'L doubled minus C, S, L {e.mean():+.1%}')
open(f'results/LOOP3/gate_c_pairs_{g}.txt', 'w').write('\n'.join(out) + '\n')
