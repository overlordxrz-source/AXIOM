"""OPS-1 universe: semantics checked by an independent method, every encoding decodes back, and the H3-E1 splits
do not leak held-out combinations into training (including the transformation-prediction target tokens)."""
import itertools
import random

import pytest

from axiom.universe import ops as U

CFG = {"held_pairs": [["s", "r"], ["t", "R"], ["r", "t"]], "n_train": 6000, "n_val": 600, "n_test": 600}


def decode(domain, toks):
    """Independent parser for every surface encoding -> canonical tuple."""
    head, body = toks[0], toks[1:]
    assert head == domain
    if domain == "arr":
        if body[0] in U.LETTERS and (len(body) == 5):
            return tuple(U.LETTERS.index(c) for c in body)
        out = [None] * 5
        for a, b in zip(body[::2], body[1::2]):
            if a.startswith("p"):
                out[int(a[1])] = U.LETTERS.index(b)
            else:
                out[int(b[1])] = U.LETTERS.index(a)
        return tuple(out)
    if domain == "bits":
        if body[0].startswith("b"):
            return tuple(int(t[1]) for t in body)
        pos = {int(t[1]) for t in body[1:-1]}
        return tuple((1 if i in pos else 0) if body[0] == "ones" else (0 if i in pos else 1) for i in range(5))
    kind = body[0]
    E = set()
    if kind in ("edges", "nonedges"):
        trip = body[1:-1]
        for i in range(0, len(trip), 3):
            u, v = int(trip[i][1]), int(trip[i + 1][1])
            E.add(tuple(sorted((u, v))))
        if kind == "nonedges":
            E = set(U.PAIRS) - E
    else:
        u = None
        for t in body[1:]:
            if t == ";":
                u = None
            elif t == ":":
                continue
            elif u is None:
                u = int(t[1])
            else:
                E.add(tuple(sorted((u, int(t[1])))))
    return tuple(1 if p in E else 0 for p in U.PAIRS)


def compose_answer(domain, canon_in, ops):
    """Compose the whole op sequence into one permutation first, then act once (different from step-by-step)."""
    g = list(range(5))
    for o in ops:
        g = [U.OPS[o][g[i]] for i in range(5)]  # apply o after the current g
    if domain in ("arr", "bits"):
        out = [None] * 5
        for i in range(5):
            out[g[i]] = canon_in[i]
        return tuple(out)
    E = {p for p, b in zip(U.PAIRS, canon_in) if b}
    E2 = {tuple(sorted((g[u], g[v]))) for u, v in E}
    return tuple(1 if p in E2 else 0 for p in U.PAIRS)


@pytest.fixture(scope="module")
def splits():
    return U.build_splits(CFG, 3)


def test_group_generated_is_S5():
    G = {tuple(range(5))}
    frontier = list(G)
    while frontier:
        g = frontier.pop()
        for o in U.OPS.values():
            h = tuple(o[g[i]] for i in range(5))
            if h not in G:
                G.add(h)
                frontier.append(h)
    assert len(G) == 120


def test_every_encoding_decodes_and_answers_are_right(splits):
    n = 0
    for name, items in splits.items():
        for x in items:
            k = x["tokens"].index("|")
            canon = decode(x["domain"], x["tokens"][:k])
            assert x["state"] == x["domain"] + ":" + "".join(map(str, canon))
            assert tuple(x["answer"]) == compose_answer(x["domain"], canon, x["ops"]), (name, x)
            if x["tokens_after_first"]:
                assert decode(x["domain"], x["tokens_after_first"]) == compose_answer(x["domain"], canon, x["ops"][:1])
            n += 1
    assert n > 9000


def test_negative_control_wrong_answer_is_caught(splits):
    x = dict(splits["T_comp"][0])
    a = list(x["answer"])
    a[0], a[1] = a[1], a[0] if a[0] != a[1] else (a[0] + 1) % 2
    canon = decode(x["domain"], x["tokens"][:x["tokens"].index("|")])
    assert tuple(a) != compose_answer(x["domain"], canon, x["ops"])


def _half(x, enc_field="enc"):
    dom = x["domain"]
    return U.half_of(dom, next(s for s in U.all_states(dom) if U.state_key(dom, s) == x["state"]))


def test_no_leakage_into_train_or_val(splits):
    held = {"".join(p) for p in CFG["held_pairs"]}
    half_b = {d: {U.state_key(d, s) for s in U.all_states(d) if U.half_of(d, s) == "B"} for d in U.DOMAINS}
    for name in ("train", "val"):
        for x in splits[name]:
            assert x["ops"] not in held
            assert len(x["ops"]) <= 2
            if x["domain"] == "graph":
                assert len(x["ops"]) <= 1
            if x["enc"] == "e3":
                assert x["state"] not in half_b[x["domain"]]
            if x["tp_enc"] == "e3":
                assert x["state_after_first"] not in half_b[x["domain"]]
    for x in splits["T_enc"]:
        assert x["enc"] == "e3" and x["state"] in half_b[x["domain"]]
    assert all(x["ops"] in held for x in splits["T_comp"])
    assert all(len(x["ops"]) == 3 for x in splits["T_len3"])
    assert all(x["domain"] == "graph" and len(x["ops"]) == 2 for x in splits["T_xdom"])
    assert all(x["enc"] != "e3" for k in ("T_comp", "T_len3", "T_xdom") for x in splits[k])


def test_tp_leak_guard_fires():
    """Positive control for the guard: an e3 item whose post-op state is half-B gets an e1 TP target."""
    rng = random.Random(0)
    for s in U.all_states("arr"):
        for o in U.OPS:
            if U.half_of("arr", s) == "A" and U.half_of("arr", U.apply_op("arr", s, o)) == "B":
                x = U.instance("arr", "e3", s, (o,), rng)
                assert x["tp_enc"] == "e1"
                return
    pytest.fail("no case found")
