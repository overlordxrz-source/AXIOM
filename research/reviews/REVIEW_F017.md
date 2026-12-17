# Independent review of F017 (shared features of all optimal trees, and their margins)

Reviewer: a fresh agent with no shared context. Reviewed on 2026-12-17 at commit `2475c15` (the F017 files are unchanged since `0c40cbc`).
Material: `research/foundations/H1/F017.md`, `experiments/f017.py`, `results/F017/run.json`; the background model is from `research/foundations/H1/F015.md`.
Scratch work (reruns, independent code, outputs) is in `/var/folders/_p/fbqbbk0x7sbf8l4wjwzrz4d80000gn/T/tmp.bFOy81LIEI/`. This is a temporary directory and may be cleared.

**Summary.** Both facts are correct. The code computes what the note says it computes. A rerun reproduces `run.json` byte for byte. A separately written brute-force enumerator reproduces all 16 counters exactly and agrees with the author's functions on 300 varied instances. The defects are in interpretation and disclosure:
- The headline contrast for G3, .960 against .650, compares one test against a whole tree, and it is mostly a tie-breaking effect.
- The amendment made before the counted run turned G4 from a miss into a hit, and the note does not say so.

---

## 1. Fact 1 (set form): PASS, with one wording correction

**Claim.** With a full-support prior and reduced trees, a tree is optimal if and only if, at every promise it reaches, it uses a test in A\*(S).

**Proof check.**
- Write W(S) for the mass-weighted optimal cost from promise S. Under the uniform prior this is |S| times the expected cost, which is the code's convention.
- A tree's cost from S is C(S) = π(S)·p_i + C(a) + C(b), where i is the test at S and a, b are its two children.
- *If.* Suppose the tree uses a minimiser at every node. Induction from the leaves gives C(S) = W(S) everywhere, so the tree is optimal.
- *Only if.* Suppose the tree uses some i ∉ A\*(S) at a node S. Then C(S) ≥ π(S)p_i + W(a) + W(b) > W(S). Replacing the subtree at S with an optimal subtree lowers the total cost by C(S) − W(S) > 0, so the tree was not optimal.
- I checked this numerically. Counting trees that use minimisers everywhere (Bellman recursion) gives the same number as counting minimum-cost trees by explicit enumeration on 200 instances with non-uniform integer priors: 0 mismatches. The two counts also match on the 300 instances of section 4, where the author's count is compared with mine. On the 2,000 F017 instances, the aggregate `nonunique = 954` is reproduced.

**Role of full support.** Full support does two jobs:
- It makes every node of a reduced tree reached with positive probability, so "every node it reaches" means "every node".
- It makes the conditional prior on each promise well defined, so A\*(S) is defined.

The "if" direction does not need full support. The "only if" direction fails at null promises if A\*(S) is defined from conditional (normalised) values or from a per-promise prior, as in F015. With mass-weighted values, every splitting test minimises at a null promise, so the equivalence survives. The hypothesis as stated is sufficient, so the fact is correct.

**Gap: the meaning of "reachable".** The next sentence calls "S ↦ A\*(S) on reachable promises" a complete invariant of Opt(P). That holds only if "reachable" means *reachable by some optimal tree*: the closure of the full promise under minimising choices. This is the set the code's `walk` explores.
- On that set, Opt(P) determines A\* and A\* determines Opt(P). For any S on the set and any i ∈ A\*(S), some optimal tree reaches S and uses i there; this follows from the exchange argument above.
- If "reachable" means reachable by any reduced tree, Opt(P) does not determine A\*(S) at promises that no optimal tree visits. Two problems with the same Opt(P) can differ there. A\* is then an invariant of the problem P, not of Opt(P).

## 2. Fact 2 and the margin certificate: PASS, with clarifications

**The equivalence.** The set of reduced trees is finite. So "every optimal tree has X" holds iff no tree lacking X reaches V\*, iff min over ¬X > V\*. The convention V\*(¬X) = +∞ is needed when no tree lacks X; the code handles this case as "necessary". The statement is correct.

**Derivation of the certificate.**
- A tree's expected cost is linear in the prices: cost(τ) = Σ_i p_i · E[N_i(τ)], where N_i is the number of times test i is asked on the path of the true world.
- If every |d_i| ≤ δ, then |cost′(τ) − cost(τ)| ≤ δ · E[N(τ)] for every tree.
- Hence V\*′ ≤ V\* + δK, using the old optimal tree, and V\*′(¬X) ≥ V\*(¬X) − δK, where K bounds E[N].
- So the new margin is at least Δ(X) − 2δK. If Δ(X) > 2δK, X is still shared by all optimal trees.

The derivation is valid. It needs one implicit assumption stated: **X must be a property of the tree alone, not depending on prices.** "Test t is used somewhere" qualifies.

**Is n − 1 the right bound?** The proof needs a bound on the *expected* number of questions.
- In a reduced tree each question strictly shrinks the promise, so no path has more than n − 1 questions.
- A repeated test cannot split, so no path has more than m questions either. The bound min(m, n − 1) is also valid; here m = 5 = n − 1.
- n − 1 is therefore a valid bound on the expected number too. It is the tight uniform bound only when the prior is free: putting mass on the deepest leaf pushes the supremum to n − 1.
- Under the **uniform** prior, the largest possible expected number of questions is (n − 1)(n + 2)/(2n). A caterpillar tree that peels off one world at a time attains it, with Σ|S| over internal nodes = n(n + 1)/2 − 1. At n = 6 this is 10/3, not 5.
- Across the 2,000 instances, my enumeration finds a maximum expected number of questions of exactly 10/3 and a maximum depth of 5. No reduced tree exceeded min(m, n − 1) in 300 further instances with n from 3 to 7 and m from 2 to 6.

**Could the certificate fail in cases the code does not exercise?** Not for price changes.
- The argument holds for any full-support prior, any finite outcome alphabet (each question still shrinks the promise), and any n and m.
- I stress-tested it on 200 instances with non-uniform priors (weights 1–4), n from 3 to 6 and m from 2 to 6. For each cost-core test I set δ = 0.999 · Δ/(2(n − 1)) and tried all 2^m corner perturbations plus 20 random interior points. Result: 7,076 checks, 0 violations.
- *Negative control.* With K = 1/2, which is invalid, the same check finds 1,168 violations out of 7,076. In the F017 data, K = 1 gives 5 violations. So the check is able to detect a false certificate.

The certificate does not cover changes to the prior, or properties X that depend on the prices. In this run prices stay positive (p ≥ 1 and |d| ≤ ½), but a general statement should assume δ < min p_i so that the model's positive-price assumption still holds.

**How conservative it is.** Using the same 10,500 cost-core trials:

| constant K in Δ > 2δK | certified | violations |
|---|---|---|
| n − 1 = 5 (note) | 56 | 0 |
| 10/3 (sharp uniform-prior bound for n = 6) | 296 | 0 |
| per-instance max expected number of questions | 549 | 0 |
| 1 (not a valid bound; negative control) | 4,415 | 5 |

Among the 424 trials where a test left the core, the largest Δ/(2δ) was 25/22 ≈ 1.14. So the Reading's diagnosis is only partly right. Replacing n − 1 by the expected number of questions certifies at most 5.2% of trials. Most of the slack comes from assuming every price moves by the full δ in the most harmful direction.

## 3. The code: PASS

- **`solver`.** W(S) is the sum over the worlds in S of the cost to determination, so it equals |S| times the expected cost. The recursion |S|·p_i + W(a) + W(b) is correct. Infeasibility is handled correctly:
  - a mixed promise with no feasible split returns `None`;
  - children that return `None` are skipped;
  - `A(S)` checks for `None` before comparing.

  Without a ban, `W` never returns `None`, because the instance generator guarantees that every pair of worlds with different truth is separated by some test.
- **`used_by_all_and_some`.** Banning t at every node gives exactly the reduced trees that never use t. So "the value rises when t is banned" is the same as "t is used by every optimal tree" (Fact 2 with X = "uses t"). The infeasible case (`None`) is classified as necessary, with infinite margin.
  - The margin `(Wb(full) − v)/n` is computed while `v` is still the unnormalised W(full). It is therefore in expected-cost units, the same units as δ(n − 1). No unit error.
  - `walk` explores exactly the closure of the full promise under minimising choices, so `some` = tests used by at least one optimal tree.
  - `count` correctly multiplies the counts for the two children and adds over minimisers.
- **`one_tree` / `tree_cost`.** No promise can appear twice in one tree: siblings are disjoint and an ancestor strictly contains its descendants. So the `choice` dictionary, keyed by promise, defines one complete optimal tree. Its exact cost under the new prices is compared with the exact new optimum, so "stays optimal" is measured exactly.
  - The tie-breaking is uniform at each node, not uniform over Opt(P). This is consistent with "a tie-broken optimal tree".
- **Perturbation.** `Q(randint(−50, 50), 100)` draws exact rationals uniformly from a 101-point grid with step 1/100 in [−½, ½], independently for each price. δ = max |d_i| is exact.
  - The note says "changes in [−½, ½]" without mentioning the grid. On a grid, ties after perturbation keep a positive probability: 716 of 10,000 perturbed instances still have more than one optimal tree. In 9,970 of 10,000, the new core equals the set of tests used by some new optimal tree.
- **Quartiles.** The quartile slice takes indices 525, 1050 and 1575 of 2,100. Margins are multiples of 1/6, and the reported values 1/3, 2/3 and 1 are reproduced.
- **Off-by-one errors.** I found none.

## 4. Independent recomputation: PASS (0 mismatches)

I wrote a separate enumerator (`indep/treeenum.py`). It does not use the author's Bellman recursion or bitmasks.
- It lists every reduced tree explicitly, as a multiset of usage vectors, with worlds stored as frozensets. In a usage vector c, c_i is the sum of |S| over the nodes that ask test i.
- The cost of a tree is p·c/n, and test i is used somewhere iff c_i > 0. Core, necessary tests, margins, `some` and the number of optimal trees all follow from minimising over this explicit list.

Three checks:
- **All 2,000 F017 instances** (`indep/replicate.py`). I replayed the seeded random stream in the same order the author uses. The tie-broken tree is chosen from the set of root tests of minimum-cost trees, which is also computed by enumeration. **All 16 counters in `run.json` match exactly**, including the margin quartiles. An assertion checked that every tie-broken tree was optimal.
- **300 further instances** (`indep/crosscheck.py`, seed 4242).
  - Sizes: n from 3 to 7 and m from 2 to 6.
  - Prices: half the instances used integers 1–3, half used quarter-step rationals in [½, 3].
  - 78 of the 300 instances had more than one optimal tree.

  I compared the author's `used_by_all_and_some` outputs (value, core with margins, `some`, number of optimal trees) with mine: **0 mismatches**. I also compared the author's `A(S)` with the enumeration-derived set of optimal root tests on every mixed promise, 8,708 promises in all: **0 mismatches**.
- **Fact 1 count identity** under non-uniform priors: 200 instances, 0 mismatches (section 1).

## 5. Reproduction: PASS

`PYTHONPATH=. .venv/bin/python -m experiments.f017 <scratch>/run.json` ran in 9.8 s and exited with 0. Its output is **byte-identical** to `results/F017/run.json`; `cmp` reports no difference. The committed `stdout` differs from `run.json` only by a trailing newline.

## 6. Do the claims match the numbers? Forecast scoring and novelty: PARTIAL

**Arithmetic in the results table.** All figures check out: 954/2000 = .477; 10076/10500 = .960; 6498/10000 = .650; 56/10076 = 0.56%; 554/2000 = 27.7%; 8344/10000 = .834; 2198 + 2100 = 4298. The Brier score is .044: ((.01)² + (.15)² + (.25)² + (.30)²)/4 = .0438, over G1–G4. The falsifier carried no probability and is correctly left out of the Brier score. Under the amended definitions, G1–G4 are scored faithfully.

**(a) The amendment turned G4 from a miss into a hit, and the note does not disclose it.**
- The pre-amendment code gave infeasible bans a sentinel value of 10⁹. Necessary tests would then have counted as core tests with huge margins: certified, and always staying core.
- Under G4 as first written ("of core tests that stay core, at most half were certified"), the count is (56 + 10,990)/(10,076 + 10,990) = **11,046/21,066 = .524 > .5**. My enumerator reproduces this. That is a **miss**, and the Brier score would be .144 instead of .044.
- The amendment's reasoning is sound: an infinite margin certifies trivially, so it says nothing about how conservative the certificate is. It also made G3 and the falsifier harder, not easier.
- The timing is consistent with the claim that the amendment came before the counted run. Forecast commit 17:59:23; amendment commit 17:59:38; `results/F017/stderr` created at 17:59:38; outputs at 17:59:47, which matches the 9.8 s run time.
- But the 15 s gap between the two commits is long enough for a full run of the original code, so the files alone cannot settle it.
- Because the amendment changed a forecast's outcome, the note should report both scorings.

**(b) The G3 contrast mixes two levels and is mostly a tie-breaking effect.** G3 is a hit as worded. But the Reading's sentence that the set-level invariant "carries structure that the individual optimal path does not" overstates it.
- The .960 is a per-test event: one cost-core test stays core. The .650 is a whole-tree event: every node of one tree stays optimal.
- Most of the .650 is ties. Prices are integers, so ties are common, and the random rational perturbation almost always breaks them. A randomly tie-broken member of a tie set then usually loses.

| comparison (10,000 perturbations unless stated) | set level | single tie-broken tree | gap |
|---|---|---|---|
| as scored (G3): cost-core test stays core / tree stays optimal | .960 | .650 | +.31 |
| tree level: *some* old optimal tree stays optimal / that tree stays optimal | .898 | .650 | +.25 |
| test level: cost-core test stays core / a non-necessary test of the tree is still in every new optimal tree | .960 | .860 (11,541/13,420) | +.10 |
| unique-optimum instances only: cost-core stays / tree stays | .956 (5,514/5,770) | .878 (4,590/5,230) | **+.08** |
| tied instances only: cost-core stays / tree stays | .964 (4,562/4,730) | .400 (1,908/4,770) | +.56 |

Also, the new optimal set is contained in the old one in 8,966 of 10,000 perturbations, and the whole cost-core set stays core in 6,877 of 7,230 perturbations with a non-empty cost-core.
- When the optimal tree is unique, the gap is +.08, below the .20 bar that G3 set.
- The qualitative direction holds at every level. The stability of shared features comes from their positive margin. A tied tree has margin zero by definition, so its fragility is close to automatic.
- The phrases "any single optimal trajectory" and "the individual optimal path" also misname the object. What was measured is a *tree* (a policy) chosen by random tie-breaking, not a trajectory or a path.

**(c) Minor points.**
- G1's own test had little power: only 56 trials were certified. Support for G1 comes from the proof and from the adversarial stress test above, not from the 56 trials.
- More than half the core (2,198 of 4,298 tests) is forced by feasibility rather than by cost. The note reports this, but the Reading could say so.
- The results header still says "not yet independently reviewed".

**Novelty.** Calling both facts standard is appropriate.
- Fact 1 is Bellman's principle of optimality in its "all optimal policies" form: a policy is optimal iff it is greedy with respect to the optimal value at every state reached with positive probability.
- The equivalence in Fact 2 is a tautology over a finite set.
- The certificate is the usual Lipschitz bound for a minimum of linear functions of the costs, as in sensitivity and stability-radius analysis of combinatorial optimisation with linear objectives. Two related ideas are LP "persistency" (a variable that is 1 in every optimal solution) and stability-radius bounds of the form gap/(2·max support size). Both are recalled from memory; I had no network and did not verify specific references.
- Nothing in F017 should be cited as new.

## Process note (reviewer's own deviation)

The cross-check script imported `experiments.f017` under `python -I`. The `-I` flag ignores `PYTHONDONTWRITEBYTECODE`, so Python wrote `experiments/__pycache__/f017.cpython-312.pyc` (mtime 18:08:34). That folder is git-ignored. Writing it broke the review rule "never write into experiments/". I left the file in place rather than delete something that may have existed before. No tracked file was changed, and no state-changing git command was run.

---

## Overall verdict: **ESTABLISHED WITH CAVEATS**

Facts 1 and 2 are correct, and both are standard. The code is correct and reproduces byte for byte. An independent enumerator confirms every count. The caveats concern the meaning of "reachable" in Fact 1, how much the G3 contrast supports, and disclosure of the G4 amendment.

### Required corrections

1. **Fact 1 wording.** Replace "on reachable promises" with "on promises reachable by some optimal tree (the closure of the full promise under minimising choices)". Under the broader reading, A\* is an invariant of P but not of Opt(P). Optionally state that full support is used only for the "only if" direction.
2. **Fact 2 wording.** State that X must be a property of the tree that does not depend on prices. State that the derivation bounds the *expected* number of questions: n − 1, or min(m, n − 1), is a valid bound, and under the uniform prior the sharp value is (n − 1)(n + 2)/(2n) = 10/3 at n = 6. Mention δ < min p_i if the statement is meant to keep prices positive.
3. **Disclose the G4 dual scoring.** Under the pre-amendment wording G4 scores 11,046/21,066 = .524, a miss, and the Brier score would be .144. Keep the amended scoring, but report both. Note that the file times are consistent with the amendment coming before the counted run, but cannot exclude an earlier full run in the 15 s window.
4. **Rewrite the Reading on G3.**
   - Say that +.31 compares a per-test event with a whole-tree event and is driven by ties.
   - Report the like-for-like figures: tree level .898 vs .650; test level .960 vs .860; unique-optimum instances .956 vs .878, which is +.08 and below the .20 bar.
   - Replace "any single optimal trajectory" and "the individual optimal path" with "a randomly tie-broken optimal tree (policy)".
5. **Make the Reading's account of the certificate's slack precise.** Using the expected number of questions certifies at most 549 of 10,500 trials (5.2%). Most of the slack is the assumption that every price moves by the full δ in the most harmful direction. The largest Δ/(2δ) among the tests that left the core was 25/22.
6. **Describe the perturbation as a 101-point grid with step 1/100 in [−½, ½].** As a result, 7.2% of perturbed instances still have tied optima.
7. **Link this review** in the results header in place of "not yet independently reviewed", recording the verdict "established with caveats".
