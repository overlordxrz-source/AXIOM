"""E004 gate 1: Kissat wrapper. SAT models verified; UNSAT agrees with CMS; a time-out is reported as TIMEOUT."""
import random

import pytest

from axiom.baselines.external import run_cms, run_kissat


def rand3sat(n, m, seed):
    r = random.Random(seed)
    return [[2 * v + r.randint(0, 1) for v in r.sample(range(n), 3)] for _ in range(m)]


def sat_by(model, clauses):
    return all(any(model[l >> 1] != bool(l & 1) for l in c) for c in clauses)


def test_kissat_agrees_with_cms_and_models_verify():
    counts = {"SAT": 0, "UNSAT": 0}
    for seed in range(100):
        n = 40
        cl = rand3sat(n, int(4.26 * n), seed)
        k, c = run_kissat(n, cl, maxtime=20), run_cms(n, cl, "X1", maxtime=20)
        assert k["status"] == c["status"] and k["status"] in counts, (seed, k["status"], c["status"])
        counts[k["status"]] += 1
        if k["status"] == "SAT":
            assert sat_by(k["model"], cl)
    assert counts["SAT"] >= 10 and counts["UNSAT"] >= 10, counts


def test_negative_control_corrupted_model_fails_check():
    n = 40
    for seed in range(50):
        cl = rand3sat(n, int(3.0 * n), seed)
        k = run_kissat(n, cl)
        if k["status"] == "SAT":
            # negative control: force x0 true with a unit clause; the model with x0 flipped must fail the checker
            cl2 = cl + [[0]]  # x0 must be true
            k2 = run_kissat(n, cl2)
            if k2["status"] == "SAT":
                m = list(k2["model"])
                m[0] = False
                assert not sat_by(m, cl2)
                return
    pytest.fail("no SAT instance found")


def test_timeout_is_reported():
    n = 260  # random 3-SAT near threshold at this size takes Kissat far more than 1 s
    cl = rand3sat(n, int(4.26 * n), 7)
    k = run_kissat(n, cl, maxtime=1)
    assert k["status"] in ("TIMEOUT", "SAT", "UNSAT")
    if k["status"] != "TIMEOUT":
        pytest.skip("instance solved within 1 s; time-out path not exercised by this instance")
