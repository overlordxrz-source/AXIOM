# F019 rev 3 design note (2026-12-18, NOT registered): which set-level properties of optimal trajectories are not forced?

**Prior art in the repo.** F018 studied maps *within* one domain (relabel, module, quotient, price transform;
reviewed and corrected). F019 rev 2 (reviewed) closed price perturbation: survival among tied optima is a
random-utility choice set by overlap, and in lattice paths the sign is nearly forced.

**Three candidate designs, each run through the "holds by construction?" gate before any forecast.**
1. *Exact cross-domain reduction* (a bijection between solutions that preserves costs): it carries Opt over
   exactly. **Forced. Excluded.**
2. *Lossy map between domains:* the fraction of Opt that is preserved is set by the map's cost distortion against
   the optimality margin. This is the same random-utility mechanism as rev 2. **Forced in sign; excluded unless it
   is compared with a distortion-margin null.**
3. *Reconfiguration connectivity of Opt under native local moves* (can every optimal trajectory be turned into
   every other by single moves, staying optimal?).
   - In **policy form** (one action per state) Opt is a product of per-state optimal action sets, by Bellman.
     So it is **always connected: forced, excluded**.
   - In **trajectory form** it is not forced. Shortest-path reconfiguration under single-vertex changes is
     PSPACE-complete in general (Bonsma 2013; framework: Ito et al. 2011). Optimal matroid bases are always
     exchange-connected (classical). **Prior art exists for the worst case. The typical case on random instances,
     compared across domains, is what remains.**

**Exploratory count** (seed 777000+, not F019's; [script](../../../experiments/f019_rev3_connect_count.py),
[output](../../../results/F019_rev3_explore/connect_count.out)). Monotone lattice paths, corner-flip moves.
- Forecast, made before running: ≥ 5% of tied instances disconnected, p = .8. **Hit.**
- **51–72% of tied instances are disconnected** (k = 5, 6; W = 2, 3, 5, 9; mean |Opt| 2.3–8.0).
- Controls behaved: all paths together are flip-connected (one component), and a planted far-apart pair gives two
  components.

**Why this is not yet an invariant.** With i.i.d. integer weights, the chance that two trajectories tie depends
mainly on the size of their symmetric difference: fewer differing elements means fewer sums that must balance.
That single **tie-geometry mechanism** sets both the overlap effects of rev 2 and this connectivity rate. So any
rev 3 claim must beat a **tie-geometry null**: Opt resampled with the same size and the same distribution of
pairwise symmetric differences, but with no further structure.

**Proposed rev 3** (to register, with forecasts and stamps, in a later session).
- Domains: lattice paths (corner flips), test trees in trajectory form (the move to be fixed in advance: one
  subtree swap at one node), and spanning trees (edge exchange; must be connected by the matroid theorem — the
  positive control).
- Statistic: connectivity of Opt minus its tie-geometry-null expectation, per domain.
- A cross-domain invariant would be a **sign or ordering of that excess that holds in all three domains and is
  not predicted by the null**. The gate: compute the null first. If it already predicts the observed connectivity
  within noise, stop: everything is tie geometry.

## Verdict 2026-12-18: rev 3 PARKED

**The test that decided it.** Name one outcome of rev 3 that would bear on the question as the repo records it
(BRIDGE_SOURCES: *whether radically different problems share a mathematical structure that determines the most
efficient way to reason*). I could not.
- "The connectivity excess over a tie-geometry null has the same sign in three domains" is one statistic computed
  three times. It is not a structure the problems share.
- The null itself ("same distribution of pairwise symmetric differences") is a constrained-sampling problem with
  its own risk of being wrong.

F017 (an identity), F019 rev 2 (a known mechanism; its D2 sign was forced) and this rev 3 are the same kind of
design: statistics of Opt within one random-weight instance. Each time, the instance generator explained the result.
That line is closed for the conjecture. The exploratory connectivity count stays on file as a measured fact.

## Candidate for the next Vagalinski design: the value of adaptivity as a cross-domain structure (not registered)

F010 now has an exact **adaptivity gap**: A/N → 9/13 (Corollary 2.8 of the manuscript), with an explicit mechanism,
*certification by order* (reading a₂ certifies a₁ to within a₂/8).
- **Question.** In a radically different "acquire information, then decide" problem, is the minimax gain of adaptive
  over fixed acquisition set by the same kind of mechanism: implication between observations, where one observation
  certifies another? Is the gap predicted by an implication or certification structure that can be computed without
  solving the problem?
- **Excluded by construction.** An exact cost-preserving reduction from F010 would force the answer. The content
  must be a predictor that is computed from the problem's *observation-implication structure alone* and that
  forecasts the exact gap in a domain where nobody imposed it.
- **Domain constraint (found 2026-12-18).** F015/F017 test trees minimise the expected test price to certainty, not
  the worst-case decision error under a read budget. So they are not the same objective, and a budgeted variant
  would have to be built. Before any design, read the **adaptivity-gap** literature: stochastic knapsack
  (Dean–Goemans–Vondrák), stochastic probing (Gupta–Nagarajan–Singla), and adaption in information-based
  complexity (already partly read for F010). All of it is UNVERIFIED from memory and must be read in full. The
  concept is established. What would be new is a *structural predictor of the gap that transfers across domains*.
- **Gate before registering.** Write the predictor down. Compute it and the exact gap on F010 (where both are known)
  and on one other domain with an exact solver. Continue only if the predictor is fixed before the second domain is
  solved.

### Prior-art check on the candidate (2026-12-18, search results only; nothing read in full yet)
The adaptivity gap is an established theory in **stochastic probing** (expected value, independent random items),
and its known bounds are already **organised by the structure of the objective**:
- constant for submodular objectives (Gupta, Nagarajan, Singla et al., arXiv 1608.00673);
- at most 2 for monotone submodular multi-value probing (Bradac, Singla, Zuzic, arXiv 1902.01461);
- logarithmic for XOS objectives of small width;
- O(log² n) for monotone norms (Li, Liu, Zhang, arXiv 2504.15547);
- Ω̃(log² n) lower bound under downward-closed constraints (arXiv 2604.00437);
- the original definition is for stochastic knapsack (Dean, Goemans, Vondrák, FOCS 2004).

**Consequence for the candidate.** "A structural class determines the value of adaptive reasoning, across problems"
is already a theorem-level programme in the stochastic setting, so it cannot be claimed as new. What these results
(as summarised) do not cover is the **worst-case (minimax) setting with order-constrained inputs**, which is where
F010's exact 9/13 lives, and **mechanism-level predictors** such as certification by implication, as opposed to
function classes. Any registration must (1) read 2504.15547's related-work section and 1608.00673 in full, and
(2) state the claimed difference from this literature in one sentence before forecasts are fixed.

**Read 2026-12-18:** Li–Liu–Zhang, arXiv 2504.15547v2: abstract, §1 (definitions, Theorems 1.1–1.4, Table 1), and
§1.1 *Other related work* read verbatim. The fetch was truncated after §1.3.1; the bibliography was not seen.
- **The cited gaps are all for stochastic probing with independent items, organised by objective class or
  constraint type:**
  - coverage: constant;
  - monotone submodular: ≤ 3, and 2 for multi-value probing;
  - matroid-constrained submodular: exactly e/(e−1);
  - XOS of width W: O(log W);
  - symmetric norms: O(log n);
  - p-supermodular norms: O(p);
  - general monotone norms: O(log² n), new in this paper;
  - lower bounds up to 2^{Ω(√n)} for some monotone objectives.
- **Not found there:**
  - a worst-case or adversarial-input setting;
  - order-constrained inputs, or a decision made after a later query;
  - any characterisation of the gap by how observations certify or imply one another.
- So the candidate's difference stands, within what was read: an exact minimax gap on order-constrained inputs,
  predicted by an observation-implication structure.

## Gate step 1: the predictor, fixed on F010 before any second domain (2026-12-18, not registered)

**What F010 shows** (manuscript, Corollary 2.8): A/N → 9/13. The prefix reader alone gets B/N → 3/4. The rest
(3/52) comes from **certification by order**: reading a₂ and finding it small bounds a₁ ∈ [0, a₂], so a₁'s read is
saved and spent further down the list.

**Contrast case, to read before relying on it (UNVERIFIED, from memory):** for integrating *monotone* functions
from n evaluations (an order-constrained input class with a *linear* target), adaptive evaluation is known not to
beat the best fixed design (attributed to Kiefer 1957; Novak's survey of adaption covers it). If that holds, order
constraints alone do not create an adaptivity gap, and the F010 gap needs the **decision structure** (a later query
t, and position-dependent weights).

**Candidate predictor P (stated before testing any second domain).** Let the *certification-only adaptive value*
C be the best value of a reader whose only adaptive act is to **skip an item whose relevant range is already
certified by order relations with items read so far**, and spend the saved read on the next item of the fixed
prefix order. Prediction: **C = A**, i.e. all of the adaptivity gap is captured by pairwise order-certification
skips.
- F010 check, to be done exactly: is the parity reader a certification-only reader in this sense? It reads a₂
  first, and on a small a₂ skips a₁. If yes, P holds on F010 by the existing theorem. If it needs other adaptive
  acts, P is already false.
- **Second domain:** a problem with order-implications between observations, a decision made after a later query,
  an exact solver, and where C and A can both be computed. A natural first candidate is **monotone threshold
  classification**: points on a line, a monotone 0/1 label, K label queries, then a classification query, with a
  minimax misclassification weight. It must be checked first that this is not an exact reduction of F010, which would
  be excluded by construction.
- **Kill rule:** if C < A in the second domain by more than numerical noise (exact arithmetic: any gap), P is false
  as a cross-domain predictor. If C = A there **and** the monotone-integration contrast is confirmed (C = A = N),
  P is a candidate structure. Record either outcome.

### F010 check of predictor P (2026-12-18), with a definition refinement disclosed before any second domain
- **The parity reader (manuscript Def. 4.3, Lemmas 4.1–4.2) is not certification-only in the literal sense above**
  ("skip, then take the next item of a *fixed* prefix order"). After a skip of a₁ the budget parity flips, and so does
  which tail item is read next. The read *order* is a fixed function of the state (offset, remaining budget), but the
  state depends on earlier skips.
- **Refined definition (made after looking at F010, before any second domain).** A reader is *certification-only*
  if, at every state, its next candidate item j(state) is a function of the state alone, and its **only**
  value-dependent act is: skip j when j's feasible range (given the order constraints and the values read so far) is
  at most τ(state) times the current scale; otherwise read j.
  - Under this definition the parity reader is certification-only. K odd: read the first tail item (τ = 0). K even:
    read the second tail item, then skip the first if its range [lo, a₂] is narrower than c·scale.
  - So **P holds on F010 by Theorem 2.5**.
- **Risk found: P may be automatic in one-dimensional order domains.** In monotone threshold classification, the
  optimal adaptive strategy is binary search. That is also certification skipping: a label read at the midpoint
  certifies a whole side. So a second domain built on a total order would probably confirm P **by construction**.
  The first candidate (monotone threshold classification) is therefore **withdrawn**.
- **Requirement for the second domain:** implications between observations that do **not** come from a total
  order, and a value-dependent choice that is not obviously a skip. Candidates to examine (count before building):
  - short-circuit evaluation of Boolean formulas (AND/OR trees) under a read budget with a weighted error cost,
    where certification means that one leaf fixes a subtree;
  - shortest paths with edge-weight probes, where certification means a probed lower bound rules out a route.
  Either may still make P automatic. The by-construction test (write the general argument for why P would hold
  automatically, and look for where it breaks) comes **before** any forecast.

### WITHDRAWN (2026-12-18): predictor P, both forms
P as a universal account is falsified by the multiplexer (decided in the F020 preregistration before computing).
The narrower P_impl ("without irrelevance, certification skips explain the gap") is falsified by F020 R2: 40 BY
instances at n=4, K=2, one checked with separate code. See [F020 reading](../../../results/F020/READING.md). The
surviving content is the F020 decomposition itself (predictability, irrelevance, and an order-switching remainder),
not a predictor.

### WITHDRAWN (2026-12-18): "mechanism shares as a cross-domain invariant"
F021 shows that the F020 shares (exact predictability, irrelevance, remainder) change with the resolution of one
domain (discretised F010: remainder 0 at g ≤ 4, .63–.93 at g = 8). So comparing shares across domains would measure
the definition. The value-of-information framing is known (Howard 1966; adaptive submodularity). The Vagalinski line
now has no live predictor. Next: bring the owner in (analogy-bridge) rather than design F022 alone.
