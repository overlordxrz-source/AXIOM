# HRLR: discovering and reusing tool compositions across domains (design note, not registered)

2026-12-18. Follows X7 G2+G3 (reviewed) and X6 reuse (reviewed). Owner's direction (HYPOTHESES.md H3): HRLR
connects and composes existing knowledge, tools and learned mechanisms across domains. Solvers are tools, not
opponents.

## What the repo already shows (prior art inside AXIOM)
- **X6 reuse:** a remembered *whole* composition cuts search for the *same* structure 13–33×.
  - A remembered *piece* does not transfer to a different structure (ratio 1.00).
  - A composition of pieces made things worse (1.39).
  - Two *correct* pieces were never composed (open test C2).
  - All of this is exact search, not learned mechanisms.
- **X7 G2+G3:** on sparse group-table completion, the winning move was a composition: *classify the structure (15
  groups of order 24), then solve with it fixed*. It decides in ≤ 1.3 s where plain z3 times out at 240 s. A
  learned "recognise the group" component cannot add correctness at f ≥ .04 (identical solution sets), so the
  learned-knowledge target there is closed.
- **AX24/AX25 (learnability):** leap structure, not input count, orders what the HRLR and transformer models learn.
  This bears on which compositions could be *learned* rather than searched.

## The question, in testable form
Can a system **discover** a composition pattern (recognise a structure class, constrain, then call a solver) from
experience in domain 1, and **reuse** it to cut search in a genuinely different domain 2? Compare against
(i) brute enumeration of pipelines over the same tool library, and (ii) being told the right pipeline.
Score: (reuse − brute) / (told − brute) in tries or time to the correct answer.

## Count before building (the gate)
1. Fix a tool library: classifiers (structure recognisers) and solvers, with costs.
2. For each domain, count the pipelines of length ≤ 3 and the rank of the correct one under brute enumeration.
   If brute enumeration finds it in a few tries in both domains, there is nothing to learn: **stop**.
3. Only if the brute count is large and the told pipeline is cheap is there room. Then ask whether *any*
   description of the domain-1 pipeline (its type signature: recogniser of class C → solver specialised to C)
   predicts the domain-2 pipeline better than chance.

## Open choice, which needs the owner
Domain 2 must be **genuinely different** from group tables, yet share an abstract composition pattern. Candidates,
each still to be checked for being a disguised copy:
- (a) graphs: recognise bipartite, chordal or interval, then call the specialised algorithm;
- (b) matroid or greedy-solvable selection versus general integer programming;
- (c) symmetric SAT instances: recognise a symmetry group, then add symmetry-breaking and solve.

Recommendation: (c). It reuses X7's recogniser idea in a different object (formulas rather than tables), and its
solvers exist (z3).
