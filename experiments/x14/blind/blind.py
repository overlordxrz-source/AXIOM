"""Twelve blind surface families for X14.  DO NOT READ BEFORE X14 IS SCORED.

maker(rng) -> f;  f(x [n,3]) -> [n,24];  f.roles says which column of x plays roles 0, 1, 2.
Every random constant is drawn in the maker; f is deterministic and treats rows independently.
"""
import numpy as np


def _wrap(rng, body):
    """Draw the role order (the only permutation(3) call) and attach it."""
    roles = rng.permutation(3)

    def f(x):
        x = np.asarray(x, float)[:, roles]
        return body(x[:, 0:1], x[:, 1:2], x[:, 2:3])
    f.roles = roles
    return f


def _shuffle(rng, n):
    return np.argsort(rng.random(n))


def robot_arm(rng):
    """Three joint angles of a planar arm; x and y of 12 reflective markers glued along the links."""
    L = rng.uniform(0.7, 1.3, 3)
    span = rng.uniform(1.8, 2.4, 3) * rng.choice([-1, 1], 3)
    zero = np.array([rng.uniform(0, 2 * np.pi), rng.uniform(-1, 1), rng.uniform(-1, 1)])
    link = np.array([0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2])
    along, side = rng.uniform(0.35, 1.0, 12) * L[link], rng.uniform(-0.25, 0.25, 12)
    use1, use2 = (link >= 1) * L[0], (link >= 2) * L[1]
    order = _shuffle(rng, 24)

    def body(a, b, c):
        t1 = zero[0] + span[0] * a
        t2 = t1 + zero[1] + span[1] * b
        t3 = t2 + zero[2] + span[2] * c
        T = np.concatenate([t1, t2, t3], 1)
        C, S = np.cos(T), np.sin(T)
        X = use1 * C[:, :1] + use2 * C[:, 1:2] + along * C[:, link] - side * S[:, link]
        Y = use1 * S[:, :1] + use2 * S[:, 1:2] + along * S[:, link] + side * C[:, link]
        return np.concatenate([X, Y], 1)[:, order]
    return _wrap(rng, body)


def xray_disc(rng):
    """Position and size of a round inclusion; intensity left in 24 X-ray beams crossing it."""
    phi = (np.arange(24) * 7 % 24 + rng.random(24)) * np.pi / 24
    off = rng.uniform(-0.7, 0.7, 24)
    n = np.stack([np.cos(phi), np.sin(phi)])
    asp, tilt = rng.uniform(0.7, 1.0), rng.uniform(0, np.pi)
    wid = np.sqrt(np.cos(phi - tilt) ** 2 + (asp * np.sin(phi - tilt)) ** 2)     # half-width of the ellipse seen at phi
    span, r0, r1 = rng.uniform(1.5, 1.7), rng.uniform(0.22, 0.27), rng.uniform(0.3, 0.4)
    mu, I0 = rng.uniform(0.7, 1.5), rng.uniform(0.6, 1.6, 24)

    def body(a, b, c):
        d = (span * (a - 0.5) * n[0] + span * (b - 0.5) * n[1] - off) / wid
        r = r0 + r1 * c
        z = 25 * (r * r - d * d)
        chord = 2 * asp / wid * np.sqrt(np.logaddexp(0, z) / 25)
        return I0 * np.exp(-mu * chord)
    return _wrap(rng, body)


def polarimeter(rng):
    """Angle of polarised light, sugar in its path and strain in a glass plate; 24 analysers, each at its own wavelength."""
    lam = 0.4 + 0.35 * (_shuffle(rng, 24) + rng.random(24)) / 24                                     # micrometres
    twist = (0.55 / lam) ** 2 * rng.uniform(6.2, 7.2) * rng.choice([-1, 1])                          # rotation, stronger in the blue
    delay = 0.55 / lam * rng.uniform(1.7, 2.1)                                                       # retardance of the strained plate
    a0, a1 = rng.uniform(0.45, 0.6), rng.uniform(1.9, 2.1)
    th, leak = (_shuffle(rng, 24) + rng.random(24)) / 24 * 2 * np.pi, rng.uniform(0.0, 0.25, 24)
    circ = (_shuffle(rng, 24) + rng.random(24)) / 12 - 1                                                   # handedness passed by each analyser
    flat, gain = np.sqrt(1 - circ ** 2), rng.uniform(0.6, 1.6, 24)

    def body(a, b, c):
        al, rot, ret = a0 + a1 * a, twist * b, delay * c
        s1, s2, s3 = np.cos(al), np.sin(al) * np.cos(ret), np.sin(al) * np.sin(ret)
        s = flat * (s1 * np.cos(th - rot) + s2 * np.sin(th - rot)) + circ * s3
        return gain * 0.5 * (1 + leak + (1 - leak) * s)
    return _wrap(rng, body)


def flight_times(rng):
    """Wind strength, wind direction and airspeed; time taken over 24 legs flown on fixed tracks."""
    trk, dist = (np.arange(24) * 5 % 24 + rng.random(24)) * 2 * np.pi / 24, rng.uniform(0.6, 1.8, 24)
    w0, w1 = rng.uniform(0.12, 0.2), rng.uniform(0.35, 0.45)
    d0, d1 = rng.uniform(0, 2 * np.pi), rng.uniform(3.8, 4.6) * rng.choice([-1, 1])
    v0, v1 = rng.uniform(0.95, 1.05), rng.uniform(0.5, 0.8)

    def body(a, b, c):
        w, th, v = w0 + w1 * a, d0 + d1 * b - trk, v0 + v1 * c
        return dist / (np.sqrt(v * v - (w * np.sin(th)) ** 2) + w * np.cos(th))
    return _wrap(rng, body)


def tax_benefit(rng):
    """Earnings, rent and savings of a household; 24 lines of tax and benefit rules with allowances, tapers and caps."""
    allow, ded, cap = rng.uniform(0.05, 0.45, 24), rng.uniform(0.4, 0.9, 24), rng.uniform(0.2, 0.8, 24)
    r1, r2, up = rng.uniform(0.1, 0.25, 24), rng.uniform(0.6, 0.8, 24), rng.uniform(0.1, 0.35, 24)
    base, beta, tap = rng.uniform(0.12, 0.35, 24), rng.uniform(0.5, 1.1, 24), rng.uniform(1.0, 1.8, 24)
    ex, tar = rng.uniform(0.0, 0.5, 24), rng.uniform(0.6, 1.3, 24)
    yld, keep = rng.uniform(0.2, 0.6, 24), rng.uniform(0.8, 0.95, 24)
    kind = np.array([0] * 5 + [1] * 9 + [2] * 5 + [3] * 5)[_shuffle(rng, 24)]
    scale = rng.uniform(0.6, 1.6, 24)

    def body(a, b, c):
        pos = lambda v: np.maximum(v, 0)
        taxable = pos(a + yld * c - allow - ded * np.minimum(b, cap))
        tax = r1 * taxable + r2 * pos(taxable - up)
        net = a - tax
        ben = pos(base + beta * np.minimum(b, cap) - tap * pos(net - allow) - tar * pos(c - ex))
        levy = pos(c - ex) * (r1 + r2 * (a > 0) * np.minimum(a + c, 1.2)) + 0.5 * r2 * pos(b - cap)
        left = net + ben - b - levy
        return scale * np.where(kind == 0, tax, np.where(kind == 1, ben, np.where(kind == 2, left - keep * pos(left), levy + 0.8 * ben)))
    return _wrap(rng, body)


def magnet_memory(rng):
    """Three successive field reversals of shrinking size; remanence of 24 samples made of grains that stick and slip."""
    r = 0.02 + 1.65 * ((_shuffle(rng, 96) + rng.random(96)).reshape(24, 4) / 96) ** 1.3
    w = rng.dirichlet(2 * np.ones(4), 24)
    k = rng.uniform(5.0, 9.0, (24, 4))
    strain = _shuffle(rng, 24) < 20                                   # these gauges read stretching, even in magnetisation
    gain = rng.uniform(0.6, 1.6, 24) * rng.choice([-1, 1])
    h1, h2, h3 = rng.uniform(1.1, 1.2), rng.uniform(0.2, 0.3), rng.uniform(0.0, 0.1)
    s1, s2, s3 = rng.uniform(0.7, 0.9), rng.uniform(0.5, 0.6), rng.uniform(0.4, 0.5)
    bias = rng.uniform(-0.1, 0.6, (24, 4))

    def body(a, b, c):
        H1, H2, H3 = h1 + s1 * a, -(h2 + s2 * b), h3 + s3 * c
        out = 0
        for j in range(4):
            q = np.maximum(H1 - r[:, j], 0)
            q = np.minimum(q, H2 + r[:, j])
            q = np.maximum(q, H3 - r[:, j])
            out = out + w[:, j] * np.tanh(k[:, j] * (q - bias[:, j]))
        return gain * np.where(strain, 1.5 * out * out, out)
    return _wrap(rng, body)


def retention(rng):
    """Solvent share, acidity and temperature of a separation column; arrival times of 24 compounds."""
    A, S, B = rng.uniform(0.3, 1.5, 24), rng.uniform(0.6, 2.6, 24), rng.uniform(-0.2, 1.7, 24)
    pk, acid = rng.uniform(0.0, 1.0, 24), rng.choice([-1.0, 1.0], 24)
    ion, slope = rng.uniform(0.02, 0.2, 24), rng.uniform(9, 14)
    t0, shift = rng.uniform(0.5, 1.5), rng.uniform(-0.3, 0.3, 24)

    def body(a, b, c):
        k = np.exp(A - S * a - B * c)
        f = 1 / (1 + np.exp(-acid * slope * (b - pk - shift * (c - 0.5))))
        return t0 * (1 + k * (1 - f + ion * f))
    return _wrap(rng, body)


def fault_tree(rng):
    """Failure chance of three component types; failure chance of 24 machines built from voting groups of fourteen parts."""
    typ = np.argsort(rng.random((3, 24)), 0)                          # order in which the three groups are joined
    need = rng.integers(2, 11, (3, 24))                                # a group fails when this many of its parts fail
    op = rng.random((2, 24)) < 0.5
    der = rng.uniform(0.75, 1.0, (3, 24))
    lo, hi = rng.uniform(0.0, 0.05, 3), rng.uniform(0.9, 0.98, 3)
    J = np.arange(15)
    W = np.array([1, 14, 91, 364, 1001, 2002, 3003, 3432, 3003, 2002, 1001, 364, 91, 14, 1]) * (J >= need[..., None])
    look = rng.uniform(0.06, 0.15, (3, 24))                             # share of faults in a group that are always fatal

    def body(a, b, c):
        p = lo + (hi - lo) * np.concatenate([a, b, c], 1)
        g = []
        for i in range(3):
            q = p[:, typ[i]] * der[i]
            t, h, o = np.zeros_like(q), np.ones_like(q), 1 - q
            for j in range(14, -1, -1):                               # binomial tail, Horner in q with powers of 1-q
                t = t * q + W[i, :, j] * h
                h = h * o
            g.append(look[i] * q + (1 - look[i]) * t)
        v = g[0]
        for i in (1, 2):
            v = np.where(op[i - 1], v * g[i], v + g[i] - v * g[i])
        return v
    return _wrap(rng, body)


def _ncdf(z):
    """Normal distribution function (Abramowitz-Stegun 26.2.17)."""
    t = 1 / (1 + 0.2316419 * np.abs(z))
    p = np.exp(-z * z / 2) * 0.3989422804 * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))))
    return np.where(z > 0, 1 - p, p)


def quote_board(rng):
    """Price level, volatility and interest rate; a dealer's board of 24 call and put quotes."""
    K, T = rng.uniform(0.65, 1.45, 24), rng.uniform(0.15, 2.5, 24)
    call, lot = rng.random(24) < 0.5, rng.uniform(0.6, 1.6, 24)
    s0, s1 = rng.uniform(0.65, 0.75), rng.uniform(0.6, 0.75)
    v0, v1 = rng.uniform(0.10, 0.15), rng.uniform(0.5, 0.7)
    r0, r1 = rng.uniform(-0.05, 0.0), rng.uniform(0.25, 0.35)

    def body(a, b, c):
        S, v, r = s0 + s1 * a, v0 + v1 * b, r0 + r1 * c
        sd = v * np.sqrt(T)
        d1 = (np.log(S / K) + r * T) / sd + sd / 2
        D = K * np.exp(-r * T)
        C = S * _ncdf(d1) - D * _ncdf(d1 - sd)
        return lot * np.where(call, C, C - S + D)
    return _wrap(rng, body)


def call_centre(rng):
    """Caller rate, handling speed and caller patience; 24 service statistics from desks with a few agents each."""
    J = 14                                                            # waiting room: at most 14 callers in a desk
    n = rng.integers(1, 6, 24)
    kind = _shuffle(rng, 24) % 4
    lam0, lam1 = rng.uniform(0.4, 0.75, 24) * n, rng.uniform(1.3, 2.6, 24) * n
    mu0, mu1 = rng.uniform(0.3, 0.6, 24), rng.uniform(1.0, 2.0, 24)
    th0, th1 = rng.uniform(0.15, 0.3, 24), rng.uniform(2.5, 3.0)
    scale = rng.uniform(0.6, 1.6, 24)

    def body(a, b, c):
        lam, mu, th = lam0 + lam1 * a, mu0 + mu1 * b, th0 * np.exp(th1 * c)
        p = np.ones(lam.shape)
        tot, EB, EW, Pw = p.copy(), 0 * p, 0 * p, 0 * p
        for j in range(1, J + 1):                                     # birth-death chain, j callers in the desk
            busy = np.minimum(j, n)
            p = p * lam / (mu * busy + th * (j - busy))
            tot += p; EB += p * busy; EW += p * (j - busy); Pw += p * (j >= n)
        EB, EW, Pw = EB / tot, EW / tot, Pw / tot
        return scale * np.where(kind == 0, mu * EB / n, np.where(kind == 1, EW / lam, np.where(kind == 2, Pw, 2 * th * EW / lam)))
    return _wrap(rng, body)


def buried_magnet(rng):
    """Position under a field and dip angle of a buried magnet; three field components at 8 survey stations."""
    u = (np.stack(np.divmod(_shuffle(rng, 9)[:8], 3)) + rng.uniform(0.15, 0.85, (2, 8))) / 1.5 - 1      # jittered 3x3 grid
    deep, span = rng.uniform(0.65, 0.85), rng.uniform(1.1, 1.4)
    az, i0, i1 = rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(3.6, 4.4) * rng.choice([-1, 1])
    gain, order = rng.uniform(0.6, 1.6, 24), _shuffle(rng, 24)

    def body(a, b, c):
        dx, dy = u[0] - span * (a - 0.5), u[1] - span * (b - 0.5)
        t = i0 + i1 * c
        mx, my, mz = np.cos(t) * np.cos(az), np.cos(t) * np.sin(az), np.sin(t)
        r2 = dx * dx + dy * dy + deep * deep
        md, r3 = 3 * (mx * dx + my * dy + mz * deep) / r2, r2 ** -1.5
        B = np.concatenate([(md * dx - mx) * r3, (md * dy - my) * r3, (md * deep - mz) * r3], 1)
        return gain * B[:, order]
    return _wrap(rng, body)


def sun_panels(rng):
    """Latitude, season and haze; light on 24 solar panels of fixed tilt, each read at its own hour of the day."""
    hour = (_shuffle(rng, 24) + rng.random(24)) / 24 * 3.6 - 1.8                                # radians from noon
    tilt, face = rng.uniform(0.2, 1.4, 24), (_shuffle(rng, 24) + rng.random(24)) / 24 * 2 * np.pi
    pu, pe, pn = np.cos(tilt), np.sin(tilt) * np.sin(face), np.sin(tilt) * np.cos(face)
    l0, l1 = rng.uniform(-0.25, 0.0), rng.uniform(1.05, 1.25)
    flip, tau0, tau1 = rng.choice([-1, 1]), rng.uniform(0.02, 0.08), rng.uniform(0.5, 0.75)
    glow, area = rng.uniform(0.15, 0.35), rng.uniform(0.6, 1.6, 24)

    def body(a, b, c):
        lat, dec, tau = l0 + l1 * a, 0.41 * flip * (2 * b - 1), tau0 + tau1 * c
        up = np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.cos(hour)
        east = -np.cos(dec) * np.sin(hour)
        north = np.cos(lat) * np.sin(dec) - np.sin(lat) * np.cos(dec) * np.cos(hour)
        h = np.logaddexp(0, 25 * up) / 25                                                            # twilight, not a hard edge
        beam = np.exp(-tau / (h + 0.08)) * h / (h + 0.03)
        direct = beam * np.maximum(pu * up + pe * east + pn * north, 0)
        return area * (direct + glow * (1 - np.exp(-2 * tau)) * h ** 0.5 * (1 + pu) / 2)
    return _wrap(rng, body)


FAMILIES = dict(robot_arm=robot_arm, xray_disc=xray_disc, polarimeter=polarimeter, flight_times=flight_times,
                tax_benefit=tax_benefit, magnet_memory=magnet_memory, retention=retention, fault_tree=fault_tree,
                quote_board=quote_board, call_centre=call_centre, buried_magnet=buried_magnet, sun_panels=sun_panels)
