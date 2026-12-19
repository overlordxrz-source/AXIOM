"""Training kinds of surface representation for X10. make(rng) -> f: x [n,3] -> r [n,24]. Written before the blind file was read."""
import numpy as np
L = 24; T = np.linspace(0, 1, L)
def linmix(r): A, b = r.normal(size=(3, L)), r.normal(size=L); return lambda x: x @ A + b
def warp(r):                                   # each channel a monotone function of one attribute
    c = r.permutation(np.arange(L) % 3); k = r.integers(4, size=L); s = r.uniform(.5, 3, L) * r.choice([-1, 1], L)
    def f(x): z = x[:, c]; return s * np.where(k == 0, z, np.where(k == 1, np.log(z), np.where(k == 2, z ** 3, np.sqrt(1 - z))))
    return f
def bump(r):                                   # position of a peak on three strips of 8 sensors
    p = r.permutation(3); w = r.uniform(.12, .3, 3); h = r.uniform(.5, 2, 3); g = np.linspace(0, 1, 8)
    return lambda x: np.concatenate([h[j] * np.exp(-(x[:, [p[j]]] - g) ** 2 / (2 * w[j] ** 2)) for j in range(3)], 1)
def therm(r):                                  # soft thermometer code in shuffled order
    c = r.permutation(np.arange(L) % 3); t = r.uniform(0, 1, L); k = r.uniform(4, 10); return lambda x: np.tanh(k * (x[:, c] - t))
def prod(r):                                   # products and ratios of random pairs
    i, j = r.integers(3, size=L), r.integers(3, size=L); q = r.random(L) < .5; i[:3] = [0, 1, 2]; j[:3] = [1, 2, 0]; q[:3] = [True, True, False]
    return lambda x: np.where(q, x[:, i] * x[:, j], x[:, i] / (x[:, j] + .2))
def tanhnet(r):
    A, B, b = r.normal(0, 2, (3, 32)), r.normal(0, .5, (32, L)), r.uniform(-1, 1, 32); return lambda x: np.tanh((x - .5) @ A + b) @ B
def decay(r):                                  # a decay curve: height, rate, floor
    p = r.permutation(3); k = r.uniform(3, 8); return lambda x: (.3 + x[:, [p[0]]]) * np.exp(-k * x[:, [p[1]]] * T) + x[:, [p[2]]]
def quad(r):                                   # random quadratic readings
    A, Q = r.normal(size=(3, L)), r.normal(size=(6, L)) * 1.5; i, j = np.triu_indices(3); return lambda x: (x - .3) @ A + ((x[:, i] - .5) * (x[:, j] - .5) * 2) @ Q
KINDS = dict(linmix=linmix, warp=warp, bump=bump, therm=therm, prod=prod, tanhnet=tanhnet, decay=decay, quad=quad)
