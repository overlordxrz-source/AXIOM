"""Twelve blind surface families.  make(rng) -> f,  f(x [n,3]) -> [n,24].  numpy only.

Every instance draws f.roles = rng.permutation(3): roles[k] is the column of x that plays role k.
Inside a family the columns are called p, q, s (roles 0, 1, 2).  See FREEZE.md for the mechanisms.
"""
import numpy as np

TAU = 2 * np.pi
C = 24


def _wrap(rng, build):
    roles = rng.permutation(3)
    core = build(rng)

    def f(x):
        x = np.asarray(x, dtype=float)
        return core(x[:, roles[0]], x[:, roles[1]], x[:, roles[2]])

    f.roles = roles
    return f


def _family(build):
    def make(rng):
        return _wrap(rng, build)
    make.__name__ = build.__name__.strip("_")
    make.__doc__ = build.__doc__
    return make


def _span(rng, lo, hi, width):
    """A random map of (0,1) onto a sub-range of [lo,hi] of relative width in `width`, either direction."""
    w = (hi - lo) * rng.uniform(*width)
    a = rng.uniform(lo, hi - w)
    b = a + w
    if rng.random() < 0.5:
        a, b = b, a
    return lambda t: a + (b - a) * t


# 1 ------------------------------------------------------------------------------------------------
def _kepler_orbit(rng):
    """Sky track of a companion on an eccentric orbit: 12 dates, (east, north) at each."""
    ecc = _span(rng, 0.15, 0.80, (0.75, 1.0))
    peri = _span(rng, 0.0, TAU, (0.25, 0.40))
    logP = _span(rng, 0.0, 0.75, (0.6, 1.0))
    inc, node, M0 = rng.uniform(0.1, 1.0), rng.uniform(0, TAU), rng.uniform(0, TAU)
    size = rng.uniform(2, 9)
    t = np.sort(rng.uniform(0.0, 1.1, 12))
    cn, sn, ci = np.cos(node), np.sin(node), np.cos(inc)

    def core(p, q, s):
        e = ecc(p)[:, None]
        M = M0 + TAU * t * np.exp(-logP(s))[:, None]
        M = np.mod(M + np.pi, TAU) - np.pi
        E = M + 0.85 * e * np.sign(np.sin(M))
        for _ in range(8):                                # Newton on Kepler's equation
            E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
        w = peri(q)[:, None]
        cw, sw = np.cos(w), np.sin(w)
        a, b = X * cw - Y * sw, (X * sw + Y * cw) * ci
        return size * np.concatenate([a * cn - b * sn, a * sn + b * cn], 1)
    return core


# 2 ------------------------------------------------------------------------------------------------
def _camera_pose(rng):
    """A rigid cloud of 12 marked points turned by three angles and seen by a pinhole camera (pixels)."""
    P = rng.normal(size=(12, 3))
    P *= (rng.uniform(0.6, 1.0, 12) / np.sqrt((P ** 2).sum(1)))[:, None]
    ang = [_span(rng, -1.3, 1.3, (0.6, 1.0)) for _ in range(3)]
    depth, focal = rng.uniform(1.8, 3.2), rng.uniform(80, 400)
    cx, cy = rng.uniform(-100, 100, 2)

    def core(p, q, s):
        a, b, c = ang[0](p)[:, None], ang[1](q)[:, None], ang[2](s)[:, None]
        x, y, z = P[:, 0], P[:, 1], P[:, 2]
        x, z = x * np.cos(a) + z * np.sin(a), z * np.cos(a) - x * np.sin(a)
        y, z = y * np.cos(b) - z * np.sin(b), y * np.sin(b) + z * np.cos(b)
        x, y = x * np.cos(c) - y * np.sin(c), x * np.sin(c) + y * np.cos(c)
        d = depth + z
        return np.concatenate([cx + focal * x / d, cy + focal * y / d], 1)
    return core


# 3 ------------------------------------------------------------------------------------------------
def _task_network(rng):
    """Finish times of 24 jobs; each starts when ALL, or when ANY, of its inputs are in (max / min gates)."""
    jobs, first = [], 18
    # for ALL gates and for ANY gates alike, each attribute speeds up about half of the jobs and delays the rest
    sign = np.stack([rng.permutation([1, 1, 1, 1, -1, -1, -1, -1, rng.choice([-1, 1])]) for _ in range(6)]).reshape(2, 3, 9)
    for j in range(C):
        if j < first:                                     # three supplies, one governed by each attribute
            raw, prev, every = [0, 1, 2], [], j % 2 == 0
        else:                                             # one supply and one or two earlier jobs
            raw, prev = [int(rng.integers(3))], rng.choice(j, int(rng.integers(1, 3)), replace=False).tolist()
            every = rng.random() < 0.5
        rate = rng.uniform(7, 14, len(raw))               # days per unit, sooner or later
        rate = rate * (sign[j % 2, :, j // 2] if j < first else rng.choice([-1, 1], len(raw)))
        jobs.append([raw, rate, prev, every, rng.uniform(0.5, 3), None])

    def run(x, plan=None):
        T = []
        for j, job in enumerate(jobs):
            raw, rate, prev, every, dur, lag = job
            arr = [x[k] * r for k, r in zip(raw, rate)] + [T[i] for i in prev]
            if plan is not None:                          # lags make all inputs meet on that job's planned day
                at = np.array([a[j] for a in arr])
                lag = job[5] = plan[j] - at
            g = arr[0] + lag[0]
            for a, l in zip(arr[1:], lag[1:]):
                g = np.maximum(g, a + l) if every else np.minimum(g, a + l)
            T.append(g + dur)
        return np.stack(T, 1)

    run(rng.uniform(0.2, 0.8, (3, C)), plan=np.sort(rng.uniform(10, 60, C)))
    return lambda p, q, s: run((p, q, s))


# 4 ------------------------------------------------------------------------------------------------
def _energy_levels(rng):
    """Sorted levels of eight three-state quantum systems driven by three fields (avoided crossings)."""
    H = rng.normal(size=(8, 4, 6))                        # H0 and one coupling matrix per field
    H[:, :, 2] = -H[:, :, 0] - H[:, :, 1]                 # traceless: level sums carry nothing
    H[:, 0] *= rng.uniform(0.5, 1.0)
    H[:, 1:] *= rng.uniform(1.0, 2.0, (1, 3, 1))
    mid = rng.uniform(0.35, 0.65, 3)
    unit = rng.uniform(1, 20)

    def core(p, q, s):
        m = H[None, :, 0]
        for k, v in enumerate((p, q, s)):
            m = m + (v - mid[k])[:, None, None] * H[None, :, k + 1]
        a, b, c, d, e, g = (m[..., i] for i in range(6))  # diag a,b,c ; off-diag ab=d, ac=e, bc=g
        r = np.sqrt((a * a + b * b + c * c + 2 * (d * d + e * e + g * g)) / 6)
        det = a * (b * c - g * g) - d * (d * c - g * e) + e * (d * g - b * e)
        phi = np.arccos(np.clip(det / (2 * r ** 3), -1, 1)) / 3
        hi, lo = 2 * r * np.cos(phi), 2 * r * np.cos(phi + TAU / 3)
        return unit * np.stack([lo, -hi - lo, hi], 2).reshape(len(p), C)
    return core


# 5 ------------------------------------------------------------------------------------------------
def _flow_network(rng):
    """Pressures at 8 junctions of a leaky pipe network under 3 pumping patterns; three valves vary."""
    N = 8
    order = rng.permutation(N)
    edges = [(int(order[i]), int(order[(i + 1) % N])) for i in range(N)]
    edges += [(int(order[i]), int(order[(i + 4) % N])) for i in range(3)]
    g = np.exp(rng.uniform(-1.2, 0.6, len(edges)))
    valves = rng.choice(N, 3, replace=False)              # three different pipes of the ring
    logv = [_span(rng, -3.5, 3.5, (0.8, 1.0)) for _ in range(3)]
    L0 = np.diag(rng.uniform(0.05, 0.3, N))
    inc = np.zeros((len(edges), N))
    for k, (i, j) in enumerate(edges):
        inc[k, i], inc[k, j] = 1, -1
        if k not in valves:
            L0 = L0 + g[k] * np.outer(inc[k], inc[k])
    out = [np.outer(inc[k], inc[k]) for k in valves]
    Q = np.zeros((N, 3))
    for m, k in enumerate(valves):                        # pattern m pumps across valve m, plus a net inflow
        Q[:, m] = rng.uniform(2, 5) * inc[k] + rng.uniform(0, 0.4, N)

    def core(p, q, s):
        L = np.broadcast_to(L0, (len(p), N, N))
        for k, v in enumerate((p, q, s)):
            L = L + np.exp(logv[k](v))[:, None, None] * out[k]
        h = np.linalg.solve(L, np.broadcast_to(Q, (len(p), N, 3)))
        return h.transpose(0, 2, 1).reshape(len(p), C)
    return core


# 6 ------------------------------------------------------------------------------------------------
def _vernier_dials(rng):
    """24 geared dials, eight on each shaft, each showing only the fraction of its last turn (modulo)."""
    shaft = rng.permutation(np.repeat(np.arange(3), 8))
    turns = rng.uniform(1.1, 2.4, C) * rng.choice([-1, 1], C)
    zero = rng.uniform(0, 1, C)
    full = rng.choice([1.0, 12.0, 60.0, 100.0, 360.0])    # dial marking

    def core(p, q, s):
        return full * np.mod(np.stack([p, q, s], 1)[:, shaft] * turns + zero, 1.0)
    return core


# 7 ------------------------------------------------------------------------------------------------
def _fringe_pattern(rng):
    """Two-beam interference seen by 24 scattered detectors: tilt, tilt and defocus move the fringes."""
    r, th = np.sqrt(rng.uniform(0.02, 1, C)), rng.uniform(0, TAU, C)
    X, Y = r * np.cos(th), r * np.sin(th)
    tx, ty = (_span(rng, -1.6, 1.6, (0.3, 0.55)) for _ in range(2))
    df = _span(rng, -2.0, 2.0, (0.3, 0.55))
    phase = rng.uniform(0.25, 0.75) * np.pi + np.pi * rng.integers(2)   # near quadrature: cosine is even, 0 or pi would fold
    bright, vis = rng.uniform(50, 200) * rng.uniform(0.7, 1.3, C), rng.uniform(0.6, 0.95)

    def core(p, q, s):
        w = tx(p)[:, None] * X + ty(q)[:, None] * Y + df(s)[:, None] * (r * r)
        return bright * (1 + vis * np.cos(TAU * w + phase))
    return core


# 8 ------------------------------------------------------------------------------------------------
def _flood_levels(rng):
    """River levels exceeded once in T years: 24 quantiles of an extreme-value law (place, spread, tail)."""
    place, logsp, tail = _span(rng, 5, 60, (0.3, 0.6)), _span(rng, 1.5, 3.5, (0.6, 1.0)), _span(rng, -0.5, 0.6, (0.8, 1.0))
    pr = np.sort(rng.uniform(0.01, 0.995, C))
    y = np.log(-np.log(pr))                               # minus the Gumbel variate

    def core(p, q, s):
        xi = tail(s)[:, None]
        xi = np.where(np.abs(xi) < 1e-7, 1e-7, xi)
        return place(p)[:, None] + np.exp(logsp(q))[:, None] * np.expm1(-xi * y) / xi
    return core


# 9 ------------------------------------------------------------------------------------------------
def _market_shares(rng):
    """Percent shares of 24 competing brands (they sum to 100) as price level, income and season change."""
    B = rng.uniform(-1.7, 1.7, (C, 3)) * rng.uniform(2.2, 3.5, 3)
    a = rng.normal(size=C) * 0.8
    mid = rng.uniform(0.3, 0.7, 3)

    def core(p, q, s):
        U = a + (p - mid[0])[:, None] * B[:, 0] + (q - mid[1])[:, None] * B[:, 1] + (s - mid[2])[:, None] * B[:, 2]
        W = np.exp(U - U.max(1, keepdims=True))
        return 100 * W / W.sum(1, keepdims=True)
    return core


# 10 -----------------------------------------------------------------------------------------------
def _bouncing_ball(rng):
    """Height of a dropped ball in 24 strobe flashes: drop height, bounciness and gravity vary."""
    h0, rest, grav = _span(rng, 1.0, 4.0, (0.6, 1.0)), _span(rng, 0.55, 0.92, (0.8, 1.0)), _span(rng, 4.0, 16.0, (0.5, 0.9))
    t = 0.15 + rng.uniform(2.0, 2.8) * (np.arange(C) + rng.uniform(0, 1, C)) / C      # uneven strobe
    unit = rng.choice([1.0, 3.281, 100.0])                # metres, feet, centimetres

    def core(p, q, s):
        h, e, g = h0(p)[:, None], rest(q)[:, None], grav(s)[:, None]
        fall, v = np.sqrt(2 * h / g), np.sqrt(2 * h * g)
        y = np.where(t < fall, h - 0.5 * g * t * t, 0.0)
        start = fall
        for _ in range(14):
            v = v * e
            dt = t - start
            y = np.where((dt >= 0) & (dt < 2 * v / g), v * dt - 0.5 * g * dt * dt, y)
            start = start + 2 * v / g
        return unit * np.maximum(y, 0.0)
    return core


# 11 -----------------------------------------------------------------------------------------------
_HKL = np.array([(h, k, l) for h in range(-4, 5) for k in range(0, 4) for l in range(0, 5)
                 if (h, l) != (0, 0) and not (l == 0 and h < 0)], float)


def _bragg_angles(rng):
    """Diffraction angles (degrees) of 24 named reflections of an oblique crystal: two edges and a slant."""
    ea, ec, sl = _span(rng, 3.0, 12, (0.75, 1.0)), _span(rng, 3.0, 12, (0.75, 1.0)), _span(rng, 1.0, 2.3, (0.75, 1.0))
    b, lam = rng.uniform(5, 12), rng.choice([0.71, 1.54, 1.79])

    def rec(p, q, s, H):
        a, c, be = ea(p)[:, None], ec(q)[:, None], sl(s)[:, None]
        h, k, l = H[:, 0], H[:, 1], H[:, 2]
        return ((h / a) ** 2 + (l / c) ** 2 - 2 * h * l * np.cos(be) / (a * c)) / np.sin(be) ** 2 + (k / b) ** 2

    g = np.linspace(0, 1, 5)
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    worst = 0.5 * lam * np.sqrt(rec(G[:, 0], G[:, 1], G[:, 2], _HKL).max(0))
    ok = np.flatnonzero(worst < 0.95)                     # must stay reflectable over the whole range
    H = _HKL[np.sort(rng.choice(ok, C, replace=False))]

    def core(p, q, s):
        return np.degrees(2 * np.arcsin(0.5 * lam * np.sqrt(rec(p, q, s, H))))
    return core


# 12 -----------------------------------------------------------------------------------------------
def _merged_clocks(rng):
    """Times of the first 24 ticks in one unlabelled log fed by three clocks of different speeds."""
    unit = rng.uniform(0.5, 5)
    per = [_span(rng, 1.0, 1.8, (0.8, 1.0)), _span(rng, 2.0, 3.6, (0.8, 1.0)), _span(rng, 4.0, 7.2, (0.8, 1.0))]
    first = rng.uniform(0.2, 1.0, 3)                      # first tick, as a fraction of the period
    n = [np.arange(C), np.arange(16), np.arange(10)]

    def core(p, q, s):
        T = [per[k](v)[:, None] * (first[k] + n[k]) for k, v in enumerate((p, q, s))]
        return unit * np.sort(np.concatenate(T, 1), 1)[:, :C]
    return core


FAMILIES = {b.__name__.strip("_"): _family(b) for b in (
    _kepler_orbit, _camera_pose, _task_network, _energy_levels, _flow_network, _vernier_dials,
    _fringe_pattern, _flood_levels, _market_shares, _bouncing_ball, _bragg_angles, _merged_clocks)}
