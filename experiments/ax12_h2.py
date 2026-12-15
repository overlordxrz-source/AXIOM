"""AX12 H2-E2 only. Emit exact JSON to stdout; redirect to a new file."""
import hashlib
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = tuple(product((-1, 1), repeat=3))
FEATURES = [(x, y, x*y, 1) for x, y, z in ROWS]
LAWS = [(1, 0), (0, 1), (Q(1, 2), Q(1, 2))]
CUT = Q(1, 20)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def trial(b, c, noise):
    mean = [x + b*y + c*x*y for x, y, z in ROWS]
    labels = [m + e for m, e in zip(mean, noise, strict=True)]
    projection = [sum(a*t for a, t in zip(col, labels)) / Q(8)
                  for col in zip(*FEATURES)]

    def advance(start, clamp=None):
        w = list(start)
        for _ in range(4):
            w = [(a + t)/2 for a, t in zip(w, projection)]
            if clamp is not None:
                w[clamp] = 0
        return w

    def risk(w):
        analytic = sum((a-t)**2 for a, t in zip(w, (1, b, c, 0)))
        direct = sum((sum(a*f for a, f in zip(w, row)) - m)**2
                     for row, m in zip(FEATURES, mean)) / Q(8)
        require(analytic == direct, 'population MSE mismatch')
        return analytic

    fork = advance([0]*4)
    none = risk(advance(fork))
    delete, reset = [], []
    for i in range(4):
        start = fork.copy()
        start[i] = 0
        delete.append(risk(advance(start, clamp=i)))
        reset.append(risk(advance(start)))
    gains = [none - loss for loss in delete]
    return dict(projection=projection, fork=fork, none=none, delete=delete,
                reset=reset, gains=gains, mixed=min(gains) <= -CUT <= CUT <= max(gains))


def main():
    stamp = ROOT / 'research/stamps/AX12/digicert.tsr'
    protocol = ROOT / 'research/preregistrations/AX12.md'
    digest = hashlib.sha256(stamp.read_bytes()).hexdigest()
    frozen = hashlib.sha256(protocol.read_bytes()).hexdigest()
    require(digest == 'fb0fbd6e0a71f20d858bb88f17c78d124af4c4c843bee81fe5fb803cf04d0890'
            and frozen == '206be01175d85453cb0a1d9528fac111bf301ddcaaff82c086c78e59c092fe8a',
            'not the verified AX12 inputs')
    controls = []
    for b, c in LAWS:
        row = trial(b, c, (0,)*8)
        for t, gain in zip((1, b, c, 0), row['gains']):
            require(gain == -t*t*Q(65535, 65536), 'zero-noise deletion mismatch')
        require(not row['mixed'], 'false positive on clean labels')
        controls.append(row)

    patterns = []
    for noise in product((-1, 1), repeat=8):
        laws = [trial(b, c, noise) for b, c in LAWS]
        reversal = laws[0]['gains'][1] <= -CUT and laws[1]['gains'][1] >= CUT
        patterns.append(dict(noise=noise, laws=laws, y_reversal=reversal))
    n = len(patterns)
    require(n == len({p['noise'] for p in patterns}) == 256, 'noise coverage')
    mixed = [sum(p['laws'][i]['mixed'] for p in patterns) for i in range(len(LAWS))]
    paired = sum(p['y_reversal'] for p in patterns)
    result = dict(digicert_sha256=digest, protocol_sha256=frozen, rows=ROWS,
                  features=['x', 'y', 'xy', 'intercept'], laws_bc=LAWS, threshold=CUT,
                  zero_noise=controls, patterns=patterns, n=n, mixed_counts=mixed,
                  mixed_rates=[Q(k, n) for k in mixed], y_reversals=paired,
                  y_rate=Q(paired, n), support_gate=4*min(mixed) >= n and 8*paired >= n)
    print(json.dumps(result, default=str, sort_keys=True))


if __name__ == '__main__':
    main()
