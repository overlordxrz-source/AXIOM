"""C6. Does knowing a schema make an unfamiliar domain cheap, when it is not said which new variable plays which old role?
30 bits; k of them, hidden, play the k roles of a KNOWN formula. Learners see random labelled examples only.
  parity k:    x1 x2 ... xk                      (nothing shows until all roles are right: one step of size k)
  staircase k: x1 + x1x2 + ... + x1...xk         (each role shows once the earlier ones are right: k steps of size 1)
Learners, same data stream (512 fresh examples a step) and square loss, solved = held-out explained variance >= .95, cap 3000 steps:
  binder:  is given the formula exactly and learns only the assignment (k x 30 weights), best of 6 settings (free or softmax weights, three rates): favoured on purpose
  scratch: an ordinary network, 256 hidden units, told nothing
  algebra: parity only, linear equations mod 2 from 45 examples (a different operation, not more knowledge of the domain)
Known: with a known k-parity and unknown places, all C(30,k) candidates are mutually uncorrelated, so learners that use only averages over examples get no hint from near misses (statistical-query lower bound, Kearns; Blum and others). C(30,6) = 593,775. Bits needed: about 19.
Claim under test (mine): knowing the schema does not remove this step; only partial evidence, a partly known assignment, or a new operation does.
Forecast: binder solves parity 2 in all seeds (.8); binder fails parity 5 and 6 in at least 5 of 6 runs (.75); scratch solves parity 4 in all seeds (.85); binder solves staircase 6 in all seeds (.7); algebra solves everything (.95).
Against the claim: binder at least 5 times faster than scratch on parity 5 or 6 in most seeds (.1)."""
import torch, json, time
torch.set_num_threads(1); N, BS, CAP = 30, 512, 3000
form = dict(parity=lambda z: z.prod(1), stair=lambda z: z.cumprod(1).sum(1) / z.shape[1] ** .5)
draw = lambda g, m: (torch.randint(0, 2, (m, N), generator=g) * 2 - 1).float()
def train(par, out, kind, S, seed, lr):
    g = torch.Generator().manual_seed(9000 + seed); T = draw(g, 2048); f = form[kind]; yt = f(T[:, S]); opt = torch.optim.Adam(par, lr)
    for k in range(1, CAP + 1):
        x = draw(g, BS); loss = ((out(x) - f(x[:, S])) ** 2).mean(); opt.zero_grad(); loss.backward(); opt.step()
        if k % 50 == 0:
            with torch.no_grad(): r = 1 - float(((out(T) - yt) ** 2).mean() / yt.var())
            if r >= .95: return k
    return None
def binder(kind, S, seed):
    best = None
    for soft in (0, 1):
        for lr in (3e-3, 1e-2, 1e-1):
            torch.manual_seed(seed * 10 + soft); W = (torch.randn(len(S), N) * (1. if soft else N ** -.5)).requires_grad_(True)
            k = train([W], lambda x: form[kind](x @ (W.softmax(1) if soft else W).T), kind, S, seed, lr); best = min([v for v in (best, k) if v], default=None)
    return best
def scratch(kind, S, seed):
    torch.manual_seed(seed); m = torch.nn.Sequential(torch.nn.Linear(N, 256), torch.nn.ReLU(), torch.nn.Linear(256, 1)); return train(m.parameters(), lambda x: m(x)[:, 0], kind, S, seed, 3e-3)
def algebra(S, seed, m=45):
    g = torch.Generator().manual_seed(seed); x = draw(g, m); rows = [int(''.join('1' if v < 0 else '0' for v in r) + ('1' if p < 0 else '0'), 2) for r, p in zip(x.tolist(), x[:, S].prod(1).tolist())]; piv = {}
    for r in rows:
        for b in range(N, 0, -1):
            if r >> b & 1:
                if b in piv: r ^= piv[b]
                else: piv[b] = r; break
    if len(piv) < N: return False
    sol = 0
    for b in sorted(piv): v = piv[b]; sol |= ((v & 1) ^ (bin((v >> 1) & (sol >> 1) & ~(1 << (b - 1))).count('1') & 1)) << b
    return sorted(N - b for b in range(1, N + 1) if sol >> b & 1) == sorted(S)
t = time.time()
with open('results/ASSESS/c6.txt', 'x') as fo:
    for kind, ks in (('parity', (2, 3, 4, 5, 6)), ('stair', (4, 6))):
        for k in ks:
            r = dict(kind=kind, k=k, binder=[], scratch=[], algebra=[])
            for seed in range(3): S = torch.randperm(N, generator=torch.Generator().manual_seed(77 * k + seed))[:k].tolist(); r['binder'].append(binder(kind, S, seed)); r['scratch'].append(scratch(kind, S, seed)); r['algebra'].append(algebra(S, seed) if kind == 'parity' else None)
            r['sec'] = round(time.time() - t); fo.write(json.dumps(r) + '\n'); fo.flush(); print(json.dumps(r), flush=True)
