"""Exact best way of asking yes/no questions, for problems on at most 10 questions (NEXTQ).
A problem: W[x] = weight of world x (x = answers as bits, 0 if impossible), F[x] = result number, price 1 per question.
A state = three-valued string (0, 1, 2 = open), number = sum digit*3^i."""
import numpy as np
from functools import lru_cache


@lru_cache(None)
def grid(n):
    s = np.arange(3 ** n); dig = np.stack([(s // 3 ** i) % 3 for i in range(n)], 1); op = dig == 2
    lev = [np.where(op.sum(1) == k)[0] for k in range(n + 1)]
    leaf = np.array([sum(((x >> i) & 1) * 3 ** i for i in range(n)) for x in range(1 << n)])
    return dig, op, lev, leaf


def spread(n, v):
    """v[x, ...] on worlds -> sums over all worlds of every state"""
    dig, op, lev, leaf = grid(n); A = np.zeros((3 ** n,) + v.shape[1:]); A[leaf] = v
    A = A.reshape((3,) * n + v.shape[1:])
    for ax in range(n):
        ix = [slice(None)] * A.ndim; ix[ax] = 2; a = [slice(None)] * A.ndim; a[ax] = 0; b = [slice(None)] * A.ndim; b[ax] = 1
        A[tuple(ix)] = A[tuple(a)] + A[tuple(b)]
    # axis ax has digit of 3^(n-1-ax); sums are symmetric in that, so plain reshape is right
    return A.reshape((3 ** n,) + v.shape[1:])


class Asked:
    def __init__(self, W, F):
        W = np.asarray(W, float); W = W / W.sum(); F = np.unique(np.asarray(F), return_inverse=True)[1]
        self.n = n = int(np.log2(len(W))); L = F.max() + 1; self.W, self.F = W, F
        one = np.zeros((1 << n, L)); one[np.arange(1 << n), F] = W; R = spread(n, one); self.M = M = R.sum(1)
        self.H = np.where(M > 0, xlog(M) - xlog(R).sum(1), 0.0)          # mass times uncertainty of the result
        self.top = R.max(1); self.live = (M > 0) & (M - self.top > 1e-12)   # not settled
        dig, op, lev, leaf = grid(n); p3 = 3 ** np.arange(n); s = np.arange(3 ** n)[:, None]
        self.c0 = np.where(op, s - 2 * p3, 0); self.c1 = np.where(op, s - p3, 0); self.op = op
        self.ok = op & (M[self.c0] > 1e-15) & (M[self.c1] > 1e-15)          # a question worth the name: both answers possible
        # how often the question decides: worlds whose result changes when only this answer changes
        flip = np.stack([W * (F != F[np.arange(1 << n) ^ (1 << i)]) * (W[np.arange(1 << n) ^ (1 << i)] > 0) for i in range(n)], 1)
        self.infl = spread(n, flip)
        self.V = self.best()

    def after(self, v): return v[self.c0] + v[self.c1]

    def best(self):
        V = np.zeros(3 ** self.n); lev = grid(self.n)[2]
        for k in range(1, self.n + 1):
            s = lev[k]; s = s[self.live[s]]
            if len(s): V[s] = self.M[s] + np.where(self.ok[s], V[self.c0[s]] + V[self.c1[s]], np.inf).min(1)
        return V

    def follow(self, score):
        """average price of always asking the open question with the highest score[state, question]"""
        V = np.zeros(3 ** self.n); lev = grid(self.n)[2]; sc = np.where(self.ok, score, -np.inf); q = sc.argmax(1)
        for k in range(1, self.n + 1):
            s = lev[k]; s = s[self.live[s]]
            if len(s): V[s] = self.M[s] + V[self.c0[s, q[s]]] + V[self.c1[s, q[s]]]
        return V[-1]

    def lot(self):
        """average price of asking, each time, one of the questions that can still matter, drawn by lot"""
        V = np.zeros(3 ** self.n); lev = grid(self.n)[2]; use = self.ok & (self.infl > 1e-15); none = ~use.any(1); use[none] = self.ok[none]
        for k in range(1, self.n + 1):
            s = lev[k]; s = s[self.live[s]]
            if len(s): V[s] = self.M[s] + (use[s] * (V[self.c0[s]] + V[self.c1[s]])).sum(1) / use[s].sum(1)
        return V[-1]

    def list_(self, first):
        """one list made at the start from first[question]; questions that cannot matter any more are left out"""
        use = self.ok & (self.infl > 1e-15); return self.follow(np.where(use, 10.0, 0) + first[None, :] / (abs(first).max() + 1e-9))

    def loss(self):
        """extra price of each question in each state, best going on afterwards (per unit of mass)"""
        L = (self.M[:, None] + self.V[self.c0] + self.V[self.c1] - self.V[:, None]) / np.maximum(self.M, 1e-300)[:, None]
        return np.where(self.ok, L, 0)

    def sampled(self, K, r):
        """the measure 'how often does this answer decide', in every state from K worlds drawn from that state"""
        p = np.where(self.ok, self.infl / np.maximum(self.M, 1e-300)[:, None], 0).clip(0, 1); return r.binomial(K, p) / K + 1e-6 * r.random(p.shape)

    def traits(self):
        """one row for each state and question, all from the table of the problem; mass of the state divided out"""
        M = np.maximum(self.M, 1e-300)[:, None]; m0, m1 = self.M[self.c0], self.M[self.c1]
        split = (xlog(self.M)[:, None] - xlog(m0) - xlog(m1)) / M
        gain = (self.H[:, None] - self.after(self.H)) / M
        settled = self.after(np.where(self.live, 0, self.M)) / M
        miss = self.M - self.top; guess = (miss[:, None] - self.after(miss)) / M
        infl = self.infl / M
        tot = self.infl.sum(1); infl_left = (tot[:, None] - self.after(tot)) / M
        g2 = np.where(self.ok & self.live[:, None], gain * M, 0).max(1); look2 = gain + self.after(g2) / M + 1e-6 * gain      # ties: the more telling question first
        s2 = np.where(self.live, np.where(self.ok, settled * M, 0).max(1), self.M); sett2 = self.after(s2) / M + 1e-6 * gain
        rel = (self.ok & (self.infl > 1e-15)).sum(1) * self.M * self.live; left = -self.after(rel) / M
        return dict(split=split, gain=gain, settled=settled, guess=guess, infl=infl, infl_left=infl_left, look2=look2, sett2=sett2, left=left)


def xlog(a): return np.where(a > 0, a * np.log2(np.maximum(a, 1e-300)), 0.0)
