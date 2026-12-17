# F018 draft, revision 2 (NOT registered, nothing run) · Which maps between problems carry optimal structure?

Follows [F017](F017.md): "invariants shared *across* problems, not only across one problem's optimal trees" (owner's direction, 2026-12-17). Revision 1 (commit db907f7) framed this as problems sharing a module. **Advisor review, 2026-12-17:** that is Bellman's principle plus statistics. Two problems agreeing on a module are the same problem there, so the only real claim was a control. Revision 1 also stated Fact 1 on test *names*, which is false when different tests restrict to the same partition. Revision 1 is kept in git history; this revision replaces it.

**Model (F015/F017).** A problem P = (worlds W, uniform prior, binary truth f, tests with positive prices). A test is identified with the partition it induces. For a promise S, A*_P(S) is the set of **partitions of S** induced by cost-minimising tests (tests modulo restriction to S), and V*_P(S) is the optimal expected cost.

**Question.** For a map φ from problem P to problem Q, how much of the optimal-choice relation transfers? Measure at the set level (F017's lesson): the fraction of promises S, reachable by some optimal tree of Q, whose A* corresponds to A* at the matching promise of P. A cross-problem invariant in this model is then a *class of maps that preserves Opt*, exactly or within a certified margin.

**Map classes, cheapest first.**
1. *Relabeling of worlds and tests; scaling all prices by c > 0.* Opt corresponds exactly. Positive control.
2. *Module embedding.* Q restricted to M ⊆ W equals P. A* agrees on every promise inside M. Control (revision 1's Fact 1, stated on partitions).
3. *Order-preserving nonlinear price transform* p ↦ g(p). Not exact in general; measure the surviving fraction of A*.
4. *Quotient (abstraction).* Q merges worlds of P that share f; a test of Q is defined only if it is constant on merged classes; P may have extra tests that split classes. This is the owner's C001 ("abstractions that preserve answers to a specified family of questions"). It links F010 (what must be retained), F015 (decision sufficiency) and CEGAR-style refinement. Questions: when does an optimal tree of Q lift to an optimal tree of P? When the lift fails, is it always because some test of P that splits a merged class is cheaper than the route through Q, i.e. a single distinguishing question?
5. *Extension.* P adds tests to Q. Which A* entries survive, and does the surviving set equal "entries whose margin exceeds the new test's best advantage"?

**Cheapest decisive step first (before any forecast).** Enumerate exhaustively at n = 4 and n = 5 (all truth functions up to symmetry, all test families from a small pool, prices from {1, 2, 3}, exact rationals). Count, for each map class, how many problem pairs exist and how many have non-trivial reachable promises (f non-constant on them). If class 4 gives too few non-trivial pairs at n ≤ 5, move to random n = 6–8. Only then write forecasts.

**Fixes carried from review.**
* Reach is defined only on promises where f is non-constant (otherwise the tree has stopped). Report "every optimal tree" and "some optimal tree" separately, because ties are near 48% (F017).
* Report tie-free instances (generic prices) separately from integer-price instances.
* Revision 1's H3 ("reach is high when a cheap test splits {M, rest}") is close to a tautology: it is a control, not a forecast.
* Composition P ⊕ Q needs a stated test semantics on the union before it is used.

**Link.** HRLR: "a mechanism learned in one domain is reusable in another" becomes, in this model, "which maps carry the optimal-choice relation". Vagalinski Conjecture: a restricted, exact sense of "transferable structures of computational optimality" across *transformations* of problems. Not a universal claim.

**Prior art to check.** Optimal substructure (Bellman); state abstraction and bisimulation in MDPs (Givan, Dean and Greig 2003; Li, Walsh and Littman 2006: which abstractions preserve optimal policies); CEGAR (Clarke et al. 2000); sequential testing (Ünlüyurt 2004); options transfer (Sutton, Precup and Singh 1999). **The MDP abstraction literature is the closest; class 4 may be a known special case and must be read before any claim.**

## Step 0 done: pair counts (2026-12-17; [code](../../../experiments/f018_count.py), [raw](../../../results/F018/count.json); counts only, no optimal values computed)

f counted up to complement only (not up to world permutation); price vectors from {1,2,3} multiply each family. Controls pass: 2^(n−1) − 1 tests, Bell numbers 1, 2, 5, 15, 52.

|n|tests|largest family|solvable problems|quotient pairs|extension pairs|module pairs|
|---|---|---|---|---|---|---|
|4|7|7 (all)|113,259|347,625|582,201|776,448|
|5|15|5|12,086,865|64,076,175|51,487,110|217,210,410|

All classes are well populated, quotients included, so **n = 4 can be run exhaustively** (9 s for the counts). Next: forecasts for classes 3–5, timestamped, then compute V* and A* exactly. Main question for the quotient class: when does V*_P = V*_Q (weights = class sizes)? Q's tree always works in P, so V*_P ≤ V*_Q, and the gap is what tests that split a class buy.
