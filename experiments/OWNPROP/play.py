"""The price of finding out a whole state: 1 for each question, 5 for each thing guessed wrong. Ask the most doubtful thing while its doubt is above 1/5, then guess."""
import numpy as np, torch
from net import M
WRONG = 5


def play(p_of, EX, Y):
    st = np.full_like(Y, 2); asked = np.zeros(len(Y)); go = np.ones(len(Y), bool)
    while True:
        p = p_of(EX, st); d = np.where(st == 2, np.minimum(p, 1 - p), -1); j = d.argmax(1); go = d[np.arange(len(Y)), j] > 1 / WRONG
        if not go.any(): break
        i = np.where(go)[0]; st[i, j[i]] = Y[i, j[i]]; asked[i] += 1
    wrong = ((st == 2) & ((p > .5) != Y)).sum(1); return asked + WRONG * wrong, asked, wrong


def by_net(N):
    def f(EX, st):
        with torch.no_grad(): return torch.sigmoid(N(torch.tensor(EX.astype(np.int64)), torch.tensor(st.astype(np.int64)))).numpy()
    return f


def pairs(EX, st):
    """no stock: for each hole the single known thing that tells most in the 8 examples (counts + 1/2)"""
    P = np.zeros(st.shape)
    for b in range(len(st)):
        E, k = EX[b], np.where(st[b] < 2)[0]; base = (E.sum(0) + .5) / (len(E) + 1); best = base.copy()
        for i in k:
            m = E[:, i] == st[b, i]; q = (E[m].sum(0) + .5) / (m.sum() + 1); best = np.where(np.abs(q - .5) > np.abs(best - .5), q, best)
        P[b] = best
    return P


def alone(EX, st): return (EX.sum(1) + .5) / (EX.shape[1] + 1)


def knower(LIB):
    """knows the instance: share among 3,000 states of the same instance that agree with what is known"""
    def f(EX, st):
        P = np.zeros(st.shape)
        for b in range(len(st)):
            k = st[b] < 2; m = (LIB[b][:, k] == st[b][k]).all(1); P[b] = LIB[b][m].mean(0) if m.any() else .5
        return P
    return f
