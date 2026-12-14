"""Core universe objects.

Canonical instances hold the hidden structure. They are visible to generators, oracles and verifiers only.
A ``BlindInstance`` is the only object a blind solver may receive: an opaque id and the surface text.
"""
from __future__ import annotations

import hashlib
import json
import random
from dataclasses import asdict, dataclass, field
from typing import Any

UNIVERSE_VERSION = "0.1.0"

# Salt for blind ids. Changing it changes every blind id, so it is versioned with the universe.
_BLIND_SALT = "axiom-universe-0.1.0-blind"


def derive_seed(*parts: Any) -> int:
    """Deterministic 63-bit seed from any printable parts (stable across runs and machines)."""
    h = hashlib.sha256("|".join(map(str, parts)).encode()).digest()
    return int.from_bytes(h[:8], "big") >> 1


@dataclass(frozen=True)
class CanonicalInstance:
    """Hidden structure of one problem instance.

    family:  "graph" or "csp"
    kind:    the query, e.g. "shortest_path", "widest_path", "hop_reach", "sat"
    structure: family-specific, JSON-serialisable (see universe.graphs / universe.csp)
    seed:    generation seed
    params:  generation parameters (size, density, ...)
    """

    family: str
    kind: str
    structure: dict
    seed: int
    params: dict = field(default_factory=dict)

    def canonical_id(self) -> str:
        """Content hash of the canonical structure (labels as generated)."""
        blob = json.dumps([self.family, self.kind, self.structure], sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()[:16]


@dataclass(frozen=True)
class Rendering:
    """A surface manifestation of a canonical instance. ``surface_map`` maps canonical labels to surface tokens
    and is private to the generator/oracle side."""

    canonical: CanonicalInstance
    encoding: str
    text: str
    surface_map: dict
    render_seed: int


@dataclass(frozen=True)
class BlindInstance:
    """What a blind solver sees. Nothing else."""

    blind_id: str
    text: str

    def to_json(self) -> str:
        return json.dumps(asdict(self), sort_keys=True)


BLIND_FIELDS = ("blind_id", "text")


def make_blind(r: Rendering) -> BlindInstance:
    raw = f"{_BLIND_SALT}|{r.canonical.canonical_id()}|{r.encoding}|{r.render_seed}"
    return BlindInstance(blind_id=hashlib.sha256(raw.encode()).hexdigest()[:20], text=r.text)


# ---------------------------------------------------------------------------------------------------------------
# Surface vocabulary

_SYL_A = "b c d f g h j k l m n p r s t v z br dr gl kr pl st tr".split()
_SYL_V = "a e i o u ai ou ea io".split()
_SYL_C = "n r s l m x th k nd st".split()


def name_pool(rng: random.Random, k: int, capitalise: bool = True, min_syl: int = 2) -> list[str]:
    """k distinct pronounceable random names. Names never look like canonical labels (no digits)."""
    out: set[str] = set()
    syl = min_syl
    tries = 0
    while len(out) < k:
        w = "".join(rng.choice(_SYL_A) + rng.choice(_SYL_V) for _ in range(syl)) + rng.choice(_SYL_C)
        out.add(w.capitalize() if capitalise else w)
        tries += 1
        if tries > 20 * k:  # pool saturated: lengthen names
            syl += 1
            tries = 0
    names = sorted(out)
    rng.shuffle(names)
    return names


# ---------------------------------------------------------------------------------------------------------------
# Splits

@dataclass(frozen=True)
class SplitSpec:
    """Evaluation split. Held-out encodings and larger sizes are part of the spec, so a split can be OOD by
    construction. Seeds are disjoint by construction (different ``split`` string in ``derive_seed``)."""

    name: str
    encodings: tuple[str, ...]
    sizes: tuple[int, ...]
    per_cell: int


def instance_seed(universe_tag: str, split: str, family: str, kind: str, size: int, i: int) -> int:
    return derive_seed(universe_tag, split, family, kind, size, i)
