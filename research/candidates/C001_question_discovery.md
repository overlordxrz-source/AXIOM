# C001 · Candidate direction: discovering distinguishing questions (parked)

**Status: candidate only, 2026-12-16.** Proposed by the owner after a 100-round philosophical debate with another agent. Not registered, not started. It must not interrupt F010. Nothing here is evidence.

> **24 December 2026:** taken up again at the owner's request, with three abilities kept apart: [design, a toy result and what it means for HRLR](../designs/WHAT_TO_ASK.md).

**Idea (owner's).** Treat an intelligence as (knowledge, reasoning mechanisms, recognizable questions, resources). Study the third component. Which questions does a system need in order to falsify a proposed structural correspondence, and how does finding a new distinguishing question change what an abstraction must retain?

## Existing AXIOM objects it touches

|Object|Link|
|---|---|
|F010 (optimal retention)|The debate's "no universal lossless forgetting" (round 94) is the pigeonhole bound. F010 computes the *exact* minimum message for a given family of challenges. Open question: how does V(n,k) change when the family of questions grows by one distinguishing question? Refining the question family can only refine the partition that must be preserved, so V is monotone. The size of the jump is the open part.|
|F015 (decision sufficiency)|F015 already shows which test responses suffice for optimal values and root actions without recovering full partitions. This is "abstraction that preserves answers to a specified question family" in finite form.|
|F012–F014 (reconstruction modulo symmetry)|Which questions are needed to recover a structure, up to which symmetries.|
|F016, AX24/AX25, X1|Representation-dependent cost. X1 holds one hidden structure fixed and varies only the presentation, which changed the cost about 5–9×. In AX24, one family of bijections showed different learnability.|
|X1 detectors|A detector *is* a question asked of the black box ("is action i a translation at this state?"). The X1 review found random-walk question states correlated with the start: false-accept 24% against 7.5% for independent questions. Question selection already measurably matters there.|
|E001b|The debate's "pairwise consistent, globally contradictory" XOR triangle is the smallest Tseitin formula, which is E001b's object.|

## Minimal controlled test (sketch, not registered)

Use X1's black box with ε-decoys, and do it after X1c (verification cost comparable to solving, where rejecting an analogy actually matters). Hold the mechanism library fixed and vary only how test questions are chosen:
1. random walk (the X1 default);
2. independent uniform states;
3. greedy information gain over the hypothesis set {true structure, decoy family};
4. a learned proposer.

Measure false-accept rate and total cost (questioning + translation + execution + verification) per correct answer, against symbolic exhaustive matching and a transformer trained directly.

## Prior art to audit before any claim

CEGAR (counterexample-guided abstraction refinement); Angluin's L* and query learning with equivalence queries (a counterexample *is* a distinguishing question); predictive state representations (tests as state); active learning and optimal experimental design; automated theory formation (Colton's HR, Lenat's AM/Eurisko); property testing; algorithm selection (Rice 1976; E002 here); version spaces.

## Caution carried over from the debate summary

Its mathematical items (diagonalization, the pigeonhole bound, the XOR triangle, halting reductions) are established results restated. None of them is new to AXIOM's findings. The debate is a source of questions, not of evidence.
