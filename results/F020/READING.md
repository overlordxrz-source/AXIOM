# F020 reading: three sources of adaptive advantage (preregistration stamped 2026-12-18: DigiCert 17:49:12 GMT, Sectigo 17:49:13 GMT)

Runs: controls (`controls.jsonl`), R1 exhaustive n = 3 (`r1.jsonl`, 13,120 rows, 2 s), R2 n = 4, seed 20260218,
20,000 random instances × K ∈ {2,3} × {WC, BY} (`r2.jsonl`, 80,000 rows, stderr empty). Summaries are in
`r1_summary.txt` and `r2_summary.txt` (`experiments/f020_summarise.py`). All arithmetic is exact (integer loss counts).

## Results
|run|gap instances|explained by a/a′ only|by b only|by either separately|only by combined rule|remainder > 0|remainder share of total gap|
|---|---|---|---|---|---|---|---|
|n=3, K=2, BY|888 / 6,560|48|504|336|0|**0**|0/912|
|n=3, K=2, WC|888 / 6,560|48|504|336|0|0|0/888|
|n=4, K=2, BY|5,004 / 20,000|672|2,394|1,462|0|**476**|482/5,184 (9.3%)|
|n=4, K=2, WC|2,939|353|1,272|1,131|0|183|183/2,939|
|n=4, K=3, BY|5,144|493|1,367|3,058|102|124|124/5,436 (2.3%)|
|n=4, K=3, WC|4,800|444|1,262|2,888|102|104|104/4,800|

The controls pass. On the multiplexer (our reading of the three-bit control), WC gives A=0, N=1, V_b=0 and
V_aa′=1, and BY gives A=0, N=2/8, V_b=0 and V_aa′=2/8. Parity has no gap and no type-b skip. The classifier
labels y as type b after s=1 and z after s=0, and nothing at the root.

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|Q1 multiplexer values|.97|yes|
|Q2 parity no gap|.97|yes|
|Q3 pure-a and pure-b gap instances both exist (n=3, WC)|.90|yes (48 and 504)|
|Q4 n=3 WC remainder 0 everywhere|.99|yes|
|Q5 n=3 BY: some remainder > 0|.75|**no**|
|Q6 n=3 BY: < 50% of gap instances have remainder 0|.50|**no** (all have remainder 0)|
|Q7 n=4 BY K=2: some remainder > 0|.80|yes (476)|
|Q8 P_impl falsified|.70|yes|
Brier .119; 6 of 8 true. The misses come from one overestimate: I expected strategy switching to show at three bits.

## What it means
1. **Predictability (a, a′) and irrelevance (b) are genuinely different mechanisms.** Each explains gaps the
   other does not: 48 and 504 instances at n=3, and 672 and 2,394 at n=4 (BY, K=2). What they share is one
   condition: *given the history, the target no longer needs coordinate k* (f|X_h factors through the other
   coordinates). The two mechanisms are its two causes. Either the input stops varying in k (a: by what was read;
   a′: by what may still be read), or the input still varies and the target ignores it (b). **That unification is
   true by definition** (the union is exactly the factoring condition), so it is a clean vocabulary, not a
   discovery.
2. **"Changes which strategy is optimal" is real and separate, but small, and absent at three bits.** Two facts.
   - The remainder: gap that no fixed-priority reader with any of these skips recovers. It is 9.3% of the total
     gap at n=4, K=2 (BY), and 2.3% at K=3.
   - ~~Example, checked by separate code: n=4, X = 8 inputs (mask 39652), f index 105, K=3. An adaptive reader is
     exact; no fixed set is, and no priority list with any skip rule is. The tree reads x1. On x1=0 it reads x4
     before x2, although x2 is not skippable there (it varies, and f depends on it). On x1=1 it reads x2. So the
     *order* changes without any skip. That is mechanism (c) in pure form.~~ *[WITHDRAWN after review, C1: with optional skipping one priority list is exact here. The forced rule fails only because x3 and x4 imply each other and both get skipped. The "separate code" was inline and never committed. Replacement witness below.]*
   - ~~**Why n=3 shows none:** after one read, two coordinates remain. On a full two-bit sub-problem every target that
     depends on both bits (AND, OR, XOR and their negations) is symmetric under swapping them, so neither read is
     strictly better unless one is skippable. This is an argument, not checked case by case beyond the count.~~
     *[Review C5: wrong as written. x AND NOT y depends on both bits and is not swap-symmetric, and sub-problems need not be full. The count (remainder 0 at n=3) stands, confirmed by two implementations. The reviewer checked a corrected local lemma on all 80 two-coordinate cases (scratch/review_f020/lemma_n3.py, not in the repo); no explanation is claimed here.]* **So
     the three-bit control is minimal for irrelevance, but structurally too small to show strategy switching.**
3. **Correction to trap 1 of the preregistration.** It said that under WC every switch is explained by skips
   "automatically". That holds node by node, but a *single priority list* must be consistent across all branches,
   and at n=4 it often is not (183 WC instances, K=2). Trap 1 was right only at n=3.
4. **Predictor P (Vagalinski track) is dead in both forms.** The universal form was falsified by the multiplexer
   (preregistered decision). The narrower P_impl ("without irrelevance, certification explains the gap") is
   falsified by 40 BY instances at K=2, including the example above: no type-b skip at any history (separate code
   confirms), yet a/a′ readers fall short.
5. **Hypothesis for F010 (not tested).** In F010 an unread run costs 2^{-i}(hi−lo)U(m). Observations change only
   ranges (hi−lo), never weights, so the value-dependent part is type (a). But the parity reader's read order flips
   after a skip, which a fixed-priority reader cannot do. That is a candidate (c) component in F010. A discretised
   F010 decomposition would test it.

Scope: small Boolean problems, uniform prior or worst case, unit-cost single-bit reads, the restricted-reader
definition fixed in the preregistration. R2 samples X uniformly among subsets, which favours large X.

## After independent review (2026-12-18, [REVIEW_F020](../../research/reviews/REVIEW_F020.md)): established with caveats
The replay is byte-identical, and a reimplementation by the reviewer (no repo imports) matches all 93,120 rows.
**The remainder claim and the cited example were not established as stated.** The corrections follow; the author
reproduced the new numbers with committed code (`experiments/f020_optional.py`, `results/F020/r2_optional*`,
post hoc, not preregistered).

**C2: the remainder depends on whether skipping is forced.** The preregistered reader *must* skip every skippable
coordinate. A reader that *may* skip (one fixed list; at each node it may pass over skippable coordinates) contains
every forced reader and every fixed set. Checks: sandwich A ≤ optional ≤ min(N, V_*) holds in all 80,000 rows, and
the reviewer's empty-rule control returns N on the multiplexer.

|n=4|gap instances|remainder, forced (preregistered)|remainder, optional skip|
|---|---|---|---|
|K=2, BY|5,004|476; 9.3% of gap|**146; 2.8%**|
|K=2, WC|2,939|183|**0**|
|K=3, BY|5,144|124; 2.3%|117; 2.2%|
|K=3, WC|4,800|104|97|

So **about 70% of the K=2 remainder was an artefact of forced skipping**, mainly a trap where two coordinates imply
each other and both get skipped. The robust size of pure strategy switching in this sample is **2–3% of the gap**.
Under the reviewer's depth-dependent lists the numbers do not change.

**C1: the genuine witness** (mask 30390, f index 245, K=2, BY; A = 2/10, best restricted reader 3/10). The reader
reads x4 first.
- After x4=0 the best next read is x3 (error 1); x2 is not skippable and worse (2).
- After x4=1 the best next read is x2 (error 1); x3 is not skippable and worse (2).
- No skip explains the switch: the observation changes which read is best, and both candidates matter on both
  branches. Checked with committed code (`f020_optional.py witness 30390 245 2 BY`).

**C3:** the "183 WC" correction to prereg trap 1 is itself a forced-skip artefact. With optional skips the K=2 WC
remainder is 0, so trap 1 survives at K=2 for the optional class. At K=3 WC, 97 instances remain.

**C4: P_impl is still falsified, but on different witnesses.** All 40 K=2 counterexamples vanish under optional
skipping. 4 K=3 BY instances survive (3 under WC), for example mask 12831, f index 150: A = 0, the best a/a′ reader
errs on 1 of 8, and there is no type-b skip anywhere.

**C5, C6:** applied above (n=3 explanation withdrawn; both stamp times given). The stamp covers the preregistration,
not the code. Sectigo's token fails `openssl ts -verify` with an ESS error (as F019's does), while its CMS
signature verifies.

**Revised summary.**
- Predictability and irrelevance are distinct: pure instances of each, unchanged under optional skipping.
- Their union is the factoring condition, by definition.
- Strategy switching without skips exists (genuine witness above) and is **small, about 2–3% of the gap** at n=4;
  none at n=3.
- Predictor P stays withdrawn.
