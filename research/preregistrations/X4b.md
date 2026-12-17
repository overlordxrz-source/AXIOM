# X4b · Does the learned LAW decide which tables a wheel body serves, and can a mixed set find the right one by trying?

Follows [X4a](../experiment_reports/X4a.md) and its review's exploratory test ([raw files](../../results/X4a/review_scratch/)). One-layer transformer, **not HRLR**. No accuracy from these seeds was read before registration; two 20-step preflights exercised the code.

**Sources.** Same wheel, sensors and recipe as X4a; only the law differs, all mod one turn: *sum* u+v, *neg* −(u+v), *diff* u−v. Eight valid bodies each, seeds from 5100, 5200, 5300. Training stops at the first 500-step checkpoint from 2,000 to 5,000 with competence ≥ .98 (choosing among 48 evenly spaced candidates, so the number 48 does enter the stopping rule); valid at ≥ .95. An invalid body is reported and replaced by the next seed. If a law needs more than 24 seeds the run stops and is **void**.

**Targets**, opaque relabelled tokens, 40% given, a third of it for validation: *add* x+y, *neg* −(x+y), *sub* x−y mod 48, two fresh relabelings and splits each; and one relabelling of a non-commutative isotope of addition, which matches no body. Frozen body, new tied embeddings, up to 2,000 steps, validation every 250, earliest best checkpoint, stop at ≥ .95. Three embedding starts per body and target, the same starts for every body.

**Measure.** Accuracy on entries not given whose mirror was not given. Body score on a table: the start with the best validation among three (ties: earlier start), averaged over the two relabelings. The body is the unit; exact one-sided permutation tests, 8 against 8.

**Choosing**, computed afterwards from the complete runs. Set i = {sum_i, neg_i, diff_i}. For each target take the nine tries' best validation at step 250 or 500; the highest is the choice and its completed fit is the result. Ties go to the first listed, and the listing order rotates over sets. The rule is never told a law. *Oracle:* the same rule with nine tries from three bodies of the matching law (bodies 1–3 and 4–6). Target steps are reported for both and for single fits; source training is extra and is reported from the log.

**Forecasts.**
* Q1 (.65) On add and on neg, matching bodies beat each of the other two laws with p ≤ .01 and by ≥ 20 points.
* Q2 (.45) The same on sub.
* Q3 (.65) Matching bodies average ≥ .60 on add and on neg.
* Q4 (.35) The choice has the matching law in ≥ 90% of 48 cases (8 sets × 6 targets).
* Q5 (.60) The mixed sets come within 25 points of the oracle, averaged over the three tables.
* Q6 (.93) No fit on the isotope reaches validation ≥ .9.
* Q7 (.75) Among sum and neg bodies on their own tables, fits whose final embeddings put ≥ 50% of power on one frequency coprime to 48 reach ≥ .90 in at least 90% of cases (at least 8 such fits). Only this direction is informative: one frequency sharing a factor with 48 makes symbols collide, so failure is then forced.

**Kill.** If sum bodies do not win on add as in Q1, "the law transfers" is withdrawn and X4a stands only as "wheel beats midpoint".

**Known in advance.** For a body that applies its law exactly, off-diagonal failure is forced by algebra (X4a review), so the empirical content is how exact learned bodies are and whether trying finds the match. That a mixed set beats a single-law set follows almost automatically from Q1 and is not a forecast. [Power](../../results/X4b/power.stdout): if one start in three succeeds, sum wins on add with probability about .99 and Q1 hits with .97, under that simulation's independence assumptions; at one in five, .79 and .59.

Code at registration (sha256), every project file reached by imports: x4b_run.py d9db11825a4e4570567612fa2db7c2bde4c98f191785dcfffbdbdf2cc9fb10ff; x2_groups.py e89d681fb3b52beabaea3c7ceb7f1bf952d8d3449132a77537a1c591aa9c837f; x2_run.py 752e1d20eb1618a7c7b863ed69ebbe67632a57ce271d1537a8220b81dc49f629; x4_src.py cf3981de527462d6367623b12aa4c1c6834e7a5f984fbfb4c7a93e08b541b0a8; x4a_run.py 720dbfd4d8d812265d5c93a726bde6d0c7bcaf254225da58c1c154a4dd6181b6; x3_run.py 5745bee119eb1e16c171c45898874f121adec950f91b556ae01348efd27f8d17; x2b_run.py 16579b62f2abf12e747a1bea56f14a95e70318a7152f50dd2ffc5fd9463f46c1; x2b_sym.py 9fa231f2b71e39082e94c336eab0886429af0b1bd91ff2d75b904005574f508c
