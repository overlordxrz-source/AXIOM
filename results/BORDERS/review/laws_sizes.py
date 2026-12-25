"""Second question of the review: are the 'small tables' small? Table sizes are read from the names of the entries (they spell the table out).
python3 -I results/BORDERS/review/laws_sizes.py scratch/laws/full_entries.json"""
exec(open('/Users/overlord/Projects/AXIOM/results/BORDERS/review/laws_review.py').read().split('def report(')[0])
def size(e):
    nm = e['name']; q = re.search(r'\[\[([^\]]*)', nm)
    if q: return len(q[1].split(','))
    q = re.search(r'% (\d+)', nm); return int(q[1]) if q and 'FinitePoly' in nm else None
M = close(imp); E = []
for e in d:
    v = e['variant'].get('facts')
    if not v or not e['proven']: continue
    s = [i for i in map(num, v['satisfied']) if i < n]; r = [i for i in map(num, v['refuted']) if i < n]
    E.append((e['filename'][len('equational_theories/'):-5], size(e), v['finite'], s, r))
f4 = [x for x in E if x[0].startswith('Generated/All4x4Tables')]
print("folder All4x4Tables:", len(f4), 'tables, of these with more than 4 places', sum(x[1] > 4 for x in f4), ', more than 5', sum(x[1] > 5 for x in f4), ', largest', max(x[1] for x in f4))
print('entries marked finite whose size cannot be read:', collections.Counter(x[0] for x in E if x[2] and x[1] is None))
for mirror in (False, True):
    def sp(xs):
        fs = [(x[3], x[4]) for x in xs]
        if mirror: fs += [([D[i] for i in s], [D[i] for i in r]) for s, r in fs]
        return spread(M, fs) if fs else np.zeros((n, n), bool)
    print('\nmirror images', mirror)
    allr = sp(E); old = sp([x for x in E if x[0].startswith(SMALL)])
    for k in (4, 5, 8):
        small = sp([x for x in E if x[1] and x[1] <= k] + [x for x in E if x[0] == 'SmallMagmas']); rem = allr & ~small
        P = collections.defaultdict(list)
        for x in E:
            if x[1] and x[1] <= k or x[0] == 'SmallMagmas': continue
            P['larger tables spelled out' if x[1] else group(x[0], 'rule')].append(x)
        R = {g: sp(v) & rem for g, v in P.items()}; cnt = sum(m.astype(np.int16) for m in R.values())
        rows = sorted(((int((m & (cnt == 1)).sum()), int(m.sum()), g) for g, m in R.items()), reverse=True); rows = [r for r in rows if r[1]]
        P2 = collections.Counter()
        print('small = every table with at most %d places, whatever the folder: refutes %d, remainder %d | U %d N %d (rule grouping): %s' % (k, small.sum(), rem.sum(), len(rows), sum(r[0] > 0 for r in rows), '; '.join('%s %d/%d' % (g, a, b) for a, b, g in rows)))
    fin = sp([x for x in E if x[2]]); print('refuted by some table marked finite', int(fin.sum()), '| refuted, but by no table marked finite', int((allr & ~fin).sum()))
    b4 = sp([x for x in f4 if x[1] <= 4]); print("pairs in their 'small tables' bucket that need a table with more than 4 places from that folder:", int((old & ~b4 & ~sp([x for x in E if x[0] == 'SmallMagmas'])).sum()))
