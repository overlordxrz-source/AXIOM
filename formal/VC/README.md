# CHART for the next agent

Read [the question](../../research/preregistrations/CHART.md) and [the theorem](../../research/foundations/H1/CHART.md) before reusing a result. Run `python3 -B formal/VC/check.py` from the repository root. Uses the locally installed Lean version pinned here with Std only. No package retrieval or shared build cache. Compare [recorded output](../../results/CHART/replay.log).

| Claim | What the named Lean result gives | What still needs justification |
|---|---|---|
| linear_criterion | A fixed safe linear denominator exists iff the image misses a direction | A and B never both zero on the requested states |
| quadratic_safety | The sum of squares is safe given Regular and SquareLaw | SquareLaw is an explicit field assumption. Over the reals a nonzero square is positive |
| derivatives89 | Two polynomial identities for the stated vector field | Interpreting the source, differentiation rules and conservation |
| coverage89 | Every direction is hit on the anti-diagonal | 2 nonzero and square roots of r²+2 exist for all r. True over the reals |
| obstruction89 | No uniform linear denominator on that line | Apply to a larger set by restriction |

[Spec](Spec.lean) → [Proof](Proof.lean) and [Examples](Examples.lean) → [Audit](Audit.lean). The four statements and tests were pinned at b1b35d48 before the proofs. The examples include full coverage, rational witnesses with pointwise choices but no uniform choice, two axes with a common choice, and field values. The checker rebuilds from source and verifies the reported axiom lists. Its three changed copies test sensitivity to a sign, direction matching and quantifier order. Rejection means the original examples no longer check as written. It is not a proof of semantic correctness. In particular negating a coordinate can preserve coverage while changing a specified witness.

If Spec or the examples change, the hash check stops replay. Reopen the dependent claims and compare with the source by hand before updating the hashes. Treat a changed proof as pending replay and independent review. This is a local drift check, not a security boundary or automatic invalidation of other notes.

The real-field interpretation, classification of all rational invariants, degree lower bounds, continuous extension argument and comparison with KEEP are **written mathematics**. Never cite Lean as checking them. Source-reading mistakes, failed experiments and open research decisions still belong in the handoff and experiment index.

## BALANCE core ([balance/](balance/))
Run `python3 -B formal/VC/balance/check.py`. The [statement](balance/Spec.lean) was committed at 1cf722e7, before the [proof](balance/Proof.lean).

| Claim | What Lean gives | What still needs the written note |
|---|---|---|
| loop_test | On a connected graph with two-way edges and inverse ratios: weights agreeing with every edge exist exactly if every closed walk multiplies to one | The note says *simple cycles*; going from those to all closed walks is written mathematics. So is the link to motions, invariants and random walks (points 1 to 3) |
| one_scale | Two sets of weights differ by one common factor | Normalizing it away |
| bridge_matters | On two joined vertices, two different readings both allow weights, and those differ in more than scale | The count "deciding costs m − b, constructing costs m" on every graph |

Ratios live in any group; positive numbers under multiplication are one case. Two wrong versions (no connection; return ratio not the inverse) break the proof. That shows that this proof uses these conditions, not that the wrong versions are false. For the second one it is only the proof: `loop_test_conn`, added afterwards, needs neither return edges nor inverse ratios, connection is enough.

**Blind reading.** A fresh agent that saw only the statement file put it back into plain words: loop_test and one_scale say what their names suggest. **bridge_matters is narrower than its name:** one example on two vertices, no bridge defined, no general graph, "scale" means a common factor on the left, and nothing about counting questions. The comment above it in the statement file ("knowing against constructing") is interpretation. one_scale says that weights are unique if they exist, not that they do.

## BEST_VIEWS, Theorem 2 ([views/](views/))
Run `python formal/VC/views/check.py` ([output](../../results/BESTVIEWS/lean_after_review.log)). The [statements](views/Spec.lean) were committed at 8a5fd087, before the [proof](views/Proof.lean). [Reviewed](../../research/reviews/REVIEW_LEANVIEWS.md): sound; the checker and this section were corrected.

| Claim | What Lean gives | What still needs the written note |
|---|---|---|
| price_formula | For a question with both answers (0 < yes worlds < 2^n): if every renaming of the 2^n worlds counts as a representation, the least number of questions, added up over all worlds, is 2^(n+1) − 2^(v+1), 2^v the largest power of 2 dividing the number of yes worlds | Dividing by 2^n for the average; that this equals the Knuth–Yao number of coin flips |
| constants_free | A question with one answer everywhere costs nothing | – |
| only_count_matters | Two questions with equally many yes worlds have the same least cost | The reading "structure says nothing" |

The lower half of price_formula holds for *every* renaming, so also for the linear views (first part of Corollary 3); Lean does not define linear views. **Not in Lean:** the bound on the floor (any xor at any moment is not a renaming), Lemma 1, Remark 4, the counts for 4 and 5 things.

A refused wrong version shows that *this proof* uses the condition, not that the version is false. ~~Eight wrong versions refused~~ (first commit): two of those were true statements (constant questions included; only one of the two laws of a renaming dropped, which on finitely many worlds implies the other). They were replaced. The first checker could also be fooled by a notation; Types.lean now compares the finished constants.

### Second half: all cheapest representations are one idea (1 January 2027, [reviewed](../../research/reviews/REVIEW_LEANALIKE.md): sound, with caveats)
[Statements](views/AlikeSpec.lean) committed at f3f3c68f, before the [proof](views/AlikeProof.lean). Same checker ([output after the review](../../results/LEANALIKE/check_after_review.log)). [Registration](../../research/preregistrations/LEANALIKE.md).

| Claim | What Lean gives | What still needs the written note |
|---|---|---|
| all_best_alike | If every renaming of the 2^n worlds counts as a representation, any two cheapest ones of a question differ only by a turn (order of the things, yes and no of single things swapped) and a renaming that keeps every answer: D = 1 | That this is the right meaning of "same idea" |
| alike_is_best | The other way round: the same idea as a cheapest one is a cheapest one | – |
| best_exists, not_all_alike | Guards: a cheapest one always exists; for "is thing 0 true" on two things one representation is not alike to it | – |
| across (by the reviewer, not fixed beforehand) | Two questions with equally many yes worlds have the same best table, up to a turn | – |

**Fair sentence:** for one yes/no question on n yes/no things, all worlds counted equally, price = *average* number of things asked, every permutation of the worlds allowed, there is exactly one cheapest representation up to a turn and a renaming that keeps the answers; which one depends only on the number of yes worlds.

**Boundary, not support:** in that setting the build of a question plays no part (`across`). With xor views only, there often are several ideas ([BEST_VIEWS](../../research/foundations/H1/BEST_VIEWS.md)). ~~So VC's first half has content only once the allowed representations are named.~~ *Withdrawn (review):* the price rule decides as well. With every renaming still allowed but the *worst* world as the price, several ideas return (n = 3, 3 yes worlds: 3 of 3; n = 4, 7 yes worlds: 56 of 56; [counts](../../experiments/LEANALIKE_REVIEW/worst.log), by program, not in Lean). Nor is there one best way to *ask*: the one best table can have several cheapest trees. With only affine q as "same", n = 3 gives 4 to 18 ideas.

**The checker was fooled once more:** a proof file could give `run_meta` another meaning and pass with a weaker theorem. [Compare.lean](views/Compare.lean) now loads the finished proofs as data; the attack is a permanent control. Attacks through files written during the build were not tried.

### Does the best representation change with the price? (PRICERULE, 1 January 2027, [reviewed](../../research/reviews/REVIEW_PRICERULE.md): stands with caveats)
[Statements](views/PriceSpec.lean) committed at a64cd8d4, before the [proof](views/PriceProof.lean). [Registration](../../research/preregistrations/PRICERULE.md) with the argument on paper, [output after the review](../../results/PRICERULE/check_after_review.log), [counts up to n = 4](../../results/PRICERULE/seen.log).

| Claim | What Lean gives (every renaming allowed, all worlds counted equally, price = phi(number of questions), added up) | What still needs the written note |
|---|---|---|
| best_for_all | What is cheapest on average is cheapest for every phi that never falls | – |
| same_for_strict | If each further question costs more, the cheapest representations are exactly those that are cheapest on average | – |
| one_idea_for_all_prices | So two different strict prices have the same single best idea | – |
| best_in_worst | It also asks no more than necessary in the worst world | There other ideas may do as well: exactly one is best if the number of yes worlds or of no worlds is 0 or a power of 2 (paper) |
| rising_not_enough | Guard: with a price that is only rising, a cheapest representation can be another idea | – |
| best_for_any_price, one_way (by the reviewer, not fixed beforehand) | best_for_all holds for *every* phi, falling ones too (a way may ask a pointless question again). One and the same way is best on average and, for every K, leaves the fewest worlds with more than K questions | – |

**It ends where rewritings are limited.** With xor views only and five things, the best view *does* change with the price: in 4 of 38 sampled kinds no view is best for all six prices tried ([witness](../../experiments/PRICERULE/review/witness.log), confirmed by a second program; exploratory, not in Lean). None up to four things. So "every renaming allowed, free of charge" carries the result: it leaves nothing of a question but its number of yes worlds. Unequal worlds or things did not break it in small cases; with three answers several ideas can tie.
**Fair sentence:** for one yes/no question, all worlds counted equally and every permutation of the worlds allowed, the representations that are cheapest on average are exactly the cheapest ones for every price that strictly rises with the number of questions, and they are one idea.
**May not be said:** that every problem has one best way; that the best way never depends on the price; anything for or against shared structure. rising_not_enough rests on the price 0 only.
**Checker, two more holes closed:** an axiom hidden behind a new meaning of `#print axioms` (AxiomCompare.lean now reads the axioms from the finished proofs), and a proof file that rewrote the finished statements (check.py compares every finished file at the end). Both attacks are permanent controls. One of my "wrong versions" was a true statement and was replaced.

### No rewriting at all: when does the best way depend on the price? (FIXEDPRICE, 1 January 2027, [reviewed](../../research/reviews/REVIEW_FIXEDPRICE.md): stands with caveats)
[Statements](views/FixedSpec.lean) committed at 954c17ac, before the [proof](views/FixedProof.lean). [Registration](../../research/preregistrations/FIXEDPRICE.md), [checker output](../../results/FIXEDPRICE/check.log), [count](../../results/FIXEDPRICE/look.log).
- **Three things or fewer:** for every question one way is best for every rising price.
- **Four things:** for the question that is true in the worlds 2, 3, 5 and 8, the prices 0, 1, 4, 9, 16 and 0, 3, 6, 9, 10 (for 0 to 4 questions) have no best way in common. By count (not in Lean) 7,920 of the 65,536 questions have no way that is best for every rising price.
- ~~So PRICERULE's theorem (one idea at every price) needs the free choice of representation.~~ *Too strong: with one representation that theorem is true for an empty reason.* What fails is the matching statement about **ways to ask**. Equal worlds only; nothing about other numbers of things, or shared structure.
- **The effect is small (review).** In 6,768 of the 7,920 questions, and in the example, the clashing ways cost the same on average; who breaks that tie well loses nothing at four plain prices. Who breaks it badly loses on average 5.1% (squares), 12.8% (doubling, 28.6% at most), .7% (root). Extreme prices can cost far more. The second price of the example was made to fit, but squares and root clash as well.
- **The checker had a hole (review):** a proof file could plant a false Lean package for the later files. Closed: every file is now built in a folder of its own, and any file it adds or changes is refused ([output](../../results/FIXEDPRICE/check_after_review.log), [the attack again](../../results/FIXEDPRICE/attack_again.log)). Not covered: a proof file that changes the installed Lean itself.
