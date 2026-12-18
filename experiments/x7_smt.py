"""SMT (z3 CLI) uniqueness check for group-table completion: is the group table consistent with the
givens unique? Encoding: enumerated sort of n elements, f: E x E -> E, every ground associativity
equation f(f(a,b),c) = f(a,f(b,c)), rows and columns distinct (Latin), and the givens. An associative
Latin square is a group. Solve; if sat, block the model (some cell differs) and solve again."""
import subprocess, re, tempfile, os
import numpy as np


def _base(G, n):
    L = [f"(declare-datatypes () ((E {' '.join(f'e{i}' for i in range(n))})))",
         "(declare-fun f (E E) E)"]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                L.append(f"(assert (= (f (f e{a} e{b}) e{c}) (f e{a} (f e{b} e{c}))))")
    for a in range(n):
        L.append("(assert (distinct " + " ".join(f"(f e{a} e{b})" for b in range(n)) + "))")
        L.append("(assert (distinct " + " ".join(f"(f e{b} e{a})" for b in range(n)) + "))")
    for a, b in np.argwhere(G >= 0):
        L.append(f"(assert (= (f e{a} e{b}) e{G[a, b]}))")
    return L


def solve(G, n, timeout_s=120):
    """Return (status, solution_or_None, seconds). status: 'unique', 'multiple', 'unsat', 'timeout'."""
    import time
    L = _base(G, n)
    cells = " ".join(f"(f e{a} e{b})" for a in range(n) for b in range(n))
    L += ["(check-sat)", f"(get-value ({cells}))"]
    t0 = time.time()
    r = _run(L, timeout_s)
    if r is None:
        return 'timeout', None, time.time() - t0
    if r.startswith('unsat'):
        return 'unsat', None, time.time() - t0
    vals = [int(v) for v in re.findall(r'\)\s+e(\d+)\)', r)]
    assert len(vals) == n * n, (len(vals), r[:200])
    S = np.array(vals).reshape(n, n)
    block = "(assert (or " + " ".join(f"(not (= (f e{a} e{b}) e{S[a, b]}))" for a in range(n) for b in range(n)) + "))"
    r2 = _run(_base(G, n) + [block, "(check-sat)"], timeout_s - (time.time() - t0))
    if r2 is None:
        return 'timeout', S, time.time() - t0
    return ('unique' if r2.startswith('unsat') else 'multiple'), S, time.time() - t0


def _run(lines, timeout_s):
    if timeout_s <= 1:
        return None
    with tempfile.NamedTemporaryFile('w', suffix='.smt2', delete=False) as fh:
        fh.write("\n".join(lines)); path = fh.name
    try:
        p = subprocess.run(['z3', f'-T:{int(timeout_s)}', path], capture_output=True, text=True)
        out = p.stdout.strip()
        if out.startswith('timeout') or out.startswith('unknown') or not out:
            return None
        return out
    finally:
        os.unlink(path)
