"""Disguised copies (exploratory; asked for in the owner's handoff of 23 December). Two machines are copies if, from some step on, they read, write and move alike for ever. Here: the same sequence of (read, written, direction) over 400 steps, after skipping at most 40 first steps of either; mirrored moves count as equal.
How many of the held-out machines that no stored automaton proves have such a copy among the training machines? And how many different behaviours are there at all?"""
import sys, numpy as np, collections, hashlib, random; sys.path.insert(0, 'experiments/never'); import never as N
T, SK = 440, 40
def trace(tr):
    tape, p, q, out = collections.defaultdict(int), 0, 0, bytearray()
    for _ in range(T): s = tape[p]; x = int(tr[2 * q + s]); w, r = x & 1, x >> 1 & 1; out.append(s | w << 1 | r << 2); tape[p] = w; p += 1 if r else -1; q = x >> 2
    return bytes(out)
MIR = bytes.maketrans(bytes(range(8)), bytes([v ^ 4 for v in range(8)])); h = lambda b: hashlib.blake2b(b, digest_size=8).digest()
def keys(tr, skips): t = trace(tr); return {h(x[k:k + T - SK]) for x in (t, t.translate(MIR)) for k in skips}
H, br, need, d = [], [], [], []; got = set()
for f in sys.argv[1:]:
    z = np.load(f); new = ~np.isin(z['branch'], list(got)); H.append(z['m'][new]); br.append(z['branch'][new]); need.append(z['need'][new]); d.append(z['d'][new]); got |= set(z['branch'].tolist())
H, br, need, d = map(np.concatenate, (H, br, need, d)); u = np.random.default_rng(3).permutation(np.unique(br)); tr = np.isin(br, u[:len(u) // 2]); hard = (need >= 5) & (need <= 7); I, J = np.where(tr & hard)[0], np.where(~tr & hard)[0]
have = set()
for i in I: have |= keys(H[i], range(0, SK + 1))
hit = np.array([bool(keys(H[j], range(0, SK + 1)) & have) for j in J]); print(f'machines needing 5 to 7 classes: training {len(I)}, held out {len(J)}; held out with a copy in training {hit.sum()} ({hit.mean():.3f})')
fill = lambda row, K: np.where(row[:2 * K] < 0, 0, row[:2 * K]).astype(np.uint8); S = {tuple(fill(d[i], need[i]).tolist()) for i in np.where(tr & (need <= 7))[0]}; by = collections.defaultdict(list); [by[len(a) // 2].append(a) for a in S]; op = np.ones(len(J), bool)
for k in by:
    for sd in (0, 1):
        for a in range(0, len(by[k]), 200):
            w = np.where(op)[0]
            if len(w): op[w[N.check(H[J[w]], np.array(by[k][a:a + 200], np.uint8), sd)[0].any(1)]] = False
print(f'of the {op.sum()} that no stored automaton proves: with a copy {hit[op].sum()}; of the {(~op).sum()} others: {hit[~op].sum()} ({hit[~op].mean():.3f})')
first = collections.Counter(min(keys(H[j], range(0, SK + 1))) for j in J[op]); print('different behaviours among the machines nothing stored proves: about', len(first), 'largest groups', [v for _, v in first.most_common(8)])
i = I[0]; t = trace(H[i]); print('control: a machine is found as its own copy', bool(keys(H[i], range(0, SK + 1)) & have))
