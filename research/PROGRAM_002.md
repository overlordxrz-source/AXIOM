# Program 002: after E003b (plan, not a preregistration)

**Written** 2026-12-14, while E003b's confirmatory run was in progress. **Source:** the PI's direction of 2026-12-14.
Each item below gets its own preregistration before any data; nothing here is evidence.

**North star (PI).** SAT is the controlled laboratory, not the product. The target is autonomous discovery,
decomposition, composition and optimisation of transformations. Selecting among hand-written solvers is a
stepping stone, and every experiment says which of the two it tests.

**Architectural principle under test (PI, after E003).** A reasoning system must learn both the *utility* of a
representation and the *boundaries of its applicability*. The work order follows from this:

1. explicit applicability models;
2. cheap probes;
3. refusal-aware routing;
4. adaptive fallback;
5. learned complexity, only when simple deterministic guards leave measurable room. E003b's oracle-vs-guard gap
   measures that room.

## Order and dependencies

| id | question | depends on | can start |
|---|---|---|---|
| E004 | refusal-aware representation selection | E003b (guards and the room left), E003 (misrouting) | after E003b review |
| E005 | substantially different mathematical families | — | now (generator work) |
| E006 | do selection and composition transfer across families? | E004, E005 | after both |
| H2-E1 | structural pruning, growth and abstraction reuse | — (independent of H1) | now, with numpy only |
| H3-E1 | smallest viable HRLR prototype | — (independent of H1) | design now; training needs a decision on torch |

## E004: refusal-aware representation selection

**What is tested.** The E002 and E003 selectors predicted a route's cost where it answers, and failed where it
refuses. E003 lost 90% of its learned arm's excess cost to one misrouting into a size-capped refusal. E004 models
three things per route:

- applicability, meaning P(the route answers);
- cost given that it answers;
- cost of a refusal, meaning the probe cost before the refusal.

It routes by *expected* total cost, including the fallback chain.

**Arms**, in order of complexity:

1. **A — static cascade.** A fixed order with budgets.
2. **B — deterministic guards.** Size caps checked before running, probe-then-decide, and E003b's G-applic.
3. **C — learned applicability plus cost,** with features charged.
4. **D — C with budgeted early termination,** meaning try, then abandon at a learned budget.
5. **Oracle.**

**Distribution.** E002, E003 and E003b instances pooled, SAT and UNSAT, with *every* route able to refuse.

**Criterion.** C or D beats the best of A and B on the arithmetic mean (CI excluding 1) and the median, on held-out
levels and sizes. If not, the deterministic guards suffice on this library, and that is reported as a result. The
larger-V held-out test, skipped in E003, is mandatory here.

**Meta-reasoning cost (observation O1).** Deliberation is charged. Arm D tests "experiment rather than deliberate"
directly.

## E005: substantially different mathematical families

The current library is constraint satisfaction plus graph search. Families chosen so that **each has at least one
exact, beneficial and non-trivial change of representation**, with exact verifiers:

| family | instance | representations, with a known exact mapping | why it is different |
|---|---|---|---|
| linear algebra over GF(2) / Z | systems, rank, kernel | matrix ↔ constraint list ↔ graph | algebraic, not combinatorial |
| flows and matchings | bipartite matching, max-flow, min-cut | matching ↔ flow ↔ LP dual | duality and conservation laws |
| permutation groups | orbit, membership, order | generators ↔ Schreier–Sims chain ↔ graph automorphism | symmetry |
| integer arithmetic | modular equations, CRT | congruence list ↔ CRT form ↔ lattice | number theory |
| scheduling / interval problems | interval graph colouring, precedences | intervals ↔ graph ↔ sweep order | order structure |

**Gates for each family:**

- a generator with controlled difficulty, measured as in E003b;
- three surface encodings;
- an exact verifier, with planted-bug negative controls;
- one harmful and one beneficial translation, calibrating the harness both ways as E001/E001b did.

## E006: transfer

**Question.** Does an applicability model or composition policy learned on family set F1 reduce the samples needed
on a held-out family set F2?

**Comparison.** Training from scratch, and a policy that shares only generic features.

**Falsified within scope** if the sample efficiency on F2 is no better than from scratch, as a CI on the area under
the learning curve.

This is the first test of anything beyond dispatch inside one family.

## H2-E1: structural pruning, growth and abstraction reuse (independent of H1)

**Smallest test of H2-R.** A modular network (numpy only, ≤ 50k parameters) is trained on several *synthetic
domains that share hidden operators*. Examples: compositions of the same permutation and GF(2) operations under
different surface encodings.

**Arms**, at matched parameters and compute:

| arm | |
|---|---|
| B0 | dense |
| B1 | magnitude pruning |
| B2 | random prune and regrow |
| B3 | SET-style sparse training |
| B5 | modules scored by **held-out meta-validation transfer utility**, then grown, pruned and reused |

**Outcome.** Accuracy on an unseen encoding and an unseen composition, over ≥ 5 seeds and ≥ 3 budgets.

**Mechanism clause.** Ablating the modules B5 marks as reusable hurts transfer more than ablating random modules of
the same size.

**First step.** The domain generator, and a check that a dense model can learn the training domains at all (a
positive control) before any comparison.

## H3-E1: smallest viable HRLR prototype (independent of H1)

**Components.** A factorised relational workspace (role–filler binding with K slots of dimension d), a relation
module over slot pairs, and a **transformation-prediction** objective: predict the latent of the transformed
instance from the latent of the source and a transformation code.

**Task.** Small instances from the AXIOM universe under three surface encodings. The model must answer and also
predict the latent of the re-encoded or transformed instance.

**Baselines**, with matched parameters (≤ 1M) and compute: a transformer, a GNN, and a recurrent latent model.

**Mechanism tests (H3-M).**

- Swapping two instances' workspaces swaps their answers.
- A corrupted mapping degrades accuracy.
- A parameter-matched dummy workspace gives no gain.

**Collapse check.** A run whose transformation loss goes to 0 while the latents stay constant is invalid.

**Practical constraint.** numpy is enough for H2-E1 at ≤ 50k parameters. H3-E1 with baselines at ≤ 1M parameters
realistically needs an autodiff library: PyTorch, free, with CPU/MPS on the M-series Mac. Installing it is a
download, and needs the owner's yes.

## PI direction, 2026-12-14 (after the H3-E1 design review)

- **H2 at the meta level.** The PI wants to know whether a system can learn which connections are useful, and also
  *improve the mechanism that judges usefulness*. Eventually this extends to recursive optimisation of the pruning,
  growth, abstraction and reasoning-selection mechanisms themselves.
  - **Planned as H2-E2,** after H2-E1:
    - the utility estimator, B5's scoring rule, becomes a parametrised function (for example a weighted mix of
      ablation utility, gradient-alignment utility and magnitude);
    - its parameters are meta-learned across episodes, each one a domain held out *from the estimator's own
      training*;
    - the test is whether the meta-learned rule beats the hand-set rule on domains unseen by both.
  - **Recursion (H2-E3, later):** the same treatment for the meta-learner's own hyper-rule, with an explicit
    compute charge per level. This links to O1 (meta-reasoning cost).
- **Why before how.** The PI asked not to optimise HRLR into beating baselines, but to find *why* it succeeds or
  fails, and let that set the next architectural iteration. H3-E1 A3 adds causal interventions for this. H3-E1b
  studies the seed sensitivity and the TP-loss impairment as a separate experiment.
- **North star (restated by the PI).** Do the mechanisms underlying efficient problem-solving, abstraction and
  intelligence share a discoverable mathematical structure?
