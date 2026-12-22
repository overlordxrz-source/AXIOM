"""C3. When can solved problems make an unfamiliar problem easier? A staircase of problems whose answers are statistically independent of each other. Known effect (staircase/curriculum results for parities); here as a positive control for H3-See's testbeds.
30 random bits; problem k asks for the parity of a hidden set S_k. Learner: a fresh small network per problem, on the bits plus the outputs of the networks it already has. Fresh samples throughout, held-out accuracy on 4,096 new inputs, solved = 95%.
Arms: scratch on each size; `ladder` S_2 < S_3 < ... < S_8 (each adds one bit); `unrelated` the same sizes on other bits, then the last target; `missing` only S_2 is known, then S_8. Budget per problem 3,000 steps of 512.
Forecast (3 seeds): scratch solves size 2 always and size 6, 8 never (.9); ladder solves all seven (.85) with no growth beyond a factor 3 from first to last (.6); unrelated and missing never solve size 8 (.95).
(First version crashed before any result: a stored network called itself. Fixed; forecasts unchanged.)"""
import sys, json, time, numpy as np, torch
torch.set_num_threads(1); N, CAP, BS = 30, 3000, 512
def draw(g, n): return (torch.randint(0, 2, (n, N), generator=g) * 2 - 1).float()
def feats(x, lib):
    """the bits, then the output of every stored network in turn; network k sees the bits and the first k outputs"""
    z = x
    for f in lib: z = torch.cat([z, torch.tanh(f(z))], 1)
    return z
def solve(S, lib, g, seed, cap=CAP):
    torch.manual_seed(seed); m = torch.nn.Sequential(torch.nn.Linear(N + len(lib), 256), torch.nn.ReLU(), torch.nn.Linear(256, 1)); opt = torch.optim.Adam(m.parameters(), 3e-3); T = draw(g, 4096); yt = T[:, S].prod(1)
    with torch.no_grad(): Tt = feats(T, lib)
    for k in range(1, cap + 1):
        with torch.no_grad(): x = draw(g, BS); z = feats(x, lib)
        loss = torch.nn.functional.softplus(-m(z)[:, 0] * x[:, S].prod(1)).mean(); opt.zero_grad(); loss.backward(); opt.step()
        if k % 50 == 0:
            with torch.no_grad(): acc = float(((m(Tt)[:, 0] > 0) == (yt > 0)).float().mean())
            if acc >= .95: break
    for p in m.parameters(): p.requires_grad_(False)
    return m, k, acc
def lad(sets, g, seed):
    lib, out = [], []
    for i, S in enumerate(sets):
        f, k, a = solve(S, lib, g, seed * 100 + i); out.append((len(S), k, round(a, 3)))
        if a < .95: break
        lib.append(f)
    return lib, out
R = []
for s in range(3):
    g = torch.Generator().manual_seed(900 + s); p = np.random.default_rng(s).permutation(N); A, U = [p[:k].copy() for k in range(2, 9)], [p[10:10 + k].copy() for k in range(2, 9)]; t = time.time(); r = dict(seed=s)
    r['ladder'] = lad(A, g, s)[1]; lib, o = lad(U, g, s + 10); r['unrelated'] = o; _, k, a = solve(A[-1], lib, g, s + 50); r['unrelated_then_8'] = (k, round(a, 3)); lib, _ = lad(A[:1], g, s + 20); _, k, a = solve(A[-1], lib, g, s + 60); r['missing_then_8'] = (k, round(a, 3))
    r['scratch'] = {len(S): (lambda q: (q[1], round(q[2], 3)))(solve(S, [], g, s + 70)) for S in (A[0], A[1], A[2], A[4], A[6])}; r['sec'] = round(time.time() - t); R.append(r); print(json.dumps(r), flush=True)
json.dump(R, open('results/ASSESS/c3.json', 'w'))
