# F018 draft (NOT registered, nothing run) · Optimal structure shared across different problems

Follows [F017](F017.md): "invariants shared *across* problems, not only across one problem's optimal trees" (owner's direction, 2026-12-17). Same model as F015/F017: n worlds, uniform prior, binary truth f, binary tests with positive prices, reduced trees, cost = expected total price. A *promise* S is the set of worlds still possible at a node; A*(S) is the set of tests minimising expected cost from S.

**Fact 1 (locality; Bellman's principle, no novelty).** V*(S) and A*(S) depend only on f, the tests and their prices restricted to S. So if problems P and Q agree on a *module* M (same worlds, truth and priced tests restricted to M), then A*_P(S) = A*_Q(S) and V*_P(S) = V*_Q(S) for every S ⊆ M. In this model the optimal-choice relation is an exactly transferable invariant on shared promises. To check: the uniform prior conditioned on S is the same in both problems, and Q may have extra tests that are constant on M.

**What is not trivial, and is the question.**
1. *Reach.* Exact sharing is useless unless optimal reasoning in both problems actually arrives at promises inside M. Define the reuse rate R(P, M) as the probability, over worlds in M under the uniform prior, that every optimal tree of P passes through a promise S ⊆ M with |S| ≥ 2 before determination. How large is R for random hosts, and what predicts it (relative size of M, how well a cheap test separates M from the rest, the price of that test)?
2. *Approximate modules.* If Q agrees with P on M except for ε changes (one truth value flipped, or prices perturbed by δ), how far does A* on promises inside M move? F017's margin certificate gives a sufficient condition; the question is how conservative it is here.
3. *Composition.* For a disjoint union of problems with a cheap test that routes between them (P ⊕ Q), is Opt(P ⊕ Q) exactly "route, then Opt(P) or Opt(Q)"? It is not always: an expensive test useful in both parts may be worth asking before routing. Count how often it fails, and what the failure shares.

**Forecasts (to be timestamped before any code runs; n = 6–8, exact rationals, random instances as in F017).**
* H1 (.99, control) Fact 1 holds on every instance pair built with a shared module. A violation is a bug.
* H2 (.60) For random hosts with |M| = n/2, the mean reuse rate R is below .5: optimal reasoning usually splits M before isolating it, so most exactly-shared structure is never reached as a unit.
* H3 (.55) R increases with the existence of a single test whose partition equals {M, rest}, and is ≥ .8 when that test is the cheapest.
* H4 (.50) In P ⊕ Q with the routing test at the median price, "route first" is optimal in ≥ 70% of instances. In the failures, the first test asked is useful in both parts (it splits both P and Q).
* Negative control: host pairs with *no* shared module (independently drawn). Shared A* on promises of equal size occurs only at the chance rate expected from equal truth and price patterns.

**Link.** For HRLR, this is the mathematical form of "a sub-solution learned in one problem is reusable in another". Reuse is exact when the module is shared and is *reached*. The open quantity is reach, not equality. For the Vagalinski Conjecture, it is one candidate for a "transferable structure of computational optimality" in a precise, restricted sense. It is not a universal claim.

**Prior art to check before any claim:** optimal substructure and dynamic programming (standard); options and subgoals in hierarchical reinforcement learning (Sutton, Precup and Singh 1999) and transfer of options; decision-tree and test-sequencing literature (Garey 1972; Hyafil–Rivest; sequential testing, Ünlüyurt 2004 survey); module reuse in program synthesis (DreamCoder).
