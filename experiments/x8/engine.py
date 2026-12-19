"""X8 discovery engine on the FROZEN DSL (dsl.py, sha256 in FREEZE.md). Written after the freeze, before held-out
generators were seen. Fragments are stored as attribute-abstracted SCHEMAS and re-bound to each new family's
attributes (names differ per family). Cost unit: candidate evaluations (one program run on one validation instance)."""
import itertools, time
import numpy as np
import dsl
INF = float('inf')


def abstract(prog):
    """Replace attribute leaves by typed holes, numbered by first appearance. Returns (schema, hole_types)."""
    names = []
    def go(p):
        if isinstance(p, tuple) and p and p[0] == 'attr':
            if p[1] not in names: names.append(p[1])
            return ('hole', names.index(p[1]))
        if isinstance(p, tuple) and p and p[0] == 'lib': return go(p[1])
        if isinstance(p, tuple): return (p[0],) + tuple(go(a) for a in p[1:])
        return p
    return go(prog), len(names)


def fill(schema, binding):
    if isinstance(schema, tuple) and schema and schema[0] == 'hole': return ('attr', binding[schema[1]])
    if isinstance(schema, tuple): return (schema[0],) + tuple(fill(a, binding) for a in schema[1:])
    return schema


def instantiate(schema_entry, inst):
    """All injective bindings of the schema's holes to this instance's attributes that type-check."""
    schema, k = schema_entry; names = list(inst['attrs']); out = []
    for b in itertools.permutations(names, k):
        p = fill(schema, b)
        try: dsl.typeof(p, inst); out.append(p)
        except Exception: pass
    return out


def schemas_of(prog, min_size=2):
    """Attribute-abstracted closed subterms of size >= min_size (deduplicated)."""
    out = []
    for sub, t in dsl.subterms(dsl.expand(prog)):
        if dsl.size(sub) >= min_size:
            e = abstract(sub)
            if e not in out: out.append(e)
    return out


def evaluate_candidate(prog, F, val, opt, tol):
    """Runs prog on validation instances until it fails. Returns (passed, evaluations used, worst ratio)."""
    used = 0; worst = 0.0
    for I, o in zip(val, opt):
        used += 1
        try: v = F.cost(I, dsl.run(prog, I))
        except Exception: return False, used, INF
        gap = (v - o) / max(abs(o), 1e-9)
        worst = max(worst, gap)
        if v > o + tol * abs(o) + 1e-9: return False, used, worst
    return True, used, worst


def discover(F, val, opt, library=(), max_size=6, budget=200_000, tol=0.0, order=None):
    """Enumerate by size (library fragments as size-1 leaves). Within one size, candidates are optionally
    re-ordered by order(prog) (higher first). Returns dict(found, prog, evals, candidates, size_reached)."""
    I0 = val[0]; evals = cands = 0; level = None; buf = []
    def flush(buf):
        nonlocal evals, cands
        if order is not None: buf = sorted(buf, key=lambda p: -order(p))
        for p in buf:
            cands += 1
            ok, u, _ = evaluate_candidate(p, F, val, opt, tol); evals += u
            if ok: return p
            if evals >= budget: return 'BUDGET'
        return None
    for p in dsl.enumerate_programs(I0, max_size, library=library):
        s = dsl.size(p)
        if level is None: level = s
        if s != level:
            r = flush(buf); buf = []; level = s
            if r == 'BUDGET': return dict(found=False, prog=None, evals=evals, candidates=cands, size_reached=level)
            if r is not None: return dict(found=True, prog=r, evals=evals, candidates=cands, size_reached=level)
        buf.append(p)
    r = flush(buf)
    if r not in (None, 'BUDGET'): return dict(found=True, prog=r, evals=evals, candidates=cands, size_reached=level)
    return dict(found=False, prog=None, evals=evals, candidates=cands, size_reached=level)
