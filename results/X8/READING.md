# X8 gate: does the strong conventional solver already exploit "cheap certificate" structure? (exploratory, before design)

Code `experiments/x8_gate.py`, run with /opt/homebrew/bin/python3 (scipy 1.17.1 HiGHS, networkx). Output `gate.txt`.

|family|HiGHS MILP|specialised certified algorithm|
|---|---|---|
|assignment, n = 150 (totally unimodular)|optimal at node 1, 0.26 s|Hungarian-type (scipy), 0.0008 s, same optimum|
|general matching, n = 120, p = .15|LP relaxation already integral, node 1, 0.007 s|blossom (networkx, Python), 0.025 s|
|2-SAT, 3,000 variables, 0.95n clauses|settled in presolve (0 nodes), 0.005 s|SCC, 0.006 s|

**Reading.** In the classic cheap-certificate domains (LP duality and its integral cases), a generic MILP solver
already gets the structure for free: one node or presolve.
- What "discovering the structure" could still buy is constant-factor wall time, from swapping generic LP for a
  specialised algorithm: up to ~300× for assignment here, none for matching or 2-SAT. It buys no reasoning steps.
- **Consequence for the longitudinal design:** discovered relationships can only matter where the *natural*
  formulation is hard for the strong solver (many nodes, or slow), while a hidden reformulation is easy and
  certifiable.
- Next gate (X8-G2): find at least 3 such families before building anything. If none, the longitudinal experiment
  has no room against HiGHS.

## Gate 2: natural formulations that ARE hard for HiGHS (exploratory; `experiments/x8_gate2.py`, `gate2.jsonl`, 60 s limit)
|family (natural MILP)|n|HiGHS|hidden structure + certificate|
|---|---|---|---|
|1‖ΣwC (disjunctive big-M)|8|optimal, 526 nodes, 0.2 s|Smith ratio sort, 7e-5 s, same optimum|
|〃|12, 16, 20|**time limit**; incumbents 0, +1.6%, +3.4% above optimum|sort, < 1e-4 s|
|TSP whose metric is secretly a line (MTZ)|10, 15|optimal; 843 nodes 0.4 s, 39,397 nodes 17 s|sweep; certificate = 2 × span, 2e-5 s|
|〃|20, 25|**time limit** (incumbent optimal, unproved)|same|
|bottleneck path|–|**row INVALID**: my union-find ignored edge direction while the MILP is directed, so the answers disagree. Withdrawn; not used.|–|

**Reading.** Room exists where the natural formulation is weak (big-M orderings, subtour constraints) and the
hidden structure is a rule with an instance-level certificate. Two valid families so far; the gate asked for 3.
The certificates used:
- Smith: Σ_j w_j p_j + Σ_{i<j} min(w_i p_j, w_j p_i) is a lower bound that the ratio order attains (the cost is
  pairwise separable). Cited from memory; the code checks the ratio order, not this bound.
- TSP on a line: any tour covers the span twice.
These certificates rest on textbook theorems, checked here at instance level only for the line bound.

## Count before build: how much can relation ordering save? (2026-12-19, after addendum 2)
L-rel and L-norel (addendum 2) differ only in the order of candidates within one size level. `engine.discover` checks candidates one at a time, so order can change the evaluation count, and the contrast is not empty by construction. Ceiling on the training families with no library ([order_ceiling_train.txt](counts/order_ceiling_train.txt), [script](../../experiments/x8/count_order_ceiling.py)). The ceiling is the evaluations spent on the final size level before the accepted program, i.e. what a perfect within-level order would remove.

|family|plain-order evals|of which earlier levels|accepted program|max saving|
|---|---|---|---|---|
|T1|5|0|5|0|
|T2|40|2|5|33|
|T3|6|0|5|1|
|T4|194|51|5|138|
|T6|5|0|5|0|

- Total: 250 evaluations, of which at most 172 (69%) can be saved, almost all on the two composed rules (T2, T4).
- So the contrast has power only on families whose rule is a composition several nodes deep. The absolute stakes are tens to low hundreds of evaluations per family.
- Held-out ceilings are counted at the expressibility gate, before any arm runs.

## Expressibility gate and library-reach count (2026-12-19; count before build, before any arm code exists)
Run on the frozen DSL and the frozen held-out families. Forecasts are in the script header ([gate_expressibility.py](../../experiments/x8/gate_expressibility.py); output [gate_expressibility.txt](gate_expressibility.txt); follow-up [gate_followup.txt](gate_followup.txt); reach count [counts/library_reach.txt](counts/library_reach.txt)).

|family|expressible in the frozen DSL?|plain search ≤ size 6|textbook program in the DSL|solved by a training rule after renaming?|
|---|---|---|---|---|
|H1 fractional knapsack|**no**: the solution type 'fractions' is not a DSL type|n/a|none|n/a|
|H2 interval partitioning|**no** exact program ≤ 6 (228 programs); listsched assigns by load and ignores overlaps|0 exact, 0 near|none|no|
|H3 1‖ΣU_j|yes, size 10: gpack(argsort(p), mul(le(d, col d), p), d), exact 35/35|0 of 16|size 10|DSL training programs: **none**; S-train greedy_add(p, asc): yes (equals Moore–Hodgson on 2000/2000)|
|H4 F2‖C_max|yes, size 18 (Johnson by key −1/p₁ or +1/p₂), exact 35/35|0 exact, 36 near (≤ 5%) of 2,488|size 18|no|
|H5 1‖ΣT_j (negative control)|no exact program ≤ 6|0 exact, **0 near**|none|no|
|H6 0-1 knapsack (negative control)|no exact program ≤ 6|0 exact, 0 near|none|S-train accepted greedy_add on **6/20** validation draws; that rule is exact on only **21/30** test instances|

**Forecast scores.** H1 hit; H2 hit; H3 expressible hit; "H3 solved by a training rule" split (yes for S-train, no for DSL programs); H4 both hits; H5 both missed (no program ≤ 6 passes even at 5%); H6 both hits.

**Library reach** (upper bounds on every registered library arm; [script](../../experiments/x8/count_library_reach.py)):
- Plain search finds T1, T2, T3, T4 and T6, but **not T5 or T7** (reference sizes 13 and 10). *[Withdrawn for T7: true only up to size 7. See Correction 3.]*
- Library G1 holds the schemas of every subterm of every found program: 8 fragments, which share almost nothing beyond argsort(·).
- With G1, H3 is not reached at size ≤ 7 (12,510 evaluations).
- H3 is reached, exact on 30/30 test instances, **only with G2**, which adds T5's and T7's reference fragments as if they had been found. Its key fragment is le(d, col d).
- H4: see the line in the count file (filled in below).

**Corrections on the record.**
1. Addendum 2 §2 classified H3 as a disguised copy because the S-train specialist greedy_add solves it (2000/2000 confirmed here). X8_DESIGN's registered criterion asks instead whether a *training program* solves the family after renaming, and none of the DSL training programs does. H3 is therefore a disguised copy for the S-train arm only. For DSL arms it is a recombination, as originally labelled. Both readings will be reported; the stamped addendum stays unchanged.
2. Try-and-verify on 5 validation instances (n = 7), as used by S-train and the X8 engine, **accepts a false rule** on the NP-hard negative control H6 in 6 of 20 draws. Any X8 or F028 "exact" acceptance on 5 instances is therefore provisional until rechecked on a larger test set. The gate's DSL survivors were rechecked on 30 test instances.

**Gate verdict. — WITHDRAWN 2026-12-19 (see "Correction 3" below). The text is kept as written. It mistook a size cap of 7 for unreachability.**
- In the frozen design, H1 and H2 cannot be expressed, H5 and H6 are controls, and H3 is reachable only if T5/T7 fragments are supplied, which no arm can obtain because plain search never finds T5 or T7. H4 is expressible only at size ≥ 12–18 (see below).
- So **no registered library arm can win any held-out family**. The registered primary contrast (L-rel vs L-norel, summed over the expressible held-out families that are reached) has no data, and the held-out part of X8 is decided negative by counting.
- Following the design's own count-before-build step and the rule "do not build a tool until a count says it can win", the full arm suite is **not built** for the frozen design. This is a negative result about the testbed, not about the hypothesis.
- **Three structural causes:**
  - (i) held-out families were written blind to the DSL, so most are inexpressible or far out of reach;
  - (ii) library fragments are closed subterms with attribute holes only, never program-valued holes, so they cannot carry "sort by some key" or "pack in some order";
  - (iii) 5-instance acceptance is unsound.

  X9 is designed to fix these three.

## Correction 3 (2026-12-19, after the session resumed): the gate verdict above is withdrawn
**What was wrong.** `count_library_reach.py` searched to size 7 only. T7's known rule has size 10, H3's 10 and T5's 13, so "not found" said nothing about reach. Counting first ([count_sizes.txt](counts/count_sizes.txt)) shows only about 289,000 subset programs up to size 10, close to the engine's default budget of 200,000 evaluations. The search was then rerun without the cap ([deep_search.py](../../experiments/x8/deep_search.py), [deep_search.txt](counts/deep_search.txt)). It uses an enumerator checked to give the same sequence as the frozen one, and 200 fresh test instances per family:

|family|plain search, no library|exact on 200 fresh instances|
|---|---|---|
|T7|**found at size 10, 77,096 evaluations, 13 s**|200/200|
|H3|**found at size 10, 35,891 evaluations, 5 s**|200/200|
|T5|not found up to size 11 (826,950 evaluations, every program tried); reference size 13|–|
|H6 (NP-hard control)|nothing accepted up to size 10 (164,135 evaluations)|–|

**What this changes.**
- "Plain search never finds T7" is false. A library arm can therefore learn T7's fragments honestly, including le(d, col d), the fragment the told library G2 needed for H3.
- "No registered library arm can win any held-out family" is false as argued, and so is the decision not to build the arms. X8 is run as registered.
- "H1 and H2 cannot be expressed" is too strong for H2. H1 is inexpressible by type. For H2, no exact program of size ≤ 6 exists and none is known. Whether a larger one exists is **open**. (`listsched` can realise any room assignment through a suitable load vector, so the question is whether the DSL can compute that vector.)

**What still stands.** Structural cause (ii), no program-valued holes, stands: T7 and H3 share a packing skeleton with a different key, and the library cannot store "pack in some order". Cause (iii), five-instance acceptance, stands for S-train on H6.

**Three separate questions, answered separately.**

|family|representable in the DSL?|reachable by plain search?|learned by any arm?|
|---|---|---|---|
|T5|yes (size 13)|not up to size 11|not yet run|
|T7|yes (size 10)|yes, 77,096 evaluations|not yet run|
|H1|no (type missing)|no|no|
|H2|open|not up to size 6|not yet run|
|H3|yes (size 10)|yes, 35,891 evaluations|not yet run|
|H4|yes (size 10, found in the run; relies on the DSL's 1/0 = 10¹⁸. Size 12 proved below)|not up to size 8; larger sizes not exhausted|see RUN_READING|
|H5, H6|an exact program would put an NP-hard problem in P, for unbounded inputs|none found up to size 6 (H5) and 10 (H6)|not yet run|

**H4, the size-12 key is correct (proof).** The key is [p₂ ≤ p₁]/p₂ − [p₁ < p₂]/p₁, sorted ascending.
- Jobs with p₁ < p₂ get −1/p₁ < 0, so they come first, in increasing p₁.
- All other jobs get 1/p₂ > 0, so they come last, in decreasing p₂.
- That is Johnson's rule. Ties p₁ = p₂ may go in either group, and p ≥ 1 makes the division safe. Hence it is optimal by Johnson (1954).

The check agrees: 2000/2000 ([johnson_keys.txt](counts/johnson_keys.txt)), with sorting by p₁ alone failing on 1,103/2000. Size 12 is not claimed to be the shortest, because sizes 9–11 were not searched.
- The near miss 1/p₂ − 1/p₁ has size **8**. The output file's label "size7" is a typo, left in place. It is optimal on 1921/2000. At that rate 8 random instances would all pass about 72% of the time (0.9605⁸ = 0.725). It is now known development data and cannot serve as a blind test.

**The registered run is done:** see [RUN_READING.md](RUN_READING.md).
