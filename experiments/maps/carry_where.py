"""EXPLORATORY, after the registered reading of MAPS1: where in a life does the bill arise, and does the control show harm? Changes nothing in the arms. python experiments/maps/carry_where.py"""
import glob, collections, numpy as np
D = collections.defaultdict(dict)
for fn in sorted(glob.glob('scratch/maps/carry_*.txt')):
    for l in open(fn):
        x = l.split()
        if x[0] == 'B': D[tuple(x[1:4])].setdefault(x[5], {})[int(x[4])] = list(map(float, x[6:]))
g = np.random.default_rng(1)
print('equal: words and pair give identical bills:', all(D['equal', 'words', h] == D['equal', 'pair', h] for h in ('random', 'exits', 'goal')), '(arm half included)' )
print('equal, every arm except half:', all(D['equal', 'words', h][a] == D['equal', 'pair', h][a] for h in ('random', 'exits', 'goal', 'scrambled') for a in D['equal', 'words', h] if a != 'half'))
for c, d in D.items():
    B = {a: np.array([d[a][i] for i in sorted(d[a])]) for a in d}; n = len(B['fresh']); I = g.integers(0, n, (2000, n))
    print('==', *c)
    for a in ('fresh', 'everything', 'whole', 'parts', 'edit', 'told'):
        if a in B and B[a].sum() > 0: print(f'   {a:10s} mean draws at kind 1..10:', *(f'{v:.0f}' for v in B[a].mean(0)), '| share of the bill at kinds 1-3:', f'{B[a][:, :3].sum() / B[a].sum():.2f}', '| median life', f'{np.median(B[a].sum(1)):.0f}')
    p, w = B['parts'], B['whole']
    for nm, s in (('kinds 3-5', slice(2, 5)), ('kinds 6-10', slice(5, 10))): q = p[:, s].sum(1)[I].mean(1) / w[:, s].sum(1)[I].mean(1); print(f'   parts/whole, {nm}: {p[:, s].sum() / w[:, s].sum():.2f} [{np.percentile(q, 2.5):.2f}, {np.percentile(q, 97.5):.2f}]')
    print('   share of lives in which the bill is below fresh:', ' '.join(f'{a} {np.mean(B[a].sum(1) < B["fresh"].sum(1)):.2f}' for a in ('everything', 'whole', 'parts', 'edit') if a in B and B[a].sum() > 0))
