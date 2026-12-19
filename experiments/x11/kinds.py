"""X11 pool of 16 kinds of surface: the 8 X10 training kinds and the 8 spent X10 blind kinds, plus `endless`, a generator of composed surfaces.
endless(rng) draws the whole recipe anew each time (mixing, channel layout, shape of the response, read-out), so practically no two calls give the same kind."""
import sys, numpy as np
sys.path.insert(0, 'experiments/x10'); import x10 as E
L = E.L; KINDS = dict(E.KINDS, **E.blind().FORMATS)
SH = (np.tanh, lambda z: np.exp(-z ** 2), np.sin, lambda z: np.exp(np.clip(z, -4, 2.5)), lambda z: z ** 2, np.abs, lambda z: 1 / (1 + z ** 2), lambda z: np.maximum(z, 0), lambda z: z)
def part(r):
    """one layer: channels lie on a 1-D or 2-D grid or have free parameters; a, b, c (a random order of the attributes, sometimes mixed) set offset, scale and height"""
    R = np.eye(3)[r.permutation(3)] * r.choice([-1, 1], 3)[:, None]
    if r.random() < .5: R = R + r.normal(0, r.uniform(.1, .7), (3, 3))
    lay = r.integers(3); t = np.linspace(-1, 1, L)[None] if lay == 0 else (lambda g: g[0] * np.cos(q := r.uniform(0, 6.3)) + g[1] * np.sin(q))(np.stack([np.repeat(np.linspace(-1, 1, 4), 6), np.tile(np.linspace(-1, 1, 6), 4)]))[None] if lay == 1 else r.uniform(-1, 1, (1, L))
    s0, s1, o0, o1 = r.uniform(.5, 4), r.uniform(0, 2), r.uniform(-1, 1), r.uniform(.5, 3); h0, h1 = r.uniform(.2, 1), r.uniform(0, 2); g = SH[r.integers(len(SH))]; free = r.normal(0, r.uniform(0, 1.2), (3, L)) if r.random() < .5 else np.zeros((3, L)); ex = r.random() < .3
    def f(x):
        z = (x - .5) * 2 @ R.T; a, b, c = z[:, [0]], z[:, [1]], z[:, [2]]; w = s0 * (np.exp(s1 * b / 2)) * (t - o0 * .5 - o1 * a / 3) + z @ free; v = g(w) * (h0 + h1 * (c + 1) / 2); return v + (c * t if ex else 0)
    return f
def endless(r):
    n = r.integers(1, 4); P = [part(r) for _ in range(n)]; m = r.integers(3); p = r.permutation(L) if r.random() < .3 else np.arange(L); A = r.normal(0, 1, (L, L)) / L ** .5 if r.random() < .25 else None; B = r.normal(0, r.uniform(.05, .4), (3, L)); q = r.random() < .15
    def f(x):
        v = [g(x) for g in P]; o = v[0]
        for k in v[1:]: o = o * k if m == 0 else o + k if m == 1 else np.maximum(o, k)
        o = o + x @ B
        if A is not None: o = o @ A
        if q: o = np.rint(o * 6) / 6
        return o[:, p]
    return f
