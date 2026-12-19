# HRLR second domain: choice recorded under the owner's delegation (2026-12-19)

The owner was asked which second domain to use and replied: "alr continue, whatever you think, for axiom and the
vagalinski conjecture, we arent giving up". Under that delegation the choice is **symmetric SAT**: recognise a
symmetry group of a formula, add symmetry-breaking, then solve.

**Disguised-copy criterion, written before any count.** Domain 2 is excluded if there is a cost-preserving map from
its instances to X7 group-table completion instances that sends the right pipeline to X7's pipeline. Shared
*abstract shape* (recognise structure, constrain, solve) is the intended transfer. Shared *objects* (group tables)
are not allowed. Symmetric SAT passes on objects: formulas, not tables. Its recogniser (automorphism detection)
differs from X7's (matching to the 15 groups of order 24). It must still be checked that the instances chosen are not
encodings of Latin squares or group tables.

**The gate as a paper count (before any code).** With a hand-written library of r recognisers and s solvers,
pipelines of length ≤ 3 number on the order of (r·s)². For r, s ≤ 4 that is a few hundred at most. Blind
enumeration with a correctness check would find the right one in tens of tries, so **the gate likely fails
trivially at that size**.
- What would make discovery and reuse measurable: a library whose composition space is large (parameterised
  recognisers, many solver configurations) and expensive to evaluate per try, so that tries are the cost.
- Open design question: build that space, or measure reuse in tries to the first correct pipeline at a fixed,
  stated library size. Not built yet.
