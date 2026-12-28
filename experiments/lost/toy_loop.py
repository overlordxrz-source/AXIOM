"""Numbers for research/foundations/DING/REACHED_AND_LOST.md, 6: a small machine that runs one layer block four times, trained only at the end. Its own last layer is asked after every round.
.venv/bin/python toy_loop.py      about a minute"""
import torch, torch.nn as nn, torch.nn.functional as f
torch.set_num_threads(4); R, n, w, T = 10, 6, 24, 4
class Loop(nn.Module):
    def __init__(s): super().__init__(); s.i = nn.Linear(R, w); s.b = nn.Sequential(nn.Linear(w, 48), nn.ReLU(), nn.Linear(48, w)); s.o = nn.Linear(w, n)
    def forward(s, x):
        h = s.i(x); H = []
        for _ in range(T): h = h + s.b(h); H.append(h)
        return H
def refit(m, x, y):
    """last layer alone, to the optimum on answered questions"""
    with torch.no_grad(): h = m(x)[-1].double()
    o = nn.Linear(w, n).double(); o.load_state_dict({k: v.double() for k, v in m.o.state_dict().items()}); q = torch.optim.LBFGS(o.parameters(), max_iter=500, tolerance_grad=1e-9, line_search_fn="strong_wolfe")
    def c(): q.zero_grad(); l = f.cross_entropy(o(h), y); l.backward(); return l
    q.step(c); return o.float()
def table(name, m, o, x, y):
    with torch.no_grad(): H = m(x); p = o(H[-1]).softmax(1); F = p.argmax(1); one = torch.arange(len(y))
    print(f"{name}: right {(F == y).float().mean():.3f}, mean first chance {p.max(1)[0].mean():.3f}")
    for t in range(T - 1):
        with torch.no_grad(): G = m.o(H[t]).argmax(1)
        d = G != F; pg, yg = p[one, G][d].double(), (G == y)[d].double(); v = ((G == y) & d).double() - p[one, G].double() * d; ex = v.mean().item(); se = (v.std() / len(y) ** .5).item(); D = d.double().mean().item()
        l = torch.linspace(-1.5, 1.5, 601).double()[:, None]; k = torch.cat([4 * ex / D * torch.ones(1, 1).double(), l]); eps = max(-((torch.log(1 - pg + pg * e.exp()) - e * yg).sum() / len(y)).item() for e in k)      # best single dial
        print(f"   draft after round {t + 1}: right {(G == y).float().mean():.3f} | changes its mind D {D:.3f} | lost {((G == y) & d).float().mean():.4f}, foretold {(p[one, G] * d).mean():.4f}, excess {ex:+.4f} +- {1.96 * se:.4f} | best dial lowers the log loss by {eps:.6f} (at least {2 * ex * ex / D:.6f} by statement 6), so excess at most {(eps * D / 2) ** .5:.4f}")
if __name__ == "__main__":
    for seed in range(3):
        torch.manual_seed(seed); teach = nn.Sequential(nn.Linear(R, 40), nn.Tanh(), nn.Linear(40, 40), nn.Tanh(), nn.Linear(40, n)); [nn.init.normal_(l.weight, std=1.2 / l.weight.shape[1] ** .5 * 2) for l in teach if isinstance(l, nn.Linear)]
        def ask(N, shift=0.):
            x = torch.randn(N, R) * (1 + shift) + shift
            with torch.no_grad(): z = teach(x); return x, (z / z.std() * 2.5).softmax(1).multinomial(1)[:, 0]
        m = Loop(); q = torch.optim.Adam(m.parameters(), 3e-3)
        for s in range(2500):
            x, y = ask(512); l = f.cross_entropy(m.o(m(x)[-1]), y); q.zero_grad(); l.backward(); q.step()
            if s == 1800: q.param_groups[0]["lr"] = 5e-4
        print(f"--- machine {seed}"); X, Y = ask(200000); A, B = ask(200000, .8); table("questions as in training", m, m.o, X, Y); table("strange questions", m, m.o, A, B); table("strange questions, last layer fitted anew on 200,000 others", m, refit(m, *ask(200000, .8)), A, B)
