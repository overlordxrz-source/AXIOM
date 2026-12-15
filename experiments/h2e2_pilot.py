"""H2-E2 bounded pilot. Emit JSON only; no filesystem writes."""
import json
import random
import resource
import signal
import sys
import time
from itertools import combinations, product
from statistics import mean, stdev

FULL = tuple(range(8))
TRIPLES = tuple(combinations(FULL, 3))
CUBE = tuple(product((-1, 1), repeat=6))
TRAIN = ("sum", "interaction")
TEST = ("mux", "majority")
DEN = 36 * 16**2


def check(ok):
    if not ok:
        raise ValueError("pilot invariant failed")


def features(x):
    return x + (x[0] * x[1], x[2] * x[3])


def episode(seed, family, number):
    rng = random.Random(f"{seed}:{family}:{number}")
    order = rng.sample(range(6), 5)
    signs = rng.choices((-1, 1), k=5)

    def target(x):
        a, b, c, d, e = (s * x[i] for i, s in zip(order, signs))
        if family == "sum":
            return a + b + c
        if family == "interaction":
            return a * b + c
        if family == "mux":
            return b if a > 0 else c
        check(family == "majority")
        return 1 if a + b + c + d + e > 0 else -1

    xs = rng.sample(CUBE, 64)
    check(len(set(xs)) == 64)
    rows = [(features(x), target(x)) for x in xs]
    return rows[:16], rows[16:28], rows[28:]


def fit(rows):
    check(len(rows) == 16)
    return tuple(sum(x[i] * y for x, y in rows) for i in FULL)


def outputs(rows, weights):
    return [(tuple(w * v for w, v in zip(weights, x)), 16 * y)
            for x, y in rows]


def loss(rows, keep):
    return sum((sum(x[i] for i in keep) - y)**2 for x, y in rows)


def remove(ids):
    return tuple(i for i in FULL if i not in ids)


def ablate(probe):
    base = loss(probe, FULL)
    return tuple(loss(probe, remove((i,))) - base for i in FULL)


def rank(delta, weights, a):
    if a == 0:
        scores = delta
    else:
        scores = [(4 - a) * delta[i] + a * 12 * weights[i]**2 for i in FULL]
    return tuple(sorted(FULL, key=scores.__getitem__, reverse=True)[:3])


def choose(costs):
    return min(range(5), key=costs.__getitem__)


def train(seed):
    costs = [0] * 5
    for family in TRAIN:
        for number in range(8):
            support, probe, query = episode(seed, family, number)
            w = fit(support)
            delta = ablate(outputs(probe, w))
            q = outputs(query, w)
            for a in range(5):
                costs[a] += loss(q, rank(delta, w, a))
    return choose(costs), costs


def evaluate(seed, family, number, a, cpu):
    support, probe, query = episode(seed, family, number)
    w = fit(support)
    picks = {"full": FULL, "random": random.Random(
        f"random:{seed}:{family}:{number}").sample(FULL, 3)}
    # Separate deployments, no shared probe cache. Alternate timing order.
    arms = [("fixed", 0), ("learned", a)]
    for name, weight in arms[::1 if number % 2 else -1]:
        start = time.process_time_ns()
        picks[name] = rank(ablate(outputs(probe, w)), w, weight)
        cpu[name] += time.process_time_ns() - start
    picks["magnitude"] = rank((0,) * 8, w, 4)
    q = outputs(query, w)
    scores = {name: loss(q, ids) for name, ids in picks.items()}
    oracle = min(loss(q, triple) for triple in TRIPLES)
    check(all(oracle <= v for k, v in scores.items() if k != "full"))
    scores["oracle"] = oracle
    for name in ("learned", "fixed", "random"):
        scores["delete_" + name] = loss(q, remove(picks[name]))
    # Direct unscaled residuals, recomputing support correlations.
    direct = 0
    for x, y in query:
        pred = sum(t * sum(x[i] * z[i] for i in picks["learned"])
                   for z, t in support) / 16
        direct += (pred - y)**2
    check(direct * 256 == scores["learned"])
    return {"sse256": scores, "picks": picks}


def controls():
    # Orthogonal 16-row design: two extra independent Walsh columns.
    rows = [(features((a, b, c, d, a*c, b*d)), a + b + c)
            for a, b, c, d in product((-1, 1), repeat=4)]
    w = fit(rows)
    q = outputs(rows, w)
    check(rank(ablate(q), w, 0) == (0, 1, 2))
    check(loss(q, (0, 1, 2)) == 0 and loss(q, (0, 1, 3)) == 4096)
    check(choose([9, 5, 1, 1, 3]) == 2)
    check(rank((10, 9, 8, 0, 0, 0, 0, 0), (0, 0, 0, 1, 2, 3, 0, 0), 4)
          == (5, 4, 3))


def interval(values):
    center = mean(values)
    half = 2.069 * stdev(values) / len(values)**0.5
    return [center, center - half, center + half]


def summarize(records, family):
    blocks = []
    for record in records:
        rows = [r["sse256"] for r in record[family]]
        blocks.append({k: sum(r[k] for r in rows) / (4 * DEN) for k in rows[0]})
    out = {"mse": {k: mean(b[k] for b in blocks) for k in blocks[0]}}
    for key, left, right in (("T", "fixed", "learned"),
                             ("M", "delete_learned", "delete_random"),
                             ("fixed_M", "delete_fixed", "delete_random")):
        out[key] = interval([b[left] - b[right] for b in blocks])
    return out


def main():
    signal.alarm(28)
    start = time.monotonic()
    controls()
    records = []
    cpu = dict(meta=0, fixed=0, learned=0)
    for seed in range(24):
        tick = time.process_time_ns()
        a, costs = train(seed)
        cpu["meta"] += time.process_time_ns() - tick
        record = dict(seed=seed, a=a, train_sse256=costs)
        for family in TEST:
            record[family] = [evaluate(seed, family, n, a, cpu) for n in range(4)]
        records.append(record)
    summary = {f: summarize(records, f) for f in TEST}
    gates = {g: all(summary[f][g][1] > 0 for f in TEST) for g in ("T", "M")}
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    mib = rss / (1024**2 if sys.platform == "darwin" else 1024)
    check(mib < 512)
    print(json.dumps(dict(python=sys.version, controls="passed", cpu_ns=cpu,
                          peak_mib=mib, elapsed_s=time.monotonic() - start,
                          summary=summary, gates=gates, records=records), indent=2))


if __name__ == "__main__":
    main()
