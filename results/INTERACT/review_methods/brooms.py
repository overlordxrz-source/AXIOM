"""brooms and variants in the exact game (reviewer). Unknown 0 = x0."""
import sys, itertools
from game import solve
from lin import reduce_rows, in_span, rank
p = 3
def broom(looks, per_place=2):
    """places with per_place readings on {x0, y_i}; pendant path of looks[i] readings on y_i. returns supps, N, place_of_reading"""
    L = len(looks); N = 1 + L + sum(looks); supps = []; place = []; at = 1 + L
    for i in range(L):
        for _ in range(per_place): supps.append([0, 1 + i]); place.append(i)
        prev = 1 + i
        for _ in range(looks[i]): supps.append([prev, at]); place.append(None); prev = at; at += 1
    return supps, N, place
def live_places(vs, place, L, p):
    out = []
    for i in range(L):
        rows = [v for v, pl in zip(vs, place) if pl == i]
        if any(rank(list(S), p) == 2 for S in itertools.combinations(rows, 2)): out.append(i)
    return out
def run(looks, per_place, cls_live, label):
    supps, N, place = broom(looks, per_place); L = len(looks); q = [1] + [0] * (N - 1)
    fresh = lambda vs: len(live_places(vs, place, L, p)) == 1
    cls = [i for i in range(L) if looks[i] == looks[cls_live]]
    twin = lambda vs: (lambda lp: len(lp) == 1 and lp[0] in cls)(live_places(vs, place, L, p))
    Wf, Ef, nf = solve(supps, N, q, 2, p, fresh); Wt, Et, nt = solve(supps, N, q, 2, p, twin)
    print(f"{label}: looks {looks}, {per_place} readings a place, places in the live class m = {len(cls)}: fresh W = {Wf}, E = {Ef} ({float(Ef):.3f}); twin W = {Wt}, E = {Et} ({float(Et):.3f})  [worlds {nf}, {nt}]", flush=True)
which = sys.argv[1]
if which == "broom":
    for looks in ([0, 0, 0], [0, 0, 1], [0, 1, 2], [0, 0, 0, 0], [0, 0, 1, 1], [0, 1, 1, 1], [0, 0, 0, 1]):
        run(looks, 2, 0, "broom")
    run([0, 0, 0, 0, 0], 2, 0, "broom")
if which == "three":
    for looks in ([0, 0], [0, 0, 0], [0, 1], [0, 0, 1]):
        run(looks, 3, 0, "three readings a place (partly proportional)")
if which == "multi":
    # any number of live places >= 1 for the fresh solver
    for looks in ([0, 0, 0], [0, 0, 0, 0]):
        supps, N, place = broom(looks, 2); L = len(looks); q = [1] + [0] * (N - 1)
        W, E, n = solve(supps, N, q, 2, p, lambda vs: len(live_places(vs, place, L, p)) >= 1)
        print(f"broom {looks}, fresh, ANY number of live places >= 1: W = {W}, E = {E} ({float(E):.3f}) [worlds {n}]", flush=True)
if which == "overlap":
    # all readings on the same support {x0, z}: candidates are all pairs
    for n_r in (3, 4, 5, 6):
        supps = [[0, 1]] * n_r; N = 2; q = [1, 0]
        W, E, n = solve(supps, N, q, 2, p, lambda vs: rank(vs, p) == 2)
        print(f"overlap world, {n_r} readings on one support (candidate pairs {n_r*(n_r-1)//2}, a*candidates = {n_r*(n_r-1)}): W = {W}, E = {float(E):.3f}", flush=True)
