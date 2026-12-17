# F010 adaptive reader, A(4,3) = 1/80 · Independent review

**Verdict: established with caveats.** A(4,3) = 1/80 holds within F010's model. It rests on the tree normal form (B), deterministic decoders and worst-case regret, all inherited from F010_COMPLETE. The note's lower-bound sentence is correct only for the closed chamber of sorted prices. The strict model needs one extra perturbation step, given below. There is also a direct hand proof of the lower bound that uses no grid. The upper bound B was derived inside an earlier review and had never been checked by anyone else. It is checked here for (3,2), (4,2) and (4,3). I also found that the note understates its results: on grids that contain v₀, the same computation gives **A(3,2) = 1/40 = B(3,2)** and **A(4,2) = 3/104 = B(4,2)**. This finding is the reviewer's own and has not itself been independently reviewed.

Reviewed by an independent agent (a fresh agent that did not produce the work). Not formally verified.

Scope: packet `PACKET_F010_ADAPTIVE.md`, `F010_ADAPTIVE.md`, `F010_RELATIONAL.md`, `F010_COMPLETE.md`, `F010_INTERMEDIATE.md` (model and (B)), `DEEP_F010.md` (normal form), `REVIEW_X3_X3b_F010R.md` §4, `experiments/f010_adaptive.py`, and the `results/F010h/adaptive_*` files.

Scratch (temporary): `/private/tmp/claude-501/s/351255351757/scratchpad/f010review/`. It holds `replay.py`, `replay2.py`, `mine.py` (my own solver, which imports nothing from the repo), `brute.py`, `witness.py`, `controls.py` and their `.stdout` files.

## Packet rows

|Row|Status|Evidence|
|---|---|---|
|1 Grid solver replay|**PASS**|The repo solver was rerun into scratch for 10 of the 14 committed configurations: (3,2) G = 6, 12, 24; (4,3) G = 6, 10, 14; (3,1) G = 6; (4,1) G = 6; (4,2) G = 6, 10. Every output dict is identical to `adaptive_grid.json`, with 0 diffs. Run times were 0.3–63 s. The solver file is unchanged since the forecast commit c2190e8, and the raw files are unchanged since 9faf486. The correction commit c526c56 touched only the note|
|2 Lower bound A_G ≤ A|**PASS in the closed chamber; PARTIAL as written for the strict model**|See attack point 1. Repaired here by a perturbation step, and separately by a direct one-world proof for (4,3) and (3,2)|
|3 Upper bound B, and B(4,3) = 1/80|**PASS** for (4,3), (3,2), (4,2)|Hand check below. From the formulas: M₃ = 32, W₃ = 1/32, c = 2, v₀ = 1/5, U(4,3) = 1/64, (1−v₀)U = 1/80, U(4,4) = 0, so B(4,3) = 1/80. The general 2 ≤ K < n argument also reads correctly, but I checked it in detail only for these three pairs|
|4 Controls|**PASS**|K = 1: adaptive equals fixed in every row (D2). The reviewer's reader is at least A_G in every row, with equality in all of them (D3). A_G ≤ B for K ≥ 2 in all 14 committed rows and in every extra row of mine (D1)|

## Independent recomputation (attack point 2): PASS

* **My own solver** (`mine.py`). It uses integer arithmetic in units of 1/(2^(n+1)·2G), a different state key (a tuple of world indices plus the set of indices read), numpy tensors of slot costs, and no early stop on singleton fibres. Results:
  * A₁₀(4,3) = **1/80**; A₁₄(4,3) = 11/896; A₆(4,3) = 1/96.
  * A₆(3,2) = **1/48**; A₁₂(3,2) = **3/128**; A₆(3,1) = 7/96 = fixed.
  * All of these equal the repo's values.
* **Literal brute force, without backward induction** (`brute.py`). It enumerates every adaptive strategy for (3,2), i.e. a first index and then a second index for each observed value, and takes the worst case over leaves exactly. Results:
  * G = 2: 1/64 over 24 strategies.
  * G = 3: 1/48 over 48.
  * G = 4: 3/128 over 96.
  * G = 6: 1/48 over 384.
  * All four agree with my solver.
* **Controls** (`controls.py`).
  * Positive: the fixed reader at (2,1) gives exactly U(2,1) = 1/16.
  * Negative: a decoder forced to commit to a slot before seeing t gives 3/20 at (4,3), G = 10, far above 1/80.
  * Negative: a deliberately wrong target (1/96) is rejected.
* **Solver semantics.** The solver's regret is max over leaves, then max over half-step t, of min over slots j ∈ {0,…,n} of max over the leaf's worlds of (B). That is exactly the worst-case regret of a deterministic reader plus slot-decoder, so it matches the definition of A(n,K) in F010_ADAPTIVE. A reader that reads labelled values, with the decoder seeing those values, can recover the indices read anyway, because the strategy is deterministic. In the solver, `reviewer` matches the published reader: for K = 3 it reads a₁, then a₃, then a₂ if a₃ ≥ v₀ and a₄ otherwise. A tie at v₀ takes the ≥ branch, as in the note.

## Attack points

### 1. Is A_G a lower bound on the continuous A? PASS in the closed chamber; needs a step for the strict model (supplied)

* **Direction.** Take any continuous strategy (σ, j(·, t)), defined on the **closed** chamber 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1.
  * Restricted to grid worlds, every index choice depends only on values already read, and those are grid values. The slot choice at a half-step t is a function of (leaf, t).
  * So the restriction is a valid grid strategy. Its regret over grid worlds and half-step t is at least A_G.
  * Its full regret over all worlds and all t ∈ [0,1] is at least that.
  * So A ≥ A_G. Fewer challenge values only weaken the adversary. The worst t need not be a half-step; that does not matter for this direction.
* **Gap.** The base model (F010_INTERMEDIATE) has strictly sorted prices, 1 ≤ a₁ < … < aₙ ≤ 2. F010_COMPLETE uses the closed chamber only as a relaxation that "can only raise the supremum". That is valid for upper bounds, not for lower bounds.
  * Grid worlds include ties and the endpoints, so a strategy of the strict model is not defined on them. The note's sentence does not cover this.
* **Repair, checked.** Map grid world g to aᵢ = (1 − 2nε)·gᵢ/G + iε.
  * This is strictly increasing in i, stays inside (0,1), and is injective in gᵢ for each fixed index i.
  * So a strict strategy run on perturbed grid worlds still induces a grid strategy.
  * Cost (B) is Lipschitz in a, with constant Σλᵢ < 1/2. So the strict sup is at least A_G − O(ε), and letting ε → 0 gives A_strict ≥ A_G.
* **Direct proof without a grid** (`witness.py`). Take the base world w = (0, 1/5, 1/5, 1).
  * Any reader that reads at most 3 indices skips some index m on w.
  * The leaf of w also contains w with a_m moved to either end of its gap, because the values read are unchanged.
  * At t equal to the midpoint, every slot costs at least λ_m·gap/2 in one of the two worlds.
  * For m = 1, 2, 3, 4 this bound is 1/40, 1/80, 1/40, 1/80. So A(4,3) ≥ 1/80.
  * Checked exactly on strictly increasing perturbations: the shortfall is 2.9·10⁻⁴ at ε = 10⁻³ and 2.9·10⁻⁷ at ε = 10⁻⁶, and tends to 0.
  * Control: base value 1/10 instead of 1/5 gives only .0062.
  * The same argument with w = (0, 1/5, 1) gives A(3,2) ≥ 1/40, from the bounds 1/40, 1/16 and 1/40.
  * This also explains the grid pattern: A_G(4,3) = 1/80 exactly when 5 divides G. That holds at G = 5, 10, 15 and 20, and A_G < 1/80 at every other G computed (2–16 and 18).
* **Inherited premise.** Replacing every decoder by a slot decoder is the reviewed normal form (B) of DEEP_F010. It is pathwise nonincreasing on a fixed tree, so it is valid for lower bounds too. It is deterministic: DEEP_F010 notes that mixing slots can halve the regret. So A(4,3) = 1/80 is a statement about deterministic decoders under (B). Neither the note nor the packet says so.

### 2. Is the solver exact? PASS

* It uses Fraction throughout.
* It covers every information state: the leaf key is the set of (index, value) pairs read.
* It tries every unread index, every value present in the fibre, every slot from 0 to n, and every half-step t.
* The early stop on singleton fibres is harmless, because a singleton has regret 0.
* An independent implementation and a literal brute force agree with it (see above).

### 3. B(4,3) = 1/80, and is B proven? PASS for (4,3), (3,2) and (4,2)

* **Source.** REVIEW_X3_X3b_F010R §4(b). That reviewer wrote of their own bound "This argument is mine and has not been independently reviewed". The author then re-derived it and checked it on grids. Grid checks of a reader can only refute an upper bound, never confirm one, because a grid sees fewer worlds. So F010_ADAPTIVE's "B is a proven upper bound" had no independent check before this review.
* **(4,3), checked by hand over the closed chamber, so it also holds in the strict model.**
  * The reader reads a₁, then a₃. Here v₀ = 1/5.
  * If a₃ ≥ 1/5, it reads a₂. Only a₄ ∈ [a₃, 1] is unknown, with λ₄ = 1/32. Using slot 3 or slot 4 by the midpoint rule costs at most (1 − a₃)/64 ≤ 1/80. For t < a₃ the cost is 0.
  * If a₃ < 1/5, it reads a₄. Only a₂ ∈ [a₁, a₃] is unknown, with λ₂ = 1/8. The midpoint rule costs at most (a₃ − a₁)/16 < 1/80. Every other price is known, so other t cost 0.
  * So B(4,3) = 1/80 is an upper bound.
* **(3,2)**, with v₀ = 1/5.
  * If a₂ ≥ 1/5, read a₁. Only a₃ is unknown, so the cost is at most (1 − a₂)/32 ≤ 1/40.
  * Otherwise read a₃. Only a₁ ∈ [0, a₂] is unknown, so the cost is at most a₂/8 < 1/40.
* **(4,2)**, with v₀ = 3/13.
  * If a₂ ≥ v₀, read a₁. The tail a₃, a₄ is the no-information problem, already reviewed in F010_RELATIONAL Part 1. Its cost is (1 − a₂)·3/80 ≤ 3/104.
  * Otherwise read a₃. The a₁ term costs a₂/8 < 3/104, and the a₄ term costs at most 1/64 < 3/104.
* **The general 2 ≤ K < n argument.** The branch costs are (1 − a_K)·U(n,K) on one side, and on the other max(λ_{K−1}·a_K/2, (1 − a_{K+1})·U(n,K+1)). The value v₀ balances 2v₀/M_K against (1 − v₀)·U(n,K), which holds exactly when c = 1 + 1/(M_K W_K). I checked the algebra.

### 4. Non-nested grids. PASS, no subtlety

* Each grid gives its own valid lower bound, so 11/896 at G = 14 is consistent.
* G = 10 attaining B is sufficient, and G = 5, 15 and 20 give 1/80 as well.
* The half-step challenge set at G = 10 includes t = 1/10 and t = 3/5. These are the two midpoints the witness needs.
* **Falsification test.** A_G > B at any G would refute B or the lower-bound lemma. No case appeared in 38 distinct grid values from the repo and my solver together: (4,3) at 17 values of G from 2 to 20; (3,2) at 12 values from 2 to 30; (4,2) at 9 values from 4 to 16.

### 5. Wording. PARTIAL

|Text|Issue|Suggested|
|---|---|---|
|"A(4,3) = 1/80 exactly"|Correct, but conditions unstated|"… exactly, for deterministic readers and decoders under normal form (B)"|
|"a continuous strategy restricted to grid worlds and grid t is a grid strategy"|Holds only in the closed chamber|Add the perturbation step, or cite the one-world proof|
|"B is a proven upper bound"|Derived inside a review and checked by no one else until now|"proved in REVIEW_X3 §4(b); checked by an independent reviewer for (3,2), (4,2), (4,3)"|
|"Elsewhere the reviewer's reader is … a candidate optimum"; "(4,2) … 7% below (D4 missed)"|**Understated.** The computed grids (6, 12, 24 and 6, 10, 14) omit v₀|(3,2): A = 1/40 (G = 5, 10, 15, 20, 30; and the one-world proof). (4,2): A = 3/104 (G = 13, repo code and mine). Both still need review of this finding. The D4 miss is a grid artifact, but as registered it stays a miss|
|"On every grid computed, the reviewer's reader equals the exact grid optimum"|Correct as stated|—|
|Status line "not yet independently reviewed"|—|Update it after acting on this review|

## Under-justified premises

1. Strict versus closed chamber, for the lower bound. Repaired above.
2. Normal form (B) and deterministic decoders. Inherited from earlier work, but not stated.
3. The tail value (1 − a)·U(n,K) depends on the reviewed no-information problem from F010_RELATIONAL Part 1. That is fine, but it is a dependency.
4. For (4,2), the lower bound rests on the grid computation plus the perturbation step only. A single-world witness built from (0, 3/13, 3/13, 1) reaches only 3/208, so I found no hand proof for that pair.

## Accounting

* All of my runs were CPU only and short.
  * Repo replays: 2.6 min and 1 min.
  * My solver: under 2 min for everything, including the 28-row sweep.
  * Brute force and witness checks: seconds each.
* No job ran longer than 20 minutes, and nothing was killed.
* Short foreground scripts (a few seconds each) overlapped the background replays. None was heavy.
* I waited with foreground `sleep` (30–90 s), a slip against the long-jobs rule.
* No network was used, no git writes were made, and no existing file was modified. This file is the only one written in the repo.
