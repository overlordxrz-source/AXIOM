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
