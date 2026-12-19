"""Blind-authored surface formats and ranking rules (numpy only).

x = (u, v, w), each in (0.05, 0.95).
FORMATS[name](rng) -> f, with f(x [n,3]) -> [n,24], deterministic once made.
RULES[name](x [n,3]) -> [n], lower goes first.
In every format the roles (a, b, c) are a random permutation of (u, v, w),
recorded in f.roles (f.roles[0] is the column of x playing role a, and so on).
"""
import numpy as np

D = 24


def _wrap(rng, g):
    """Permute the attributes at random, then apply g(a, b, c) with [n,1] inputs."""
    roles = rng.permutation(3)

    def f(x):
        x = np.asarray(x, float)
        a, b, c = (x[:, roles[i]][:, None] for i in range(3))
        return g(a, b, c)

    f.roles = tuple(int(r) for r in roles)
    return f


# ---------------------------------------------------------------- formats

def ringdown(rng):
    """Time signal: a struck resonator. Roles: loudness, pitch, damping."""
    t = np.linspace(0.0, 1.0, D)[None, :]
    ph, f0, gain = rng.uniform(0, 2 * np.pi), rng.uniform(0.8, 1.3), rng.uniform(0.8, 1.5)
    f1, hum = rng.uniform(1.8, 2.6), rng.uniform(-0.5, 0.5)

    def g(a, b, c):
        amp = gain * (0.5 + 1.8 * a)
        return hum + amp * np.exp(-(0.3 + 3.0 * c) * t) * np.cos(2 * np.pi * (f0 + f1 * b) * t + ph)
    return _wrap(rng, g)


def spot_image(rng):
    """4 x 6 pixel camera frame of one blurred spot. Roles: column, row, blur."""
    yy, xx = np.mgrid[0:4, 0:6].astype(float)
    xx, yy = xx.ravel()[None, :], yy.ravel()[None, :]
    th = rng.uniform(-0.35, 0.35)
    ct, st = np.cos(th), np.sin(th)
    flux, bg = rng.uniform(120, 220), rng.uniform(5, 20)
    gx, gy = rng.uniform(-2, 2, 2)
    ell = rng.uniform(0.8, 1.25)

    def g(a, b, c):
        p, q = 0.4 + 4.2 * a - 2.5, 0.3 + 2.4 * b - 1.5
        dx = xx - 2.5 - (ct * p - st * q)
        dy = yy - 1.5 - (st * p + ct * q)
        s = 0.65 + 1.0 * c
        return bg + gx * xx + gy * yy + flux * np.exp(-0.5 * ((dx / ell) ** 2 + (dy * ell) ** 2) / s ** 2)
    return _wrap(rng, g)


def epidemic_counts(rng):
    """Whole-number weekly case counts of one outbreak.
    Roles: reproduction number, recovery rate, initial number infected."""
    N = rng.uniform(1400, 1900)
    r0, r1 = rng.uniform(1.4, 1.7), rng.uniform(1.6, 2.2)
    g0, g1 = rng.uniform(0.30, 0.40), rng.uniform(0.5, 0.7)
    sub = 8

    def g(a, b, c):
        gam = g0 + g1 * b[:, 0]
        beta = (r0 + r1 * a[:, 0]) * gam
        i = 4.0 * 25.0 ** c[:, 0] / N
        s = 1.0 - i
        h = 1.0 / sub
        out = np.empty((len(i), D))
        for wk in range(D):
            s0 = s
            for _ in range(sub):                       # midpoint steps
                k1 = beta * s * i
                sm, im = s - 0.5 * h * k1, i + 0.5 * h * (k1 - gam * i)
                k2 = beta * sm * im
                s, i = s - h * k2, i + h * (k2 - gam * im)
            out[:, wk] = np.rint(N * (s0 - s))
        return out
    return _wrap(rng, g)


def leaf_outline(rng):
    """Twelve (x, y) landmarks round a closed outline. Roles: elongation, tilt, lobedness."""
    th = (np.arange(12) * 2 * np.pi / 12 + rng.uniform(0, 2 * np.pi))[None, :]
    size, ox, oy = rng.uniform(8, 14), *rng.uniform(-5, 5, 2)
    p3, tilt0 = rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)
    k5, p5 = rng.uniform(0.03, 0.08), rng.uniform(0, 2 * np.pi)

    def g(a, b, c):
        r = size * (1 + (0.05 + 0.35 * c) * np.cos(3 * th + p3) + k5 * np.cos(5 * th + p5))
        s = np.exp(0.15 + 0.7 * a)
        px, py = r * np.cos(th) * s, r * np.sin(th) / s
        q = tilt0 + 2.9 * b
        X, Y = ox + px * np.cos(q) - py * np.sin(q), oy + px * np.sin(q) + py * np.cos(q)
        return np.stack([X, Y], 2).reshape(len(a), D)
    return _wrap(rng, g)


def impedance_sweep(rng):
    """Electrochemical cell, 12 frequencies, resistive and reactive parts.
    Roles: charge-transfer resistance, relaxation time, depression exponent."""
    w = np.logspace(-2, 2, 12)[None, :]
    rs, k, r1 = rng.uniform(2, 10), rng.uniform(15, 30), rng.uniform(4, 8)
    t0, t1 = rng.uniform(-1.2, -0.8), rng.uniform(1.7, 2.3)

    def g(a, b, c):
        R = k * r1 ** a
        tau = 10.0 ** (t0 + t1 * b)
        Z = rs + R / (1 + (1j * w * tau) ** (0.5 + 0.5 * c))
        return np.concatenate([Z.real, -Z.imag], 1)
    return _wrap(rng, g)


def _place(A, B, C, bond, ang, tor):
    """Next atom from three previous ones, bond length, bond angle, torsion [n]."""
    bc = C - B
    bc = bc / np.linalg.norm(bc, axis=1, keepdims=True)
    nrm = np.cross(B - A, bc)
    nrm = nrm / np.linalg.norm(nrm, axis=1, keepdims=True)
    m = np.cross(nrm, bc)
    return C + bond * (-np.cos(ang) * bc + np.sin(ang) * (np.cos(tor)[:, None] * m + np.sin(tor)[:, None] * nrm))


def contact_distances(rng):
    """24 interatomic distances of a flexible molecule. Roles: its three torsion angles."""
    bond, ang = rng.uniform(1.3, 1.7, 11), rng.uniform(1.75, 2.05, 10)
    start = rng.uniform(0, 2 * np.pi, 3)
    hand = rng.choice([-1, 1], 3)
    side = np.stack([rng.uniform(1.8, 2.4, 3) * hand, -rng.uniform(1.8, 2.4, 3) * hand])
    order = rng.permutation(D)

    def atoms(a, b, c):
        n = len(a)
        t = [start[i] + 3.6 * z[:, 0] for i, z in enumerate((a, b, c))]
        P = [np.zeros((n, 3)), np.tile([bond[0], 0.0, 0.0], (n, 1))]
        P.append(P[1] + np.tile([-bond[1] * np.cos(ang[0]), bond[1] * np.sin(ang[0]), 0.0], (n, 1)))
        for i in range(3):
            P.append(_place(P[i], P[i + 1], P[i + 2], bond[2 + i], ang[1 + i], t[i]))
        for k in range(2):                              # side groups make it handed
            for i in range(3):
                P.append(_place(P[i], P[i + 1], P[i + 2], bond[5 + 3 * k + i], ang[4 + 3 * k + i], t[i] + side[k, i]))
        return np.stack(P, 1)

    iu, ju = np.triu_indices(12, 1)

    def dist(a, b, c):
        P = atoms(a, b, c)
        return np.linalg.norm(P[:, iu] - P[:, ju], axis=2)

    grid = np.stack(np.meshgrid(*[np.linspace(0.05, 0.95, 8)] * 3), -1).reshape(-1, 3)
    cube = dist(*(grid[:, [i]] for i in range(3))).reshape(8, 8, 8, -1)
    eff = np.sort([cube.var(axis=i).mean(axis=(0, 1)) for i in range(3)], axis=0)
    # distances that respond to two or more torsions first, then the most variable of the rest
    keep = np.lexsort((-eff[2], -np.round(eff[1], 9)))[:D][order]
    return _wrap(rng, lambda a, b, c: dist(a, b, c)[:, keep])


def neuron_rates(rng):
    """Firing rates of 24 visual neurons to one grating. Roles: orientation, contrast, stripe width."""
    th0 = rng.uniform(0, np.pi)
    pref = np.pi * (rng.permutation(D) + rng.uniform(0, 1, D)) / D
    kap = rng.uniform(1.0, 2.5, D)
    sf, sw = rng.uniform(-0.1, 1.1, D), rng.uniform(0.3, 0.5, D)
    c50, nn = rng.uniform(0.2, 0.8, D), rng.uniform(1.5, 3.0, D)
    rmax, base = rng.uniform(40, 100, D), rng.uniform(1, 8, D)

    def g(a, b, c):
        ori = np.exp(kap * (np.cos(2 * (th0 + 0.85 * np.pi * a - pref)) - 1))
        con = b ** nn / (b ** nn + c50 ** nn)
        return base + rmax * ori * con * np.exp(-0.5 * ((c - sf) / sw) ** 2)
    return _wrap(rng, g)


def ledger_digits(rng):
    """A printed record: eight 3-digit entries, one digit per cell, cells in a fixed shuffled order.
    Roles: quantity, unit price, discount; the entries are totals and ratios of these."""
    e = rng.uniform(0.6, 1.4, 8)
    m = rng.uniform(0.3, 0.7, 4)
    order = rng.permutation(D)

    def g(a, b, c):
        ent = np.concatenate([
            a * b, a * (1 - c), b * (1 - c), a / (a + b),
            m[0] * a + (1 - m[0]) * c, m[1] * b + (1 - m[1]) * (1 - a),
            c / (c + b), m[2] * np.sqrt(a * c) + (1 - m[2]) * b], 1)
        k = np.clip(np.floor(1000 * ent ** e), 0, 999).astype(int)
        return np.stack([k // 100, k // 10 % 10, k % 10], 2).reshape(len(a), D)[:, order].astype(float)
    return _wrap(rng, g)


FORMATS = dict(ringdown=ringdown, spot_image=spot_image, epidemic_counts=epidemic_counts,
               leaf_outline=leaf_outline, impedance_sweep=impedance_sweep,
               contact_distances=contact_distances, neuron_rates=neuron_rates,
               ledger_digits=ledger_digits)


# ---------------------------------------------------------------- rules

def _cols(x):
    x = np.asarray(x, float)
    return x[:, 0], x[:, 1], x[:, 2]


def _Phi(z):
    """Normal CDF, Abramowitz & Stegun 7.1.26 (error < 2e-7)."""
    y = np.abs(z) / np.sqrt(2)
    t = 1 / (1 + 0.3275911 * y)
    p = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))))
    return 0.5 * (1 + np.sign(z) * (1 - p * np.exp(-y * y)))


def atc(x):
    # Scheduling: Apparent Tardiness Cost dispatch rule (Vepsalainen & Morton 1987), a well-known
    # heuristic. u = processing time, v = due date, w = weight; constants chosen here.
    u, v, w = _cols(x)
    return -(w / u) * np.exp(-np.maximum(v - u, 0) / 0.25)


def mitten_lags(x):
    # Scheduling: two-machine flow shop with time lags (Mitten 1959; Johnson 1954 when the lag is 0).
    # Optimal among permutation schedules. v, w = the two machine times, u = lag.
    u, v, w = _cols(x)
    return np.where(v < w, v + u, 10.0 - (w + u))


def pandora(x):
    # Economics/search: Weitzman (1979) reservation price, optimal order for opening boxes. Box pays
    # an exponential prize of mean 0.2+u with probability w, else 0; opening costs 0.3 v.
    # Solves cost = E[(prize - z)+].
    u, v, w = _cols(x)
    m = 0.2 + u
    return -m * np.log(w * m / (0.3 * v))


def improvement_per_cost(x):
    # Experimental design: expected improvement per unit cost (Mockus; Jones et al. 1998; Snoek et al.
    # 2012), a standard heuristic. v = predicted mean, u sets the uncertainty, w = cost; incumbent 0.6.
    u, v, w = _cols(x)
    s = 0.15 + 0.5 * u
    z = (v - 0.6) / s
    ei = s * (z * _Phi(z) + np.exp(-0.5 * z * z) / np.sqrt(2 * np.pi))
    return -ei / (0.2 + w)


def patch_rate(x):
    # Ecology: Charnov (1976) marginal value theorem. Patch yields w(1-exp(-r t)) after travel time;
    # rank by the best achievable long-run intake rate. r = 0.5+4v, travel = 2u.
    u, v, w = _cols(x)
    r = 0.5 + 4 * v
    k = 2 * u * r
    y = np.log1p(k + np.sqrt(2 * k))                    # solve exp(y) - y - 1 = k by Newton
    for _ in range(30):
        y = y - (np.exp(y) - y - 1 - k) / np.expm1(y)
    return -w * r * np.exp(-y)


def weibull_hazard(x):
    # Reliability: inspect first the unit with the highest present Weibull failure rate.
    # u = age, v = characteristic life, w sets the shape (0.5 early failures .. 4 wear-out).
    u, v, w = _cols(x)
    k = 0.3 + 4 * w
    return -(k / v) * (u / v) ** (k - 1)


def real_option(x):
    # Finance: McDonald & Siegel (1986) value of waiting; rank projects by value over the optimal
    # investment trigger. w = value, v = cost, u = volatility; r = dividend yield = 0.05.
    u, v, w = _cols(x)
    beta = 0.5 + np.sqrt(0.25 + 0.1 / (0.05 + 0.9 * u) ** 2)
    return -(w / v) * (beta - 1) / beta


def scarcest_factor(x):
    # Ecology/agronomy: Liebig's law of the minimum; serve first the plot whose growth is most limited.
    # Saturating nitrogen (u) and phosphorus (w), and light (v) with Steele (1962) photoinhibition.
    u, v, w = _cols(x)
    light = (v / 0.45) * np.exp(1 - v / 0.45)
    return np.minimum(np.minimum(u / (u + 0.25), w / (w + 0.5) * 1.3), light)


def meld(x):
    # Medicine: MELD liver-transplant priority (Kamath et al. 2001; UNOS floors at 1, creatinine cap 4),
    # sickest first. Mapping of u, v, w to bilirubin, INR and creatinine is invented.
    u, v, w = _cols(x)
    bili = np.maximum(0.5 + 25 * u ** 2, 1.0)
    inr = np.maximum(0.8 + 2.0 * v, 1.0)
    crea = np.clip(0.4 + 4.0 * w, 1.0, 4.0)
    return -(3.78 * np.log(bili) + 11.2 * np.log(inr) + 9.57 * np.log(crea))


def search_effort(x):
    # Search theory: Koopman/Stone optimal allocation of effort; look next where the marginal detection
    # rate p * r * exp(-r t) is highest. v = prior p, u = detection rate, w = effort already spent.
    u, v, w = _cols(x)
    r = 6 * u
    return -v * r * np.exp(-r * w)


RULES = dict(atc=atc, mitten_lags=mitten_lags, pandora=pandora,
             improvement_per_cost=improvement_per_cost, patch_rate=patch_rate,
             weibull_hazard=weibull_hazard, real_option=real_option,
             scarcest_factor=scarcest_factor, meld=meld, search_effort=search_effort)
