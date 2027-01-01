"""TWOPROOFS: pairs of proofs of one statement. Step 1 of the plan (and 2, 3 if there are enough). Usage: count.py two.tsv"""
import sys, collections as C
R = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8')]
R.sort(key=lambda r: (int(r[0]), r[2]))
ix = {r[2]: i for i, r in enumerate(R)}; own = [r[3] == 'false' for r in R]; raw = [[ix[c] for c in r[6].split(',') if c in ix] for r in R]
size = [int(r[5]) for r in R]; st = [int(r[4]) for r in R]; mod = [r[1] for r in R]
# look through helpers made by Lean
def through(i):
    out, seen, q, sz = set(), set(), list(raw[i]), size[i]
    while q:
        j = q.pop()
        if j in seen: continue
        seen.add(j)
        if own[j]: out.add(j)
        else: q += raw[j]; sz += size[j]
    return out, sz
T = {i: through(i) for i in range(len(R)) if own[i]}; cite = {i: t[0] - {i} for i, t in T.items()}; cost = {i: t[1] for i, t in T.items()}
memo = {}
def clo(i):
    if i in memo: return memo[i]
    seen, q = set(), list(cite[i])
    while q:
        j = q.pop()
        if j not in seen: seen.add(j); q += cite[j] - seen
    memo[i] = seen; return seen
if __name__ == '__main__':
    print(len(R), 'theorems,', len(T), 'named by people')
    G = C.defaultdict(list)
    for i in T: G[st[i]].append(i)
    G = {k: v for k, v in G.items() if len(v) > 1}; print(len(G), 'statements with two or more named theorems')
    out = C.Counter(); P = []
    for v in G.values():
        best = None; why = C.Counter()
        for x in range(len(v)):
            for y in range(x + 1, len(v)):
                a, b = v[x], v[y]; A, B = cite[a], cite[b]
                if a in clo(b) or b in clo(a): why['one rests on the other'] += 1
                elif not A and not B: why['both cite nothing'] += 1
                elif len(A & B) > .8 * len(A | B): why['same facts cited'] += 1
                elif best is None: best = (a, b)
        if best: P.append(best); out['USABLE'] += 1
        else: out[why.most_common(1)[0][0]] += 1
    print(dict(out)); print('usable pairs', len(P), 'limit 200:', 'GO ON' if len(P) >= 200 else 'STOP')
    print('by folder', C.Counter('.'.join(mod[a].split('.')[:3]) for a, b in P).most_common(12)); print('same file', sum(mod[a] == mod[b] for a, b in P))
