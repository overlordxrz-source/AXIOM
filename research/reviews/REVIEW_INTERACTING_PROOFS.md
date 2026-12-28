# Review of the proofs in INTERACTING_QUESTIONS.md (28 December 2026, fresh reviewer)
**Verdict: ESTABLISHED WITH CAVEATS. Theorems 1, 2 and 3 are right and may be relied on. Consequence 4 is false as worded (counterexamples below); seven smaller wordings need changing.** Section 4 and priority not checked. Programs, logs: `scratch/review_interact/proofs/`, exact modulo 2^61 - 1.

|statement|verdict|reason|
|---|---|---|
|Theorem 1, only if|PASS|Independence used correctly: common answers span \|A ∩ B\| dimensions.|
|Theorem 1, if|PASS, one step to repair|No cancelling between bundles; leftover mixtures are generic. Gap below.|
|f(A) ≥ \|A\| as a separate rule|redundant|It is (iii) with A = B.|
|Adaptive choice no better|PASS, assumption missing|Below.|
|1 When|PASS, word clash|Nearly a restatement.|
|2 How large|PASS, last sentence wrong|Factor and table right.|
|3 It can hide|PASS; "smallest case" FAIL|Table, k ≤ s·n (also necessary), "never less" right.|
|4 Finishing one first|**FAIL as worded**|True of the note's own world, not of the table.|
|5 Dearer again|PASS|5, 5, 9 realised.|
|Against information|PASS|In this world.|
|Theorem 2, (a), (b)|PASS|L is a space of weighted sums, not a subset.|
|(c)|PASS|Upper bound needs D learnable.|
|Astra remark|PASS|Bound 2r + 1 at L = {a}; truth 2r + 2 checked for r = 2, 3.|
|Theorem 3|PASS|Reduction right in every case.|
|"No fast general finder"|PASS, narrow|Proved for noticing one reading saved in 2n, worst case.|

## Counterexamples and gaps
**Consequence 4.** The world, not the table, fixes what the greedy solver pays.
- n = 4, k = 2: readings x0..x4, q1 = x0+x1+x2+x3, q2 = x0+x1+x2+x4. Table 4, 4, 5; greedy pays **5**, not 8.
- n = 2, k = 3: readings a, b, c, d, e, q3 - e; q1 = a+b, q2 = c+d, q3 = a+2b+3c+5d. Table 2 / 4 / 4; greedy pays **4 or 5**, never 6.

In the note's construction the claim holds, all orders and ties: 8 (n = 4, k = 2), 6 (n = 2, k = 3), 12 against 6 (n = 3, k = 4 = n + 1).

**Smallest case.** Three questions already do it: 2 each, every pair 4, all three 4 (realised).

**Lemma.** "Some X' touches fewer questions than it has members and, generic, fixes all of N" is false for an arbitrary X' (mixtures {1}, {1}, {1}, {1,2,3} fix only question 1). Take X' *smallest*: then all but one of its members can be matched onto N, and N is fixed. The lemma stands: no exception in 2,560 minimal sets.

**L in Theorem 2.** With shared facts d1, d2 seen only as d1 + d2, three problems cost 5, while the best subset of {d1, d2} gives "bound" 6. With L = {d1 + d2} it is 5.

**Adaptivity.** An always-right solver needs no probability: if its readings do not span the answer, another world gives the same readings and another answer. For "right with probability 1" the unknowns need a joint density. With two bits, one reading a + 2b answers both.

**"Interaction exists only because answers cannot be read directly."** Right here, as a necessary condition: if every question of a group is a reading, f(A) = |A|. One readable question can still share in a saving (readings a, b; q1 = a, q2 = a + b: 1, 2, both 2). It needs equal prices and does not cover calculating.

## Own numbers
- 1,500 random worlds, 2 to 4 questions (general weighted sums): no rule broken; three false tables refused.
- The note's construction coded afresh, a bundle for *every* A: six named tables and 86 of 86 random tables for **k = 4** (values up to 5) come out exactly (by number of readings per bundle; one table by all subsets). Control: 2, 2, 5 gives 4. Counts 70 and 330 confirmed.
- Theorem 2: 1,280 worlds, questions touching D allowed: identity, bound, (b) and (c) never broken. Astra r = 2, three problems: 8.
- Theorem 3 with the Cauchy weights of the text (the author's program uses random ones): B = 2, 316 with cover cost 5, 221 without cost 6; **B = 3, 60 with cover cost 7, 59 without cost 8**; alone always n.
- Replay: all four logs identical. `common.txt` records no seed; it is 1.

## Wording to change
1. Point 4: "**There are worlds** with f = n for one and n + k - 1 for every larger group (k ≤ n + 1) in which whoever ... pays k·n in every order. The prices alone do not decide this: others with the same table lose nothing."
2. Point 3: "Smallest case: three questions at 2 each, every pair 4, all three 4."
3. Point 2: "For fixed n it cannot grow for ever: k answers cost at least k readings" (one further answer can cost 0: point 5).
4. Point 1: replace "detours" by "readings by which these plans exceed the cheapest ones" ("detour" already means f(A) - |A|).
5. Theorem 1: tables are whole numbers; lemma: "a *smallest* such X'". World: name the density or "always right".
6. Theorem 2: "L: any space of weighted sums of shared facts"; (c): "if D can be learned at all".
7. "**In this world** a group saves only if at least one of its answers cannot be read directly."
8. Section 3: "no fast method that is always right"; large savings and approximate finding are not covered.
