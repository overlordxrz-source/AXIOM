# Research observations for subsequent experiments (recorded 2026-12-14, on the PI's instruction)

These are **observations and research questions, not results**. Recording them does not change E003's preregistered
evaluation (`research/preregistrations/E003.md`, registry id E003, amendment A1). Each one becomes an experiment only
through its own preregistration.

---

## O1. Meta-reasoning cost: the selector is itself subject to AXIOM's cost principle

**Evidence.** E002 and REVIEW_002:
- The learned selector's full feature pass cost a median 33% of a direct solve (13% for the generic features alone).
- The library's own recognisers refuse almost for free: the 2-SAT route stops at the first width-3 clause, and the
  hop route after one op.
- So deciding which representation to use could cost more than simply attempting one. Learned vs best static order
  showed no robust direction: 1.10× in ops, 0.975× in CPU.

**Statement.** The PI's framing: choosing a representation is itself a computation with a cost. It belongs inside
C_total and must be optimised under the same principles as the routes it chooses between. A selector that is
optimal *in its decisions* but expensive *in its deliberation* is not optimal.

**Questions for later experiments:**
1. **Adaptive reasoning budgets.** Deliberation should be allowed to grow with the stakes, meaning the expected
   cost spread between routes, which can be estimated cheaply from size alone. Does that beat a fixed feature
   budget?
2. **Cheap structural probes.** Use sampled features, or features read off the parse at zero extra passes. At what
   probe size does decision quality saturate?
3. **Early termination.** Run a route under a small op budget and switch if it has not finished (a restart or
   portfolio schedule). Compare this with deciding up front. Known results (Luby-style universal restart
   schedules, algorithm portfolios) bound what is achievable; prior art must be searched before any claim.
4. **Deliberation against experimentation.** Treat "trying a route" as a probe with a price, and choose between
   thinking (computing features) and trying (spending budget on a route) by expected value of information.
   **Measurable quantity:** the cost of a policy's decisions with its features made free, compared with its total
   cost. REVIEW_002 measured 1.005× S* with free features, against 1.10× with charged features. The gap is the
   price of deliberation.

**Required control for any such experiment.** The best static order, and the "try the recogniser" baseline, under
every accounting. E002 showed both are strong.

**First candidate.** E002b (already in HANDOFF): early-exit and sampled features, a single cost-sensitive
classifier, new seeds.

---

## O2. Emergent structural recognition: the polarity-balance signature

**Evidence.**
- The E002 regression trees separated parity formulas from everything else using `pol_imb`: the mean, over
  variables, of |positive occurrences − negative occurrences| / occurrences.
- Nobody designed it as a parity detector. The designer-intended group features never changed a decision.
- Every Tseitin variable occurs 4 times positive and 4 times negative, so pol_imb = 0. The matched random 3-SAT
  decoy has a median of 0.30. A flip twin has 0.25/n, below the learned thresholds at large n.

**What is exact here and what is only statistical.** Proved in one line:
- In a complete XOR group of width k ≥ 2, each variable appears in 2^(k−2) clauses positively and 2^(k−2)
  negatively: fix the variable's sign; the other k−1 signs are then constrained to one parity class of size
  2^(k−2).
- So **"every clause belongs to a complete XOR group" implies pol_imb = 0.** This is an exact *necessary* condition:
  a sound one-way invariant.
- The converse is false. Any CNF whose variables are each balanced has pol_imb = 0 without containing any XOR. For
  example, random 3-SAT with a balanced sign assignment per variable; a single clause together with its full
  negation pattern; or symmetric "both polarities" padding. So pol_imb = 0 is **not sufficient**. A rule "pol_imb ≈ 0
  ⇒ parity" is a **statistical signature** that is correct only on distributions with no balanced non-XOR formulas.
  E002's universe happened to have none.
- The learned rule is a *threshold* (pol_imb ≤ 0.004–0.02), not equality. So it also accepts slightly corrupted
  instances (flip twins), which then fail the exact recogniser and pay for it.

**Questions to measure, each in its own preregistration:**
1. **Precision and recall** of the learned threshold rule, and of the exact rule pol_imb = 0, as detectors of
   "complete XOR system". Measure them on the E002 test distribution, then on distributions that contain
   **balanced decoys**, which are adversarial false analogies.
2. **Robustness under corruption** (using E003's corruption levels): how does pol_imb move with g? Does the
   threshold rule degrade gracefully, or does it misroute?
3. **Signature against invariant.** A *discovered invariant* would be a test that is exact in both directions, or a
   necessary condition the system *knows* is only necessary and pairs with a certificate (here, the exact group
   check). A *learned signature* is a correlate that holds on the training distribution. **Operational test:** the
   system's behaviour on balanced decoys. A signature-learner misroutes them; an invariant-user pays one exact check
   and refuses.
4. **Can a learner be made to prefer invariants?** For example, reward features that are exact under every
   corruption seen in training, or require each fast signature to be paired with a cheap certificate check. This
   leads towards the PI's long-term target.

**Prior-art check (2026-12-14, secondary sources only):** SATzilla's feature set already contains per-variable positive/negative occurrence-ratio statistics (prior-art matrix, 'Added 2026-12-14'). Learning to use a polarity-balance feature is therefore not new; O2's open part is the exact-invariant link and its behaviour on balanced decoys.

**Prior art still to search:** learned SAT-instance features (SATzilla-style feature sets include
variable-occurrence and polarity statistics), and structure detection in SAT preprocessors (XOR, AND-gate and
cardinality detection).

---

## O3. Library diversity (after E003, on the PI's instruction)

E002 showed that outside unsatisfiable parity the oracle saves only 2% (A2/A0b = 0.978). Meaningful tests of
selection, and of discovery, need **genuinely diverse families**: route choices that are expensive when wrong and
not cheaply refutable. These are queued in HANDOFF after E003:
- conservation and flows (max-flow ↔ bipartite matching);
- symmetry and permutation problems;
- optimisation and assignment;
- shortest paths with defects (a partial-structure analogue of E003, for transfer).

**Long-term objective (PI, 2026-12-14).** Not learned solver dispatch, but autonomous **discovery, decomposition,
composition and optimisation** of reasoning representations. The ledgers judge every step against that target. A
dispatch result is recorded as dispatch.

## O4. Existence, visibility, applicability and utility are four different properties (PI, 2026-12-14)

**Source.** The PI asked, after E003b, that this be recorded as an explicit theoretical observation. The definitions
below are my formalisation. The evidence column cites reviewed experiments only.

Fix an instance x, a candidate structural representation S (for example "x implies the XOR system A·y = b"), a
system with a set of recognisers R and repairs T, and a cost budget B.

| property | definition | what it depends on |
|---|---|---|
| **existence** | x semantically has S: every model of x satisfies S, or x is equivalent to S plus a residual | x and S only |
| **visibility** | some recogniser in R, applied to x after a sequence of repairs from T, outputs S exactly within budget B | x, S, R, T, B |
| **applicability** | once S is recovered, the route that uses S can run on x and answer: its preconditions hold, size caps are not exceeded, and the residual can be reconciled | x, S, the route |
| **utility** | the full cost of answering x by the route through S is below the best alternative available: C_total(via S) < C_total(best other) | x, S, the route, the alternatives, the cost model |

**Each property can hold without the next. Witnesses from AXIOM:**

- **Existence without visibility.** In E003b's shortened groups, the formula still implies every XOR (checked by
  brute force at small V). Yet exact recognition misses them, and CryptoMiniSat's recogniser misses them at g ≥ 8.
  They become visible only under the subsumption repair.
- **Visibility relative to the recogniser.** In E003b's split groups, the structure is invisible to exact recognition
  and to the subsumption probe, but visible to CryptoMiniSat after variable elimination. Visibility is a property of
  the (x, R, T) triple, not of x.
- **Visibility without applicability.** In E003, the interface of R3c exceeded 20 variables, so the route refused
  even though partial structure was recovered. The learned selector lost 5× by not modelling this.
- **Applicability without utility.**
  - In E001b, satisfiable parity instances are recognised and solved by Gauss elimination, with no robust saving over
    DPLL.
  - In E003, the g = 1 saving is a tail effect: the median instance ratio is about 1.
  - In E003b, where CMS already sees the structure, handing it over saves nothing (handover ratio about 1.0).
- **Utility is baseline-relative.** In E003, partial translation beat DPLL without learning, but CDCL needed 0
  conflicts on the same corrupted instances.
- **Corruption can destroy existence itself.** In E003, a flip lets a vertex take the wrong parity and turns UNSAT
  instances SAT. That is a change in existence, not in visibility, and E003 confounded the two.

**Consequences for AXIOM's design.**

1. **A repair is a transformation that raises visibility while preserving existence.** E003b's subsumption and
   elimination repairs are two hand-written instances, and they composed. The long-term objective (the PI's) is a
   system that *discovers* such repairs.
2. **Each property needs its own measurement.**
   - Existence: by semantic checks, such as brute force or certificates.
   - Visibility: by recogniser outputs, per recogniser.
   - Applicability: by refusal rates and preconditions.
   - Utility: by C_total against the strongest available alternative, reported as mean, median, tail and
     budget-dependence separately.

   An experiment that reports only utility cannot tell which of the four failed.
3. **For learned selection (E004):** the model should predict applicability and utility separately, and be charged
   for probes that buy visibility. E002/E003's single cost regression conflated all four.
4. **For HRLR (H3):** a continuous latent workspace makes structure visible *by construction* if it learns encodings
   in which structurally equivalent inputs map close together. That is testable: latents of different surface
   encodings of the same structure should coincide, which is the held-out-encoding test of H3-E1. Whether the latent
   also carries *utility* is a separate question: does acting in latent space (transformation prediction) answer
   correctly and cheaply?

**What this observation is not.** It is a set of definitions and witnesses, not a theorem and not a result. Stated as
a testable claim: an experiment that measures the four properties separately should find instances in every
"holds / fails" pattern that is not ruled out by definition. E003b already exhibits several.
