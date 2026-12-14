"""Surface encodings of the constraint-satisfaction family, and their parsers.

Encodings:
  logic      : clauses written as "(¬kiro ∨ meta ∨ ¬sulp)" over random symbol names.
  scheduling : each variable is an event with two time options; each variable gets a random polarity, so "true"
               is the first option for some events and the second for others (a structure-preserving relabelling).
               A clause is rendered either as "At least one: ..." or, for 2-clauses, as an implication
               "If A, then B." (l1 ∨ l2 ≡ ¬l1 → l2).
  seating    : each variable is a guest at one of two tables; a clause (l1 ∨ ... ∨ lk) is rendered as its
               negation-free dual "Never all of: ¬l1, ..., ¬lk".

Parsers produce a ``SurfaceCNF``: variables are surface names, and literal (i, True) means "variable i takes its
*first listed* value" (for logic: the symbol is true).

Answers in surface terms: {"sat": True, "assignment": {name: value}} or {"sat": False, ...certificate...}, where
value is True/False for logic and the chosen option string otherwise.
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass

from ..costs import Ledger
from ..universe.core import CanonicalInstance, Rendering, name_pool

ENCODINGS = ("logic", "scheduling", "seating")

_SLOT_PAIRS = [("morning", "evening"), ("Hall A", "Hall B"), ("Monday", "Friday"), ("early slot", "late slot")]
_TABLE_PAIRS = [("Oak", "Elm"), ("Rose", "Iris"), ("North", "South"), ("Blue", "Gold")]


@dataclass
class SurfaceCNF:
    names: list[str]
    options: list[tuple[str, str]] | None      # per variable (first, second); None for logic
    clauses: list[list[tuple[int, bool]]]


class ParseError(ValueError):
    pass


# ---------------------------------------------------------------------------------------------------------------
# Rendering

def render(ci: CanonicalInstance, encoding: str, render_seed: int) -> Rendering:
    assert ci.family == "csp" and encoding in ENCODINGS
    rng = random.Random(render_seed)
    n = ci.structure["n"]
    clauses = ci.structure["clauses"]
    names = name_pool(rng, n, capitalise=(encoding != "logic"))
    flip = [rng.random() < 0.5 for _ in range(n)]  # var v true <-> option index (1 if flip else 0)
    lines: list[str] = []
    if encoding == "logic":
        flip = [False] * n
        for c in clauses:
            lits = [("" if l > 0 else "¬") + names[abs(l) - 1] for l in c]
            lines.append("(" + " ∨ ".join(lits) + ")")
        rng.shuffle(lines)
        decl = names[:]
        rng.shuffle(decl)
        header = ["Assign true or false to every symbol so that every line below holds, or show that this is impossible.",
                  "Symbols: " + ", ".join(decl) + "."]
        smap = {"names": names, "flip": flip, "options": None}
        return Rendering(ci, encoding, "\n".join(header + lines), smap, render_seed)

    pair = rng.choice(_SLOT_PAIRS if encoding == "scheduling" else _TABLE_PAIRS)
    opts = [pair for _ in range(n)]

    def stmt(lit: int) -> str:
        v = abs(lit) - 1
        # option index chosen when literal is true
        oi = (0 if lit > 0 else 1) ^ (1 if flip[v] else 0)
        if encoding == "scheduling":
            return f"{names[v]} is in the {opts[v][oi]}" if opts[v][oi] in ("morning", "evening") \
                else f"{names[v]} is on {opts[v][oi]}" if opts[v][oi] in ("Monday", "Friday") \
                else f"{names[v]} is in {opts[v][oi]}"
        return f"{names[v]} sits at {opts[v][oi]}"

    if encoding == "scheduling":
        header = [f"Event {names[v]}: {opts[v][0]} or {opts[v][1]}." for v in range(n)]
        for c in clauses:
            if len(c) == 2 and rng.random() < 0.5:
                lines.append(f"If {stmt(-c[0])}, then {stmt(c[1])}.")
            else:
                lines.append("At least one: " + "; ".join(stmt(l) for l in c) + ".")
    else:
        header = [f"Guest {names[v]}: {opts[v][0]} or {opts[v][1]}." for v in range(n)]
        for c in clauses:
            lines.append("Never all of: " + "; ".join(stmt(-l) for l in c) + ".")
    rng.shuffle(header)
    rng.shuffle(lines)
    smap = {"names": names, "flip": flip, "options": opts}
    return Rendering(ci, encoding, "\n".join(header + lines), smap, render_seed)


# ---------------------------------------------------------------------------------------------------------------
# Parsing (no access to canonical data)

_SYM = r"[a-z]+"
_LOGIC_LINE = re.compile(r"^\((.+)\)$")
_EVENT = re.compile(r"^Event ([A-Z][a-z]+): (.+) or (.+)\.$")
_GUEST = re.compile(r"^Guest ([A-Z][a-z]+): (.+) or (.+)\.$")
_SCHED_STMT = re.compile(r"^([A-Z][a-z]+) is (?:in the|on|in) (.+)$")
_SEAT_STMT = re.compile(r"^([A-Z][a-z]+) sits at (.+)$")


def _parse_logic(lines: list[str], led: Ledger) -> SurfaceCNF:
    if not lines or not lines[0].startswith("Assign true or false"):
        raise ParseError("logic header")
    if len(lines) < 2 or not lines[1].startswith("Symbols: ") or not lines[1].endswith("."):
        raise ParseError("logic symbols line")
    led.tick(len(lines[1].split()))
    names: list[str] = lines[1][len("Symbols: "):-1].split(", ")
    index: dict[str, int] = {x: i for i, x in enumerate(names)}
    clauses = []
    for ln in lines[2:]:
        led.tick(len(ln.split()))
        m = _LOGIC_LINE.match(ln)
        if not m:
            raise ParseError(ln)
        cl = []
        for tok in m.group(1).split(" ∨ "):
            pos = not tok.startswith("¬")
            sym = tok if pos else tok[1:]
            if not re.fullmatch(_SYM, sym) or sym not in index:
                raise ParseError(tok)
            cl.append((index[sym], pos))
        clauses.append(cl)
    return SurfaceCNF(names, None, clauses)


def _parse_binary_choice(lines: list[str], led: Ledger, head_re, stmt_re, rule_kinds) -> SurfaceCNF:
    if not lines or not head_re.match(lines[0]):  # declarations come first: fail fast on a foreign encoding
        led.tick(len(lines[0].split()) if lines else 0)
        raise ParseError("declaration header")
    index: dict[str, int] = {}
    names: list[str] = []
    options: list[tuple[str, str]] = []
    body = []
    for ln in lines:
        led.tick(len(ln.split()))
        m = head_re.match(ln)
        if m:
            index[m.group(1)] = len(names)
            names.append(m.group(1))
            options.append((m.group(2), m.group(3)))
        else:
            body.append(ln)
    if not names:
        raise ParseError("no declarations")

    def lit(s: str) -> tuple[int, bool]:
        m = stmt_re.match(s.strip())
        if not m or m.group(1) not in index:
            raise ParseError(s)
        i = index[m.group(1)]
        if m.group(2) == options[i][0]:
            return (i, True)
        if m.group(2) == options[i][1]:
            return (i, False)
        raise ParseError(s)

    clauses = []
    for ln in body:
        if "at_least" in rule_kinds and ln.startswith("At least one: ") and ln.endswith("."):
            clauses.append([lit(p) for p in ln[len("At least one: "):-1].split(";")])
        elif "implies" in rule_kinds and ln.startswith("If ") and ", then " in ln and ln.endswith("."):
            a, b = ln[3:-1].split(", then ")
            ia, va = lit(a)
            clauses.append([(ia, not va), lit(b)])
        elif "never_all" in rule_kinds and ln.startswith("Never all of: ") and ln.endswith("."):
            clauses.append([(i, not v) for i, v in (lit(p) for p in ln[len("Never all of: "):-1].split(";"))])
        else:
            raise ParseError(ln)
    return SurfaceCNF(names, options, clauses)


def parse(text: str, encoding: str, led: Ledger) -> SurfaceCNF:
    lines = text.split("\n")
    if encoding == "logic":
        return _parse_logic(lines, led)
    if encoding == "scheduling":
        return _parse_binary_choice(lines, led, _EVENT, _SCHED_STMT, ("at_least", "implies"))
    if encoding == "seating":
        return _parse_binary_choice(lines, led, _GUEST, _SEAT_STMT, ("never_all",))
    raise ParseError(encoding)


def detect_and_parse(text: str, led: Ledger) -> tuple[str, SurfaceCNF]:
    for enc in ENCODINGS:
        try:
            return enc, parse(text, enc, led)
        except ParseError:
            continue
    raise ParseError("no csp encoding matched")


def surface_value(scnf: SurfaceCNF, i: int, truth: bool):
    """Surface value of variable i when its parsed literal (i, True) has truth value ``truth``."""
    if scnf.options is None:
        return truth
    return scnf.options[i][0] if truth else scnf.options[i][1]
