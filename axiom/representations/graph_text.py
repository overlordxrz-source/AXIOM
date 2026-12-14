"""Surface encodings of the graph family, and their parsers.

Encodings: "roads", "routing", "rewrite". Each renders all three kinds (shortest_path, widest_path, hop_reach) in
its own vocabulary. Parsers turn text into a ``SurfaceGraph`` whose nodes are surface names; they know nothing
about canonical labels.

Answers are expressed in surface terms:
  shortest_path / widest_path : {"path": [name, ...]} or {"path": None} for "no route"
  hop_reach                   : {"reachable": bool, "path": [name, ...] | None}
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass

from ..costs import Ledger
from ..universe.core import CanonicalInstance, Rendering, name_pool

ENCODINGS = ("roads", "routing", "rewrite")


@dataclass
class SurfaceGraph:
    kind: str
    names: list[str]                 # index -> surface name, in order of first appearance
    edges: list[tuple[int, int, int]]
    s: int
    t: int
    k: int | None = None


class ParseError(ValueError):
    pass


# ---------------------------------------------------------------------------------------------------------------
# Rendering

_TEMPLATES = {
    "roads": {
        "edge": {
            "shortest_path": "The one-way road from {a} to {b} is {w} km long.",
            "hop_reach": "The one-way road from {a} to {b} is {w} km long.",
            "widest_path": "The one-way road from {a} to {b} carries at most {w} tonnes.",
        },
        "question": {
            "shortest_path": "What is the shortest route from {s} to {t}?",
            "widest_path": "Which route from {s} to {t} can carry the heaviest single load?",
            "hop_reach": "Can you travel from {s} to {t} using at most {k} roads?",
        },
    },
    "routing": {
        "edge": {
            "shortest_path": "link {a} -> {b} latency={w}ms",
            "hop_reach": "link {a} -> {b} latency={w}ms",
            "widest_path": "link {a} -> {b} bandwidth={w}Gbps",
        },
        "question": {
            "shortest_path": "query min-latency {s} => {t}",
            "widest_path": "query max-bottleneck-bandwidth {s} => {t}",
            "hop_reach": "query reachable {s} => {t} within {k} hops",
        },
    },
    "rewrite": {
        "edge": {
            "shortest_path": "<{a}> => <{b}> cost {w}",
            "hop_reach": "<{a}> => <{b}> cost {w}",
            "widest_path": "<{a}> => <{b}> throughput {w}",
        },
        "question": {
            "shortest_path": "cheapest rewrite of <{s}> into <{t}>",
            "widest_path": "max-throughput rewrite of <{s}> into <{t}>",
            "hop_reach": "rewrite <{s}> into <{t}> in at most {k} steps?",
        },
    },
}


def _names_for(encoding: str, rng: random.Random, n: int) -> list[str]:
    if encoding == "roads":
        return name_pool(rng, n, capitalise=True)
    if encoding == "routing":
        pre = rng.choice(["gw", "core", "edge", "rt", "sw"])
        return [f"{pre}-{x}" for x in name_pool(rng, n, capitalise=False)]
    return name_pool(rng, n, capitalise=False)


def render(ci: CanonicalInstance, encoding: str, render_seed: int) -> Rendering:
    assert ci.family == "graph" and encoding in ENCODINGS
    rng = random.Random(render_seed)
    st = ci.structure
    names = _names_for(encoding, rng, st["n"])
    tpl = _TEMPLATES[encoding]
    lines = [tpl["edge"][ci.kind].format(a=names[u], b=names[v], w=w) for u, v, w in st["edges"]]
    rng.shuffle(lines)
    q = tpl["question"][ci.kind].format(s=names[st["s"]], t=names[st["t"]], k=st.get("k"))
    text = "\n".join(lines + [q])
    return Rendering(ci, encoding, text, {"nodes": names}, render_seed)


# ---------------------------------------------------------------------------------------------------------------
# Parsing (no access to canonical data)

_NAME = r"([A-Za-z][A-Za-z\-]*)"
_EDGE_RE = {
    "roads": re.compile(rf"^The one-way road from {_NAME} to {_NAME} (?:is (\d+) km long|carries at most (\d+) tonnes)\.$"),
    "routing": re.compile(rf"^link {_NAME} -> {_NAME} (?:latency=(\d+)ms|bandwidth=(\d+)Gbps)$"),
    "rewrite": re.compile(rf"^<{_NAME}> => <{_NAME}> (?:cost (\d+)|throughput (\d+))$"),
}
_Q_RE = {
    "roads": [
        ("shortest_path", re.compile(rf"^What is the shortest route from {_NAME} to {_NAME}\?$")),
        ("widest_path", re.compile(rf"^Which route from {_NAME} to {_NAME} can carry the heaviest single load\?$")),
        ("hop_reach", re.compile(rf"^Can you travel from {_NAME} to {_NAME} using at most (\d+) roads\?$")),
    ],
    "routing": [
        ("shortest_path", re.compile(rf"^query min-latency {_NAME} => {_NAME}$")),
        ("widest_path", re.compile(rf"^query max-bottleneck-bandwidth {_NAME} => {_NAME}$")),
        ("hop_reach", re.compile(rf"^query reachable {_NAME} => {_NAME} within (\d+) hops$")),
    ],
    "rewrite": [
        ("shortest_path", re.compile(rf"^cheapest rewrite of <{_NAME}> into <{_NAME}>$")),
        ("widest_path", re.compile(rf"^max-throughput rewrite of <{_NAME}> into <{_NAME}>$")),
        ("hop_reach", re.compile(rf"^rewrite <{_NAME}> into <{_NAME}> in at most (\d+) steps\?$")),
    ],
}


def parse(text: str, encoding: str, led: Ledger) -> SurfaceGraph:
    """Parse ``text`` as ``encoding``. Charges one op per whitespace token read. Raises ParseError."""
    lines = text.split("\n")
    *edge_lines, qline = lines
    led.tick(len(qline.split()))
    kind = None
    for kname, rx in _Q_RE[encoding]:
        m = rx.match(qline)
        if m:
            kind, qm = kname, m
            break
    if kind is None:
        raise ParseError("question")
    index: dict[str, int] = {}
    names: list[str] = []

    def idx(x: str) -> int:
        if x not in index:
            index[x] = len(names)
            names.append(x)
        return index[x]

    edges = []
    rx = _EDGE_RE[encoding]
    for ln in edge_lines:
        led.tick(len(ln.split()))
        m = rx.match(ln)
        if not m:
            raise ParseError(ln)
        a, b, w1, w2 = m.groups()
        edges.append((idx(a), idx(b), int(w1 if w1 is not None else w2)))
    s, t = idx(qm.group(1)), idx(qm.group(2))
    k = int(qm.group(3)) if kind == "hop_reach" else None
    return SurfaceGraph(kind, names, edges, s, t, k)


def detect_and_parse(text: str, led: Ledger) -> tuple[str, SurfaceGraph]:
    """Try each known encoding; charge every failed attempt."""
    for enc in ENCODINGS:
        try:
            return enc, parse(text, enc, led)
        except ParseError:
            continue
    raise ParseError("no graph encoding matched")
