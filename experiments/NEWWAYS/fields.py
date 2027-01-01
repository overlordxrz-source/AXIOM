"""Ten fields; a paper belongs to a field only if all its categories do."""
def one(x):
    a, _, b = x.partition(".")
    if a == "astro-ph": return "stars"
    if a == "cond-mat": return "matter"
    if a in ("hep-ph", "hep-th", "hep-ex", "hep-lat", "nucl-th", "nucl-ex", "gr-qc"): return "particles"
    if a == "quant-ph": return "quantum"
    if a == "physics": return "physics"
    if a == "math": return "math"
    if a == "stat": return "statistics"
    if a == "q-bio": return "life"
    if a in ("econ", "q-fin"): return "economy"
    if a in ("eess",): return "signals"
    if a == "cs": return "learning" if b in ("LG", "CV", "CL", "AI", "NE", "IR", "MM") else "computing"
    return None
def field(cats):
    g = {one(x) for x in cats.split()}; return g.pop() if len(g) == 1 and None not in g else None
