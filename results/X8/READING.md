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
