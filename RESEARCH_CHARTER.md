# AXIOM Research Charter (AXIOM-001)

Status: v0.1, 2026-12-14. Principal investigator: Dimitar Vagalinski. Engineering: Claude (autonomous research agent).

## 1. Purpose

AXIOM tests whether one principle links (a) finding cheap ways to solve problems, (b) how intelligent systems
organise themselves, and (c) a machine architecture built to exploit both. The program is built to be able to
answer **no**. Three hypotheses (H1, H2, H3; see `HYPOTHESES.md`) each have their own definitions, falsification
criteria and evidence ledger (`research/evidence/`). A verdict on one is never transferred to another.

## 2. Objects

**Problem class.** A problem class Π is a set of instances. An instance p carries:

| symbol | meaning |
|---|---|
| X | state space |
| x₀ | initial state |
| A | admissible operations |
| T: X × A → X | transition function |
| K | constraints |
| L | objective (for optimisation) or goal predicate (for decision/search) |
| V(p, y) ∈ {0,1} | verification procedure: is y an acceptable answer to p |
| C | cost function over computation (see §4) |

Kinds are kept separate: **decision** (is there y with V?), **search** (output y with V(p,y)=1), **optimisation**
(output y minimising L subject to K), **prediction/inference** (output a distribution scored by a proper scoring
rule), **sequential decision** (output a policy scored by expected return). No equivalence between kinds is assumed
without an explicit reduction.

**Instance distribution.** All claims about "typical" cost are relative to a named distribution D over instances.
There is no distribution-free claim of average efficiency (No Free Lunch; see `research/counterexamples/audit_001.md`).

**Representation / translation.** A *route* from Π to Π′ is a triple r = (φ, S, ψ):
φ maps an instance p ∈ Π to φ(p) ∈ Π′, S is a solver for Π′, and ψ maps a solution y′ of φ(p) back to a
candidate y for p. The route is **valid on p** if V_Π′(φ(p), y′) = 1 implies V_Π(p, ψ(p, y′)) = 1, and, for
decision problems, if answers agree. A route is **valid on Π** if valid on every p ∈ Π. This is a Levin
(solution-preserving) reduction when φ, ψ are polynomial-time.

**Structure preservation.** For operations f on Π and g on Π′, φ is a homomorphism for (f, g) if
φ ∘ f = g ∘ φ (the square commutes). Only the operations the task needs must commute; an analogy that preserves
some structure but not the task-relevant structure is an **invalid mapping** even if it "looks" right.

## 3. Three levels of optimality (never conflated)

1. **Solution optimality**: the output y is the best admissible answer (optimisation) or a correct one (decision/search).
2. **Trajectory optimality**: y is obtained with the least cost among routes in a stated set R (algorithms × representations).
3. **Meta-optimality**: the procedure M that *chooses or discovers* the route has least expected total cost on D,
   including the cost of discovery, failed attempts and verification, over a stated amortisation horizon N.

An optimal answer can come from a bad algorithm; an optimal algorithm may be infeasible to discover; a fastest
algorithm may not exist at all (Blum speedup). Every AXIOM claim names its level.

## 4. Cost model

Total cost of solving p by route r, with route-discovery cost amortised over N instances:

    C_total(p; r, N) = C_recognise(p) + C_encode(p) + C_solve(φ(p)) + C_decode + C_verify + C_discover(r) / N

* Primary unit: **counted primitive operations** (each solver's counter is defined in its docstring: clause-literal
  visits, edge relaxations, node expansions). Counters are only compared when they count the same kind of memory
  touch; otherwise wall time is used.
* Secondary unit: CPU time (`time.process_time_ns`), single thread, median of repeats, on the hardware in
  `results/hardware.json`.
* Memory, energy and FLOPs are recorded when measurable; energy is not measured in AXIOM-002.
* Costs may not be hidden in a pretrained model, an oracle, or preprocessing. An oracle arm is always labelled as
  an upper-bound reference, never as a method.
* Amortised and per-instance costs are reported in separate columns.
* **Robustness rule (added after REVIEW_001).** Every op-level site is charged, and costs are cross-checked
  against CPU time. A cost ratio is called directional only if its CI excludes 1 under every accounting variant
  considered (including CPU time). Otherwise it is reported as "no robust direction". Small ratios (within
  [0.5, 2]) proved sensitive to implementation overheads in E001; only large separations have survived so far.
* Trivial per-instance optimality (an algorithm that hard-codes the answer) is excluded by requiring every route to
  be a fixed program that is run, unchanged, on all instances of the test distribution.

## 5. Evidence rules

* Each experiment is preregistered in `experiments/registry.json` with hypothesis, prediction, success/failure
  criteria, config, seeds, and reproduction command **before** it runs. Predictions are scored afterwards,
  misses included.
* Verdict scale: SUPPORTED WITHIN SCOPE · REVISE · INCONCLUSIVE · CONTRADICTED · FALSIFIED WITHIN SCOPE.
* Exploratory and confirmatory runs are labelled. Confirmatory thresholds are fixed after pilot calibration and
  before test data are inspected.
* Every "it works" needs a negative control that fails; every "nothing found" needs a positive control that is found.
* Claims are tagged: PROVED · COMPUTED-EXACT · MEASURED · ASSUMED · CONJECTURE.
* Canonical structure is available to generators, oracles and verifiers only. Blind solvers receive a sanitised
  surface object (`axiom/universe/core.py: BlindInstance`); tests enforce this.
* Committed results in `results/` are evidence and are never overwritten; reruns go to `scratch/`.
* Retracted claims are marked WITHDRAWN where they were made, with the reason.

### 5a. How a negative result is read (owner's standing principle, added 2026-12-20)

Whenever an experiment produces a negative result, its reading distinguishes, wherever possible, between:

| kind | what would show it |
|---|---|
| **Implementation failure** | a positive control of the same size that also fails; a bug; a test that does not run what it says |
| **Architectural limitation** | the system cannot even represent the solution: hand-set or directly fitted weights fail too |
| **Learning or optimisation limitation** | a solution exists in the same system (shown by construction or stronger supervision), but training does not find it |
| **Insufficient compute or training** | performance still rises with steps, data or size at the point where the run ended |
| **Fundamental mathematical impossibility** | a proof under stated assumptions. A failed experiment never shows this |

* The reading states **explicitly which of these remain unresolved**. "Not tested" is a valid entry.
* Unsuccessful experiments are preserved. Disproven claims are withdrawn.
* A broader hypothesis is not dropped because one instance of it failed, and it is not kept alive by relabelling that failure either: the failed version stays failed.
* This complements X9's separation of representable, reachable within budget, and learned.

## 6. Scope of this charter version

AXIOM-001 (foundations) and AXIOM-002 (synthetic universe, first two families) are in scope. No neural model is
trained before the universe, verifiers and baselines exist and are tested. HRLR (H3) and adaptive structure (H2)
have **no evidence** under this charter version.
