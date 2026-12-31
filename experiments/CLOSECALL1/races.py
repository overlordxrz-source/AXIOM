"""CLOSECALL1, step 1. Six races between two ways on 512-byte pieces of large installed system files.
python races.py practice|deciding OUT.npz      practice and deciding fields share no file kind. Prints no result, only how many files.
Of each file 200 places are drawn by its name's hash; for every race the piece gives one number x (how much dearer the first way is). Four further places are only looked at (traits)."""
import os, sys, zlib, heapq, hashlib, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'SWITCH1'))
from choices import ROOTS, SKIP
SETS = {'practice': dict(programs=('.dll', '.exe'), python=('.py',), web=('.html',), sounds=('.wav',), setup_binary=('.pnf',), tables=('.txt', '.json', '.csv')),
        'deciding': dict(bytecode=('.pyc',), certificates=('.cat',), language=('.mui',), headers=('.h',), setup=('.inf',), scripts=('.js',), icons=('.mun',), fonts=('.ttf', '.fon', '.otf'), letters=('.nls',), licences=('.xrm-ms',),
                         descriptions=('.mof', '.mfl'), testtables=('.dectest',), pictures=('.png', '.cur', '.ico'), packs=('.pak',), policies=('.adml', '.admx', '.xml', '.cdxml', '.ps1xml'))}
RACES = ('pack', 'sort', 'guess', 'reorder', 'store', 'repeat'); PIECE, PLACES, LOOKS, CAP = 512, 200, 4, 100
def huff(z):
    c = np.bincount(z); h = c[c > 0].tolist(); n = len(h); t = 0; heapq.heapify(h)
    if n == 1: return PIECE
    while len(h) > 1: x = heapq.heappop(h) + heapq.heappop(h); t += x; heapq.heappush(h, x)
    return t + 12 * n
def bits(v): return np.ceil(np.log2(np.abs(v) + 1)).sum()
def race(b):
    z = np.frombuffer(b, np.uint8); u = np.frombuffer(b, '<u2').astype(int); s = z.tolist()
    pack = 8 * len(zlib.compress(b, 9)) / huff(z)                                         # pack by repeats against pack by letter counts
    inv = int(np.triu(u[:, None] > u[None, :], 1).sum())                                  # sort 256 numbers by insertion (moves), against a fixed number of tests
    nxt, cnt, one, two = {}, {}, 0, 0; best = None                                        # guess the next letter: what followed the last one before, against the commonest so far
    for i, x in enumerate(s):
        if i: one += nxt.get(s[i - 1]) == x; two += best == x; nxt[s[i - 1]] = x
        cnt[x] = cnt.get(x, 0) + 1
        if best is None or cnt[x] > cnt[best]: best = x
    fix, mv, F, M = [], [], 0, 0                                                          # find letters in a list: order of arrival against move to front
    for x in s:
        if x in mv: F += fix.index(x) + 1; j = mv.index(x); M += j + 1; mv.insert(0, mv.pop(j))
        else: F += len(fix) + 1; M += len(mv) + 1; fix.append(x); mv.insert(0, x)
    store = bits(np.diff(u)) - bits(u[1:])                                                # store numbers as steps against as they are
    seen, rep = set(), 256                                                                # first number seen before: how far a scan with memory runs, against sorting all
    for i, x in enumerate(u.tolist()):
        if x in seen: rep = i; break
        seen.add(x)
    return pack, inv, two - one, M / F, store, rep
def traits(ps):
    T = []
    for b in ps:
        z = np.frombuffer(b, np.uint8).astype(int); p = np.bincount(z, minlength=256) / len(z); q = p[p > 0]; d = np.diff(z)
        T.append((np.mean(z > 127), p[0], np.mean((z > 64) & (z < 123)), np.mean((z == 32) | (z == 10) | (z == 13)), len(q), -(q * np.log2(q)).sum(), p.max(), np.mean(d == 0), np.mean(z[2:] == z[:-2]), np.mean(z[4:] == z[:-4]), np.mean(np.abs(d)) / 85, np.mean(z)))
    T = np.array(T); return np.concatenate([T.mean(0), T.std(0)])
def one(a):
    f, p = a
    try: raw = open(p, 'rb').read(8_000_000)
    except OSError: return None
    if len(raw) < 20000: return None
    r = np.random.default_rng(int(hashlib.sha256(os.path.basename(p).lower().encode()).hexdigest()[:12], 16)); at = r.integers(0, len(raw) - PIECE, PLACES + LOOKS)
    P = [raw[o:o + PIECE] for o in at]; return f, hashlib.sha256(raw).hexdigest(), np.array([race(b) for b in P[:PLACES]], np.float32), np.append(traits(P[PLACES:]), np.log2(len(raw)))
if __name__ == '__main__':
    t0 = time.time(); S = SETS[sys.argv[1]]; back = {e: f for f, es in S.items() for e in es}; L = {}
    for R in ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for n in fs:
                e = os.path.splitext(n)[1].lower()
                if e in back: L.setdefault(back[e], {}).setdefault(hashlib.sha256(('c' + n.lower()).encode()).hexdigest(), os.path.join(d, n))
    jobs = [(f, p) for f, m in sorted(L.items()) for _, p in [(h, m[h]) for h in sorted(m) if 20000 <= os.path.getsize(m[h]) < 8e6][:CAP + 30]]
    with Pool(6) as P: got = [g for g in P.imap(one, jobs, 4) if g]
    seen, n, keep = set(), {}, []
    for g in got:
        if g[1] in seen or n.get(g[0], 0) >= CAP: continue
        seen.add(g[1]); n[g[0]] = n.get(g[0], 0) + 1; keep.append(g)
    np.savez_compressed(sys.argv[2], field=np.array([g[0] for g in keep]), x=np.stack([g[2] for g in keep]), t=np.stack([g[3] for g in keep])); print(sys.argv[1], 'files', n, f'{time.time() - t0:.0f} s')
