"""Offline CHART replay. All builds, including the bad copies, are disposable."""
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
MODULES = ("Spec", "Examples", "Proof", "Audit")
EXPECTED = set("linear_criterion quadratic_safety derivatives89 coverage89 obstruction89 "
               "full pointwise noUniform twoAxes samples".split())
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, why):
    if not ok:
        raise SystemExit(why)


def compile_one(folder, module, reject=None):
    cmd = [lean, "-DwarningAsError=true", "-o", module+".olean", module+".lean"]
    result = subprocess.run(cmd, cwd=folder, env={**os.environ, "LEAN_PATH": str(folder)},
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", timeout=60)
    if reject:
        errors = [line for line in result.stdout.splitlines() if ": error:" in line]
        require(result.returncode == 1 and errors and any(reject in e for e in errors),
                "Missing intended rejection in "+module+"\n"+result.stdout)
        print("Rejected", errors[0])
    else:
        require(result.returncode == 0, module+" failed\n"+result.stdout)
        print("Checked", module)
    return result.stdout


def replay(folder, mutation=None):
    for module in MODULES:
        src = (ROOT / (module+".lean")).read_text(encoding="utf-8")
        if module == "Spec" and mutation:
            old, new, reason = mutation
            require(src.count(old) == 1, "Stale control")
            src = src.replace(old, new)
            print("Control", old, "=>", new)
        (folder / (module+".lean")).write_text(src, encoding="utf-8", newline="\n")
        if mutation and module == "Examples":
            compile_one(folder, module, reason)
            return
        output = compile_one(folder, module)
    print(output, end="")
    rows = re.findall(r"^'AxiomVC\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[(.*?)\])$",
                      output, re.MULTILINE)
    require(len(rows) == len(EXPECTED) and {name for name, _ in rows} == EXPECTED, "Missing axiom report")
    for name, deps in rows:
        require(not deps or set(deps.split(", ")) <= ALLOWED, "Unexpected dependency "+name+" "+deps)


if __name__ == "__main__":
    for row in (ROOT / "frozen.sha256").read_text().splitlines():
        digest, name = row.split()
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest,
                name+" changed. Reopen CHART and review the contract before updating hashes.")
    pin = (ROOT / "lean-toolchain").read_text().strip().replace("/", "--").replace(":", "---")
    lean = Path.home() / ".elan" / "toolchains" / pin / "bin" / ("lean.exe" if os.name == "nt" else "lean")
    require(lean.is_file(), "Missing local compiler "+str(lean))
    print(subprocess.check_output([lean, "--version"], text=True).strip())
    for change in (None, ("y*y - 1", "y*y + 1", "grind"),
                   ("A s * v = B s * u", "A s * v = -(B s * u)", "'change' tactic failed"),
                   ("∃ c d : K, (c ≠ 0 ∨ d ≠ 0) ∧ ∀ s,", "∀ s, ∃ c d : K, (c ≠ 0 ∨ d ≠ 0) ∧", "rcases")):
        with TemporaryDirectory() as temp:
            replay(Path(temp), change)
    print("CHART passed. Degree minimality and the real-field interpretation require the written proof.")
