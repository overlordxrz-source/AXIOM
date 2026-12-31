"""A small network that scores a question from its nine traits; trained on states of given problems to lose little."""
import numpy as np, torch
torch.set_num_threads(6)


def rows(A):
    T = np.stack(list(A.traits().values()), 2); ok = A.ok[:, :, None]; T = np.where(ok, T, 0)
    top = np.maximum(np.abs(T).max(1, keepdims=True), 1e-12); return np.where(ok, np.concatenate([T, T / top], 2), 0).astype(np.float32)


def sample(A, r, k=300):
    s = np.where(A.live & (A.ok.sum(1) > 1))[0]; p = A.M[s] / A.M[s].sum(); s = r.choice(s, min(k, (p > 0).sum()), replace=False, p=p)
    X, ok, L = rows(A)[s], A.ok[s], A.loss()[s].astype(np.float32); m = 10 - A.n
    return np.pad(X, ((0, 0), (0, m), (0, 0))), np.pad(ok, ((0, 0), (0, m))), np.pad(L, ((0, 0), (0, m)))


def train(data, seed=0, steps=1500):
    X, ok, L = (torch.tensor(np.concatenate(z)) for z in zip(*data)); torch.manual_seed(seed)
    mu, sd = X[ok].mean(0), X[ok].std(0) + 1e-6
    net = torch.nn.Sequential(torch.nn.Linear(X.shape[2], 48), torch.nn.GELU(), torch.nn.Linear(48, 48), torch.nn.GELU(), torch.nn.Linear(48, 1))
    opt = torch.optim.AdamW(net.parameters(), 3e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        i = torch.randint(len(X), (1024,)); s = net((X[i] - mu) / sd)[..., 0].masked_fill(~ok[i], -1e9)
        loss = (torch.softmax(s, 1) * L[i]).sum(1).mean(); opt.zero_grad(); loss.backward(); opt.step(); sch.step()

    def score(A):
        with torch.no_grad(): return net((torch.tensor(rows(A)) - mu) / sd)[..., 0].numpy()
    return score
