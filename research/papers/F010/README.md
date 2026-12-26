# F010 manuscript (draft, local only; nothing has left the machine)

* `adaptive_reading.tex`: self-contained manuscript of A(n,K) = F(n,K) for all 2 ≤ K < n, with every proof inlined (run formula, no-information value, parity reader, lower bound, prefix-reader corollary). amsart, standard packages. **Not compiled:** tectonic is installed, but it has no local package cache, so compiling needs a download (owner's yes).
* Check script: `experiments/f010_paper_check.py`, output `results/F010_paper/` (exit 0, 10,790 checks, four negative controls fail as they should); forecast `results/F010_paper/FORECAST.md` (P1–P4 hit).
* Status: the proofs restate the two reviewed notes (F010_ADAPTIVE_GENERAL, F010_ADAPTIVE_LOWER). New in this form, so not reviewed before: the K = 2 base step via U, and the lower half of the prefix-reader proposition. **No human has checked it.** An independent review of the manuscript itself is the next step (REVIEW_F010_PAPER.md).

## Review and corrections (2026-12-18)
[REVIEW_F010_PAPER](../../reviews/REVIEW_F010_PAPER.md): **established with caveats**, no mathematical gap. The reviewer's own evaluator, built from Definition 2.2 without the run formula, gives 1/168 at (5,4) and 3/440 at (6,4) exactly, and the minimum equals F at 12 pairs up to n = 7. All required corrections R1–R5 and optional O1–O6 are applied. The PDF is now compiled (`adaptive_reading.pdf`). The script check is strengthened (O6: the quadratic ratio must be a *positive* constant, and both denominator factors are checked negative); results/F010_paper/check_v2.stdout has 10,799 checks, 0 failures. The first output (check.stdout) is kept.

**Replaced wording (verbatim, withdrawn):**
* Abstract (R1, **false as worded**: reading a₁,…,a_K gives 1/32 > 1/40 at (3,2)): "The first term is the exact value of the natural reader that reads the cheapest prices first. That reader is optimal exactly when $K\le 3$. From $K=4$ on, an optimal reader reads $a_2$ before $a_1$ at even budgets, … The relative gain never exceeds $1/12$ in $1/A$, …"
* §1.2(2): "The optimal reader differs from "read the cheapest prices first" …"
* §1.2(1) (R2, specific claims attributed to unread papers): "adaptive information gains at most a factor of two … (Bakhvalov; Gal and Micchelli; Traub and Woźniakowski; see also …)"; "Known results on adaption for non-symmetric convex sets (Novak; Krieg, Novak and Ullrich) bound rates and constants for linear problems. They neither apply to nor predict an exact constant like ours."
* §1.2(3): "The worst-case input is a scaled chain"
* Remark 2.8(iii) (R5, missing step): "If one requires $a_1<\dots<a_n$, every cost below is continuous in $a$. So the lower bound holds as a supremum …"
* Remark 5.3 (R3, overclaim and wrong mechanism): "The proof shows that a read set reaches exactly $F$ … Equivalently, the binding read sets are …"; "raising them cannot lower $\mathrm{OW}_K$, since it only lengthens runs".
* §7(2): "The run formula holds for any positive weights, with $U(m)$ replaced by the corresponding no-information value."
* §7(3): the exact formula of the internal V(n,k) result (removed: unpublished, not proved here).
* Definition 2.4 (R4): eq. (1) was stated without its one-line derivation (added).


## Formal verification status (2026-12-18)
Lean 4 + Mathlib ([formal/F010/SCOPE.md](../../../formal/F010/SCOPE.md)): the Theorem 5.2 case split, fact (iii) and the validity of w* are machine-checked over ℚ for all 2 ≤ K < n, *given* Lemma 3.3; the run formula and the upper bound are not formalised. The algebra of Lemma 4.5 is checked in cleared-denominator integer form in core Lean (F010Algebra.lean). Appendix C of the manuscript states the same boundary. The PDF was recompiled after this addition; the log shows no undefined references or citations.

## Added 2026-12-18: Corollary 2.8, the value of adaptivity
Suggested by an AI assistant (ChatGPT) that read the draft, and verified here. With nonadaptive readers (one fixed read set), N(n,K) = 2^{-K}U(n−K), attained only by the read set {1..K}. A/N > 9/13 for every 2 ≤ K < n, and A/N → 9/13 as K and n−K grow, so adaptive reading reduces the minimax regret by less than 4/13 ≈ 30.8%, a bound that is approached but never reached. The prefix reader alone gets 1/4. The proof uses only Lemma 3.3.

Exact check: [experiments/f010_nonadaptive_check.py](../../../experiments/f010_nonadaptive_check.py), [results/F010_nonadaptive](../../../results/F010_nonadaptive/) (176 checks, 0 failures; the 2,223 closed-form checks are replayable only from `experiments/f010_nonadaptive_ratio_check.py`, committed after review: see below). It compares against the manuscript reviewer's direct evaluator of Definition 2.2, which does not use the run formula; for n ≤ 6 that covers every read set, with inputs on a grid. A wrong-formula negative control fails, as it should.

Scope: the grid check shows that the worst case is reached and that no grid input exceeds it. The upper side over *all* inputs rests on Lemma 3.3. **Not yet independently reviewed.**

**Numbering note (2026-12-18).** Inserting Corollary 2.8 shifted the theorem counter. Remark [Scope] is now **2.9**; references to "Remark 2.8" in REVIEW_F010_PAPER, in this README's withdrawn-wording list and in HANDOFF mean Remark 2.9 of the current PDF. The review file is not edited. Appendix C now says "reports" for ChatGPT's 94-read-set reproduction, which we have not seen, and says the corollary is not yet separately reviewed.

**Corollary 2.8 review (2026-12-18, [REVIEW_F010_COR28](../../reviews/REVIEW_F010_COR28.md)): established with caveats.** The proof is sound given Lemma 3.3; the ratio statements also rest on Theorem 2.5. The reviewer's own evaluator, written from Definition 2.2, gives N = 2^{-K}U(n−K) with a unique minimiser {1..K} at 12 pairs.
**Provenance correction:** the line "closed-form ratio checks (n<=40): 2223; failures: 0" in results/F010_nonadaptive/check.stdout was appended by an inline script that was never committed, so it did not replay. That log is kept as it is. The script is now committed as experiments/f010_nonadaptive_ratio_check.py, and its output is in results/F010_nonadaptive/ratio_check.stdout (identical line). Wording fixes: the prefix reader is itself adaptive in its last two reads, and the 3/52 holds only in the limit; Appendix C now states the input grids.

## 22 December 2026
- `adaptive_reading.tex` / `.pdf`: first draft of 18 December, **unchanged**.
- `short_proof/F010_SHORT_PROOF.md`: self-contained note with the shorter proof (second version, after [independent review](../../reviews/REVIEW_F010_SHORT_PROOF.md): theorem and proof correct, three surrounding statements corrected). Meant for sharing by the owner.
- `adaptive_reading_v2.tex` / `.pdf`: second draft. Old proof kept, new sections "A second proof" and "Randomised slots". The wording of the new sections was [reviewed](../../reviews/REVIEW_LOOP_DESIGN.md) on 23 December (part D: correct; five small additions made). The later results on random reads ([RANDOM_READS](../../foundations/H1/RANDOM_READS.md)) are not in it. The owner decides whether it replaces the first draft.

## Changed 2026-12-23: random reads in the second draft
Only Remark "Randomised reads", discussion item 1 and one status item of `adaptive_reading_v2` changed, after the [random-reads review](../../reviews/REVIEW_RANDOM_READS.md). The new statements are quoted from [RANDOM_READS](../../foundations/H1/RANDOM_READS.md), not proved in the manuscript. The first draft `adaptive_reading.tex` is unchanged. The wording of these three places has not been reviewed.

## 26 December 2026: eight-page preprint by Astra, inspected here
Not in this repository's own drafts: a new, shorter paper ("Optimal adaptive queries for weighted threshold insertion"). [Inspection](inspection_2026-12-26/README.md): two fresh agents, no mathematical error; suggested version beside it. New here: two rounds are also *necessary* from two queries on; with a randomised slot adapting saves at most 2/5 (approached, never reached); the two-price value with random queries has a short proof (it was reached a third time, blind).
*20:20: Astra's six revisions are in; a third fresh agent read the whole manuscript: no mathematical error, no gap in a proof; its editorial repairs are in.*
