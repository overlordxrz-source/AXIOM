"""Cost accounting.

One ``Ledger`` per solve attempt. Each pipeline stage (recognise, parse, encode, solve, decode, verify) gets its
own op counter and CPU time. The op unit is one *memory touch of a primitive item*: a token read, a literal
visited, an edge traversed or relaxed, a heap push/pop, a variable assignment. Every counted site says which
item it counts. Ops from different algorithms are comparable only in this coarse sense; wall time is reported
alongside.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field

STAGES = ("recognise", "parse", "encode", "solve", "decode", "verify",
          # E003 (partial translation) stages, added 2026-12-14; zero for every earlier route:
          "decompose", "translate", "communicate", "reconcile")


class BudgetExceeded(Exception):
    """Raised when a stage exceeds its op budget. The attempt is recorded as censored."""


@dataclass
class Ledger:
    budget: int | None = None  # max ops for the whole ledger; None = unlimited
    ops: dict[str, int] = field(default_factory=lambda: {s: 0 for s in STAGES})
    ns: dict[str, int] = field(default_factory=lambda: {s: 0 for s in STAGES})
    _stage: str | None = None
    _t0: int = 0

    def stage(self, name: str) -> "Ledger":
        assert name in STAGES, name
        self._stage = name
        return self

    def __enter__(self) -> "Ledger":
        self._t0 = time.process_time_ns()
        return self

    def __exit__(self, *exc) -> None:
        self.ns[self._stage] += time.process_time_ns() - self._t0
        self._stage = None

    def tick(self, k: int = 1) -> None:
        self.ops[self._stage or "solve"] += k  # direct solver calls outside a pipeline count as "solve"
        if self.budget is not None and self.total_ops() > self.budget:
            raise BudgetExceeded(self._stage)

    def total_ops(self) -> int:
        return sum(self.ops.values())

    def total_ns(self) -> int:
        return sum(self.ns.values())


class NullLedger(Ledger):
    """Counts nothing; for oracle/verifier calls that must not be charged to an arm."""

    def tick(self, k: int = 1) -> None:  # noqa: D401
        return None
