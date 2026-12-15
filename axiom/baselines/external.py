"""External solver arms for E003: CryptoMiniSat 5 (Homebrew 5.18.1, MIT), run as a subprocess on a DIMACS file
written from the *parsed surface CNF* (blind data only). Cannot be instrumented in the AXIOM op unit: compared by
child CPU time (getrusage) and CMS's own counters (conflicts, propagations, decisions).

Configurations (registered before E003 data; amendment A2):
  X1   defaults (XOR discovery + Gauss–Jordan enabled; Gauss skipped for matrices with < 10 rows, auto-disable on)
  X1f  Gauss forced: --minmatrixrows 1 --autodisablegauss 0
  X2   XOR reasoning off: --xor 0 --congruence 0
E003b: X2 with seed 1 is the hardness reference ("X2ref", never a compared arm); composed arms pass native XORs
(``xors``) with the X1f flags.
"""
from __future__ import annotations

import os
import re
import resource
import shutil
import subprocess
import tempfile

CMS = shutil.which("cryptominisat5") or "/opt/homebrew/bin/cryptominisat5"
CONFIGS = {"X1": [], "X1f": ["--minmatrixrows", "1", "--autodisablegauss", "0"], "X2": ["--xor", "0", "--congruence", "0"]}


def run_cms(n: int, clauses: list[list[int]], config: str, maxtime: int = 60, seed: int = 0,
            xors: list[tuple[list[int], int]] | None = None) -> dict:
    """clauses as literal codes (2*i / 2*i+1). ``xors`` (E003b): native XOR constraints [(0-based vars, rhs)],
    written as DIMACS ``x`` lines (the XOR of the literals is true; rhs 0 negates the first literal).
    Returns status SAT/UNSAT/TIMEOUT/ERROR, model (list of bool) if SAT, cpu_s (child user+sys), and counters."""
    fd, path = tempfile.mkstemp(suffix=".cnf")
    xors = xors or []
    with os.fdopen(fd, "w") as f:
        f.write(f"p cnf {n} {len(clauses) + len(xors)}\n")
        for c in clauses:
            f.write(" ".join(str((l >> 1) + 1 if not (l & 1) else -((l >> 1) + 1)) for l in c) + " 0\n")
        for vs, r in xors:
            lits = [v + 1 for v in vs]
            if not r:
                lits[0] = -lits[0]
            f.write("x" + " ".join(map(str, lits)) + " 0\n")
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    try:
        p = subprocess.run([CMS, "--verb", "1", "--maxtime", str(maxtime), "-r", str(seed), *CONFIGS[config], path],
                           capture_output=True, text=True, timeout=maxtime + 30)
        out = p.stdout
    except subprocess.TimeoutExpired:
        out = ""
    finally:
        os.unlink(path)
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = (after.ru_utime - before.ru_utime) + (after.ru_stime - before.ru_stime)
    res = {"config": config, "cpu_s": cpu, "status": "ERROR", "model": None}
    for line in out.splitlines():
        if line.startswith("s "):
            res["status"] = {"s SATISFIABLE": "SAT", "s UNSATISFIABLE": "UNSAT"}.get(line.strip(), "TIMEOUT")
    for key in ("conflicts", "propagations", "decisions"):
        m = re.search(rf"^c {key}\s*:\s*([\d.]+)\s*([KM]?)", out, re.M)
        if m:
            res[key] = float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6}[m.group(2)]
    m = re.search(r"GJ matrices: (\d+)", out)
    res["gj_line_matrices"] = int(m.group(1)) if m else None
    res["gauss_matrices_used"] = sum(int(x) for x in re.findall(r"Using (\d+) matrices", out))
    if res["status"] == "SAT":
        model = [False] * n
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    x = int(tok)
                    if x > 0:
                        model[x - 1] = True
        res["model"] = model
    return res


KISSAT = shutil.which("kissat") or "/opt/homebrew/bin/kissat"


def run_kissat(n: int, clauses: list[list[int]], maxtime: int = 60, seed: int = 0) -> dict:
    """Kissat 4.0.4 (E004's second strong CDCL; no XOR reasoning). Same interface and accounting as run_cms:
    clauses as literal codes, cpu_s = child user+sys CPU. A time-out (``s UNKNOWN`` or killed) is status TIMEOUT."""
    fd, path = tempfile.mkstemp(suffix=".cnf")
    with os.fdopen(fd, "w") as f:
        f.write(f"p cnf {n} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(str((l >> 1) + 1 if not (l & 1) else -((l >> 1) + 1)) for l in c) + " 0\n")
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    try:
        p = subprocess.run([KISSAT, f"--time={maxtime}", f"--seed={seed}", path], capture_output=True, text=True,
                           timeout=maxtime + 30)
        out = p.stdout
    except subprocess.TimeoutExpired:
        out = ""
    finally:
        os.unlink(path)
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = (after.ru_utime - before.ru_utime) + (after.ru_stime - before.ru_stime)
    res = {"config": "kissat", "cpu_s": cpu, "status": "ERROR", "model": None}
    for line in out.splitlines():
        if line.startswith("s "):
            res["status"] = {"s SATISFIABLE": "SAT", "s UNSATISFIABLE": "UNSAT"}.get(line.strip(), "TIMEOUT")
    if not out:
        res["status"] = "TIMEOUT"
    m = re.search(r"^c conflicts:\s+(\d+)", out, re.M)
    if m:
        res["conflicts"] = float(m.group(1))
    if res["status"] == "SAT":
        model = [False] * n
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    x = int(tok)
                    if x > 0:
                        model[x - 1] = True
        res["model"] = model
    return res
