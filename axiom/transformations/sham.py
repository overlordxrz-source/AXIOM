"""Deliberately invalid mappings, used only as negative controls.

``truncate_to_2sat``: keep the first two literals of every clause. This *looks* like the 2-SAT route but changes
the problem: it can turn a satisfiable formula into an unsatisfiable one (never the reverse: truncation only makes
clauses stronger). Any route that uses it without a validity check must be caught by verification.

``sum_for_bottleneck``: answer a widest-path question with a shortest-path solver (same surface vocabulary,
different structure).
"""
from __future__ import annotations


def truncate_to_2sat(clauses: list[list[int]]) -> list[list[int]]:
    return [c[:2] for c in clauses]
