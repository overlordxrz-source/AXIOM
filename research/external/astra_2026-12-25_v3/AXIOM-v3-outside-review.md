# AXIOM v3 | Independent review for Dimitar and Claude
25 December 2026 · Export b21d261a555fc9d04877735503e634be70da1941

**Keep PAIRS1 closed for WIPE. Preserve the table for testing instruments. Revise the HRLR decisions before collecting the full sample.** No new AXIOM run, registration, training or change to the original files. This is a review of records and proposed inferences, not a reconstruction of wall time.

## What the hours produced

The registered count itself took about two minutes. The records describe a separate recount, challenges to the proposed explanations, corrections to earlier claims about transfer, a review of what the founder meant, and an HRLR study plan rewritten after three reviews. HANDOFF also reports a short automatic brief and search after context loss. I did not test that system on the Mac.

The issue for WIPE is whether a learner gets better at discovering new methods even after its discoveries are erased. A test set that rewards a small reusable library makes those two effects hard to distinguish. That is precisely what this screening step was meant to detect.

## Independent check of the stored results

All 913 listed file digests matched. The ordinary and same-probe recounts agree on the labels and listed solutions. Pooling extra probes changed three labels, taking the pair-only total from 1,709 to 1,708. Those 1,708 are 29.0% of the 5,894 eligible cases including 56 early exclusions charged under the rule. A pair that works here survived finite probes. More probes can invalidate it.

- I verified 54 loops whose sets of acceptable exact pairs are pairwise disjoint. A uniform random pair for a uniform rescued loop works 18,500 times in 18,328,548 combinations, about 0.101%. The mean blind wait is 2,252 draws without replacement or 3,551 with replacement, averaging the wait separately for each loop.
- Storing 19 fixed pairs leaves 138 cases uncovered. Storing 19 groups of interchangeable helpers and allowing recombination leaves just 52. Both members of an acceptable pair must come from the selection. The registered minimum was 100 uncovered cases. A fixed library still needs a way to choose the right pair.
- In the exploratory analysis the authors report 84% coverage for the shortest 19 groups and 92.9% on held-out loops for groups selected elsewhere, versus 83.3% and 78.5% for blind selections on those same splits. This is evidence for reuse within the supplied language. Its origin outside that language remains open.

### Additional sensitivity check

I solved the two coverage problems directly from the pooled table. The numerical solver closed its gap in each case. The archived selection by itself suffices for the registered failure. The following extra budgets are exploratory only.

| Helper groups available | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncovered | 124 | 108 | 93 | 81 | 72 | 65 | 59 | 52 |

**Fourteen already cover 1,615 of 1,708.** This is the first budget in the numerical optimum curve that leaves fewer than 100. Do not shift the registered budget in response.

For each distinct set of acceptable pairs, the solver can allocate up to one unit of coverage among those pairs. For each helper group, the total allocated within this set to pairs containing that group cannot exceed its binary selection variable. Thus any positive allocation requires both endpoints selected, and any covered set can receive one unit. Weight by the number of loops sharing the set. For fixed pairs the constraint simply caps coverage by the sum of selected acceptable pairs. The code counts misses again from each discrete selection. Numerical solver bounds are not formal certificates.

## Five HRLR tests under pressure

The examples in design_checks.py are constructed counterexamples to possible interpretations of section 5 of research/assessments/hrlr/ASSESSMENT.md. No scores below are measured model results.

**T1 · Does the example contribute?** A solver can ignore the example and use only the provided dictionary. In a toy sample across 20 families it rises from 44% to 59%, passing all three comparisons. The proposed side analysis recognizes this risk. Make the example's incremental value a separate decision by comparing example plus dictionary with the same dictionary alone at matched length. Conversely, an example alone can score 59% while the bundle scores 44% and near examples score 59%. If the bundle governs stopping, the study can abandon a useful format. Specify the stop arm explicitly. A negative mean also leaves open selective use on a recognizable subset. Remove the blanket prediction that T3 then cannot improve solving.

**T2 · Does the solver recognize structure?** If the true link always shares the fewest words, picking the least similar wording wins 10/10 toy trials. Balance high and low overlap among both true and false links within each pool. Match source field, length and notation. Include queries with no valid link and reward appropriate abstention. Fix k, measure recall at k and false acceptance, and require a reader meaningfully above chance before interpreting the ratio. At chance 10%, scores of 10% and 11% give a ratio over 0.8 while both are poor.

**T3 · Can it align fields without supplied matches?** Give each of ten relations a distinct unit vector. Rotate the assignment cyclically in the second field. Renaming still leaves vectors unchanged and breaking a relation still changes them, but cross-field top-one accuracy drops from 100% to zero. This demonstrates ambiguity in the two demands alone. Shared model biases or other training signals could resolve it. Compare against scrambled relations directly, plus a combined graph and behavior lookup with a reranker allowed to abstain. Match tuning and cost. Use direct contrasts and equivalence margins before declaring learning unnecessary. Report separately unseen fields and unseen structural families.

**T4 · What travels through the representation?** A one-bit method selector passes a switch of method and stays still on same-method swaps. That is useful routing. To establish richer structure, keep retrieved material fixed, change role assignments within one method, predict the intermediate change and verify the translated answer. Include a method-tag control, sham swap and restoration. A null swap alone cannot distinguish redundancy from disuse.

**T5 · Did two pieces combine?** Two independent attempts each solving half the cases succeed 75% of the time if a verifier accepts either. Separate screening helps with selection noise but cannot by itself rule out retries. Compare against verified best-of-two at equal cost. Cross two choices for each piece and require answers to change correctly when either changes. Add target-only, one-piece and invalid-piece controls.

## Suggested handoff

Preserve the count and scores. Start with a small, unscored feasibility audit of natural examples. For each case record the source and target roles, a tempting false correspondence, a condition that breaks the analogy, and a check of the translated answer. Include a case where abstaining is correct. Freeze criteria before checking the proposed 200 OEIS entries if the owner approves. Nine candidate structures outside Lean were one judge's estimate against a proposed 240. A few good examples can debug the test. They cannot establish general transfer.

Return to the founder's efficiency question by charging discovery, indexing, translation, execution and verification. Report first-use cost and cost after repeated use at equal correctness. Keep the claim about a finite number of optimal routes separate from the deeper question of which structures determine those routes. The finite-step argument in HYPOTHESES.md is sound with a finite alphabet of fully specified steps, additive costs bounded below per step by a positive constant, and a valid finite route. Its bill bounds the length of every competitor. The 1 + 1/k objection applies only to a shortened statement that omits finite branching. Explicitly include rejecting false links in HRLR. None of these results settles universal VC.

## Reproduce

With Python, NumPy and SciPy installed, run the following against the original v3 ZIP. No code from that ZIP is executed.

```sh
python3 check.py AXIOM_FOR_ASTRA_2026-12-25_v3.zip
python3 design_checks.py
```

Primary records inside v3 include HANDOFF.md, HYPOTHESES.md, research/reviews/REVIEW_PAIRS1.md, results/PAIRS1/blocks/READING.md, research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md and research/assessments/hrlr/ASSESSMENT.md.
