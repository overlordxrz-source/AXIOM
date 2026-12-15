# REVIEW_003b: independent review of E003b

**Reviewer:** independent agent with no shared context. I did not produce this work.
**Date:** 2026-12-14. **Repo HEAD:** 241b621. **Data commit:** ff5a9dd.
**Constraints kept:**
- No network.
- No tracked file modified: `git status --porcelain` shows only this file. Running pytest refreshed the untracked
  `.pytest_cache`.
- No git writes.
- My scripts and outputs are only under `scratch/review_003b/`.
- At most one CMS process ran at a time. Nothing ran longer than 20 minutes or used more than 4 GB, so nothing had
  to be killed.

**Verdict, in short:** established with caveats. The correctness and soundness claims (D1) hold, and I checked them
independently. All 2,080 instances are UNSAT. Ps and Pe are sound under my own brute-force checker, including on
adversarial cases. Every number in `summary.json` replays bit-for-bit, and my own code reproduces the headline
numbers.

The D5 mechanism (CMS repairs split groups by variable elimination) is confirmed by my elimination-off runs, which
have negative controls.

The caveats concern interpretation:
- CMS's "fixed per-call cost" is mostly preprocessing, not process start;
- "no break-even" depends on the probe not being charged an interpreter start;
- the five-stratum representational boundary is a ratio-of-means effect carried by a subset of instances, and three
  more strata show a modest saving;
- "0 conflicts on every hard split instance" is false as worded;
- several numbers come from uncommitted post hoc code;
- some prose overstates.

## My scripts

All are under `scratch/review_003b/`.

| file | what it does | output |
|---|---|---|
| `my_analysis.py` | recomputes everything from the raw jsonl; imports nothing from the repo | `my_analysis.out` |
| `extra1.py`, `extra2.py` | split X1 counts, coupling of the two CMS seeds, diagnostic ranges, binning sensitivity | `extra1.out`, `extra2.out` |
| `soundness.py` | my own brute-force model-set checker for Ps, Pe and Pse; the probes under test are imported, the checker is mine | `soundness.out` |
| `gen_check.py` | generator checks at V = 6 and 8 by bitset brute force; regenerates 60 E003b instances from their raw seeds | `gen_check.out` |
| `cms_checks.py` | my own CMS runner: x-line premise, CMS floor, the split/elimination mechanism, structure handover | `cms_*.out` |
| `cms_control.py` | negative controls for the varelim test; same-session probe timing | `cms_control.out` |
| `extra3.py`, `extra4.py` | bootstrap CIs and instance-level fractions for the handover ratio | `extra3.out`, `extra4.out` |
| `exact0.py` | genuine exact = 0 cases for Ps | `exact0.out` |

**Invocations.** Each was run from the repo root, with stdout redirected to the matching `.out` file:
- `.venv/bin/python -I scratch/review_003b/{my_analysis,extra1,extra2,extra3,extra4}.py results/E003b`
- `.venv/bin/python scratch/review_003b/soundness.py 4000`
- `.venv/bin/python scratch/review_003b/gen_check.py`
- `.venv/bin/python scratch/review_003b/cms_checks.py {premise,floor,mech_split,mech_mixed,handover}`
- `.venv/bin/python scratch/review_003b/cms_control.py`
- `.venv/bin/python scratch/review_003b/exact0.py`

## Dependency chain

### Row 1: tests. PASS

```
$ .venv/bin/python -m pytest -q
48 passed in 7.18s
```

### Row 2: Ps and Pe soundness. PASS

I read the code and wrote my own brute-force checker (`soundness.py`). It enumerates all assignments and compares:
- for Ps: models(F) against models(eqs ∧ residual);
- for Pe: models projected onto the non-eliminated variables. It also requires every reconstructed full model to
  satisfy the original F, and requires that no eliminated variable survives in the output;
- for Pse: the same projection test.

All 22 hand-made adversarial cases pass:
- Ps:
  - both parity classes present, which yields contradictory equations and is correct;
  - a unit clause subsuming two patterns;
  - a class covered only by shorter clauses;
  - duplicate exact patterns plus another class's clause;
  - a repeated-variable clause that would subsume, correctly excluded;
  - a chain in which a promoted 2-XOR's clause also subsumes a 3-class;
  - a 4-variable class with mixed 2- and 3-clause subsumers;
  - a short clause with the wrong signs, which is correctly not promoted;
  - a tautology.
- Pe:
  - y twice in one clause;
  - y and ¬y in one clause;
  - a duplicate of y's clause;
  - a tautological resolvent;
  - an empty resolvent;
  - a chain that exercises the `touched` rule;
  - a same-sign (pure-literal) pair;
  - the split encoding.

```
hand-case failures: []
random: {'ps': 4000, 'ps_fail': 0, 'ps_promoted': 2959, 'ps_repaired': 1477, 'pe': 8000, 'pe_fail': 0,
         'pe_elim': 2149, 'pse_fail': 0, 'bug_ps_caught': 1091, 'bug_pe_caught': 858}
```

**Positive control.** My checker catches both planted bugs (1,091 and 858 times), so it has power.

**Why Ps is sound, independent of chaining.**
- Every promoted equation is implied by F itself: each pattern is a clause of F or is subsumed by one.
- The residual is a subset of F.
- Every dropped clause is a pattern of a promoted class, so it is implied by that class's equation.

So the two model sets are equal whatever order the promotions happen in, and dropping all duplicate copies is
correct.

**Why Pe is sound.**
- A clause that contains y twice, or both y and ¬y, puts the same clause index into `occ[y]` twice. Then
  `len(ids) != 2` or `ids[0] == ids[1]`, and y is skipped.
- `touched` and `alive` keep `occ` exact within the single pass.

### Row 3: instances are UNSAT, and shortened groups imply their XOR. PASS

From `gen_check.py`. Small V (6 and 8) was checked by brute force over all assignments. There were 720 instances:
4 values of ρ × 3 modes × 5 values of g × 2 parities × 3 seeds × 2 values of V.

```
{'inst': 720, 'odd_unsat': 360, 'odd_total': 360, 'local_ok': 5040, 'local_tot': 5040, 'even_shorten_subset': 192,
 'even_split_proj_equal': 96, 'even_total_shorten': 192, 'even_total_split': 96, 'ps_eq': 720, 'pe_proj': 720,
 'pse_proj': 720, 'graph_ok': 720, ...}
```

- **Local checks (5,040 of 5,040).** For every vertex, its local clauses are checked on their own, not inside F,
  where implication would be trivial because F is UNSAT:
  - for each shortened group they imply its XOR, and strictly so;
  - for each split group, after projecting out y, they equal its XOR;
  - for each intact group they equal its XOR.
- **Even-parity (SAT) instances,** a non-trivial semantic check:
  - shortened models ⊆ Tseitin models;
  - split models projected onto the original variables = Tseitin models.

**60 E003b instances regenerated from the seeds in the raw jsonl** (V = 40 and 60):

```
{'n': 60, 'm': 60, 'hidden': 60, 'probe_eqs': 240, 'probe_res': 240, 'probe_consistent': 240, 'local_all': 60,
 'charge_odd': 60, 'connected_cubic': 60}
```

- Each regenerated instance matches the raw record, and so does every probe's equation count, residual count and
  consistency.
- Every vertex group implies its XOR and the total charge is odd. Summing the implied equations gives 0 = 1, so these
  60 instances are proved UNSAT without CMS.
- Minor deviation: `rewire_graph` uses `round(ρ|E|)`, while the preregistration and the report say ⌊ρ·|E|⌋. The two
  differ only at V = 60, ρ = 0.05: 5 swaps instead of 4, because 0.05 × 90 = 4.5000000000000004 in floating point.
  This has no material effect.

### Row 4: replay of the analysis. PASS for `summary.json`; PARTIAL for the report as a whole

```
$ cp results/E003b/raw_*.jsonl scratch/review_003b/replay/
$ .venv/bin/python experiments/e003b_hidden_structure.py analyse --config configs/e003b.json --out scratch/review_003b/replay
$ cmp scratch/review_003b/replay/summary.json results/E003b/summary.json && echo IDENTICAL
IDENTICAL      (sha1 4585582590ca3181094ee135088cf5a68775b59a for both)
```

**Not reproducible from committed code.** No committed script and no log produces these report numbers:
- the Q4 confidence intervals: [0.55, 0.66] for shorten, [0.46, 0.58] for mixed, and the split range "−0.05 to 0.11";
- the CMS 0-conflict CPU statistics (0.033 s median, p10 0.025, p90 0.045);
- the post hoc 0.025 s diagnostic, both its range "0.10–0.91" and its five ratios;
- "14/30 series peak at ρ = 0.4".

`summary.json` holds only the point Spearmans. I recomputed all of these with my own code (below). Most agree. The
exception is the "0.10–0.91" range, which I cannot reproduce.

### Row 5: provenance. PASS

- Both meta files record `"commit": "ff5a9dd…", "dirty": false`, started at 2026-12-14 21:15:04.
- ff5a9dd is the A1 commit (21:15:04), so A1 precedes the confirmatory data.
- `git diff fc34a7e ff5a9dd -- axiom experiments tests configs` touches only `experiments/registry.json`. The pilot
  (run at fc34a7e) and the confirmatory run used identical code, and no code changed between ff5a9dd and HEAD.

Timeline note: the preregistration (fe10ba3, 21:05:53) says that no E003b code exists. The code commit, with gate
results already in its message, followed 4 minutes later (fc34a7e, 21:09:52). This is consistent with fast agent
work, but git cannot prove that the code did not predate the preregistration. That concerns the code, not the data,
and A1 itself is in order.

## Recomputations with my own code (task 3)

From `my_analysis.out`. My code composes the arms independently and does not import the repo's analysis functions.

| quantity | report | mine |
|---|---|---|
| (a) Spearman(X1 conflicts, g), shorten, bins ≥ 1e3 (pooled) | 0.60 [0.55, 0.66] | **0.604 [0.545, 0.659]**, n = 571 |
| … within bin 1e3–1e4 / 1e4–1e5 / ≥ 1e5 | not reported | 0.320 [0.20, 0.43] / 0.784 [0.72, 0.84] / 0.714 [0.58, 0.81] |
| … V = 40 / V = 60 | not reported | 0.334 / 0.757 |
| … partial Spearman, controlling for h | not reported | 0.597 |
| mixed, pooled | 0.52 [0.46, 0.58] | 0.518 [0.454, 0.581] |
| split, pooled | −0.05 to 0.11 | 0.027 [−0.049, 0.109]; but ≥ 1e5 alone gives 0.127 [0.047, 0.233] |
| (b) median h, V = 60, ρ = 1, shorten: g = 16 vs g = 0 | 29,198 / 191,488 = 0.15 (6.6×) | 29,198.5 / 191,488.5 = **0.1525** (6.56×) |
| (c) G-applic vs oracle | 1.257 mean, 1.05 median, 1.33 geomean | **1.2568, 1.0520, 1.3254**; mean gap 0.478 ms; G-applic = Pseg on every instance |
| (d) Pseg/best CPU across all 73 strata | 0.007–0.083 (ratio of means) | 0.0071–0.0826; median 0.0100–0.0810; geomean 0.0123–0.0814 |
| (d) X1/X2 median conflicts | 0/24,067; 24/22,250; 4,341/24,794; 22,748/21,284; 11,125/195,510; 0/194,070 | identical |
| (d) diagnostic ratios | 0.016, 0.023, 0.008, 0.021, 0.011 | 0.016, 0.023, 0.008, 0.021, 0.011 |
| Q4 second clause: X1/X2 medians at shorten g = 16 | 0.86 and 1.07 | 0.862 and 1.069 |
| Spearman(h, ρ) / Spearman(h, g) | as in the table | identical to 2 dp |
| non-monotone series | 14/30 | 14 (the 30 counts the shared g = 0 series three times; none of those peak, so it is 14 of 26 distinct series) |
| overlap: ≥ 10 per (mode, g) in 1e3–1e4 and 1e4–1e5 | yes | yes; minimum 38 |
| budget table | as reported | identical |
| CMS CPU at 0 conflicts | 0.033 median, p10 0.025, p90 0.045 | 0.0333 / 0.0247 / 0.0459 (n = 7,261 runs); established arms alone 0.0329 / 0.0250 / 0.0457 |
| Pseg cost | median 0.0022 s, max 0.0074 s, about 9,200 ops | 0.0022 / 0.0074; maximum ops (probe + Gauss) 13,954 |
| tails: top-10% share and p99 | X2 0.78 / 12.4; X1 0.46 / 0.72; Psex 0.14 / 0.056; Pseg 0.18 / 0.004 | identical |
| Q8: ·x arms; ·g arms | 0.89–1.27; 0.03–0.08 | 0.89–1.27; refuting ·g arms 0.03–0.08 |

The "about 9,200 ops" probably refers to a different quantity, for example the probe ops alone at the maximum-CPU
instance. It is not a claim that matters.

## Attack points

### 1. The fixed-cost confound. PARTIAL: the direction is right, the cost is mislabelled, and the five-stratum boundary is a property of ratios of means

**(i) What the "fixed cost" is.** I ran CMS on trivial files, 20 runs each, with my own runner (`cms_floor.out`):

| run | median CPU |
|---|---|
| trivial UNSAT file, X1 | 0.0026 s |
| trivial SAT file, X1 | 0.0026 s |
| trivial UNSAT file, X2 | 0.0024 s |
| regenerated intact V = 60 Tseitin (240 clauses, 0 conflicts), X1f | 0.0171 s |
| the same, X1 | 0.0170 s |

- Process start plus parse is therefore about 2.5 ms, or 10–15% of the floor.
- About 85–90% of the floor is CMS's default preprocessing pipeline running on the formula.
- On this grid it is nearly constant: in the recorded data, the median CPU at 0 conflicts is 0.0319 s at V = 40 and
  0.0343 s at V = 60 (`extra2.out`). So "near-constant per call on this grid" is fair.
- But it is preprocessing work, not exec, and it would grow with formula size. The ledger's "33 ms fixed per-call
  cost" should say "about 30 ms of CMS preprocessing per call (about 2.5 ms of it process start and parse)".
- **Between-session variation.** In this session, absolute CPU is about 1.7–2× below the recorded run. CMS takes
  17 ms here against a recorded 28–33 ms on the same instances, and Pseg takes 1.2 ms against a recorded 2.2 ms
  (`cms_control.out`, `cms_handover.out`).
- Within-session ratios are stable: Pseg/CMS-floor is about 0.07 in both sessions. I do not know the cause of the
  shift. Performance/efficiency-core scheduling is only a guess.

**(ii) Accounting convention (the asymmetry).** The probe is timed in-process (`process_time_ns`), with no
interpreter start; CMS is charged its exec. Measured in this session:
- `python -I -c pass` costs 0.0109 s of CPU;
- importing the probe modules brings it to 0.0186 s;
- Pseg costs 0.0012 s;
- CMS on a 0-conflict V = 60 file costs 0.017 s.

Under two consistent conventions:

| convention | Pseg/CMS in the 0-conflict strata | effect |
|---|---|---|
| both in-process (subtract CMS's ~2.5 ms exec and parse) | about 0.08 | the report's ratios barely move |
| both as fresh processes | (1.2 + 11–19 ms) / 17 ms ≈ 0.7–1.2 | about parity |

The report's "break-even: none; the refuting guard is cheapest in every bin including h < 1e2" therefore holds only
under the preregistered in-process accounting for the probe. Under symmetric process accounting, the 0-conflict
strata are about break-even. The representational strata are unaffected: CMS needs 0.1–0.6 s there.

**(iii) My own separation: a same-solver handover ratio, in which the fixed cost cancels.**
- `probes.Pse.cms_x` is the same CMS binary with the same X1f flags, run on the Pse-recovered XORs (as native x lines)
  plus the residual.
- I divide its CPU by X1f's CPU on the original file. Process start, parse and pipeline are common to both runs.
- The CIs are stratified bootstraps by (ρ, V) cell, 2,000 resamples (`extra3.out`). The instance-level fractions are
  in `extra4.out`.

| stratum | n | CMSx/X1f, ratio of means [95% CI] | median per-instance ratio | share of instances where handover saves more than Pseg costs | report's class |
|---|---|---|---|---|---|
| split g = 16, 1e4–1e5 (negative control) | 47 | 0.997 [0.981, 1.013] | 0.99 | 0.09 (noise level) | engineering ✔ |
| intact g = 0, 1e4–1e5 | 51 | 0.993 [0.975, 1.010] | 1.00 | – | engineering ✔ |
| shorten g = 2, 1e4–1e5 | 43 | 1.039 [1.001, 1.074] | 1.08 | – | engineering ✔ |
| mixed g = 4, 1e4–1e5 | 49 | 1.089 [1.060, 1.114] | 1.11 | – | engineering ✔ |
| shorten g = 4, 1e4–1e5 | 46 | 0.914 [0.78, 1.06] | 1.09 | – | engineering ✔ (CI includes 1; tail-driven) |
| shorten g = 4, ≥ 1e5 | 22 | 0.705 [0.42, 1.10] | 1.09 | – | engineering ✔ (CI includes 1; tail-driven) |
| mixed g = 8, 1e4–1e5 | 52 | 0.845 [0.69, 1.02] | 1.04 | – | not classified (CI includes 1) |
| shorten g = 8, 1e3–1e4 | 65 | **0.823 [0.75, 0.90]** | 1.00 | 0.42 | not classified ✘ |
| mixed g = 16, 1e3–1e4 | 54 | **0.830 [0.74, 0.92]** | 0.98 | 0.44 | not classified ✘ |
| shorten g = 16, 1e3–1e4 | 41 | **0.742 [0.67, 0.82]** | 0.86 | 0.85 | not classified ✘ |
| shorten g = 8, 1e4–1e5 | 38 | **0.197 [0.10, 0.49]** | 0.85 | 0.58 | representational ✔ |
| shorten g = 8, ≥ 1e5 | 15 | 0.25 (point estimate only) | – | 0.53 | representational ✔ |
| mixed g = 16, 1e4–1e5 | 42 | **0.222 [0.14, 0.46]** | 0.81 | 0.60 | representational ✔ |
| mixed g = 16, ≥ 1e5 | 14 | **0.074 [0.03, 0.56]** | 0.45 | 0.79 | representational ✔ |
| shorten g = 16, 1e4–1e5 | 42 | **0.090 [0.07, 0.12]** | 0.14 | 0.95 | representational ✔ |

**Floor sensitivity of the report's diagnostic.** I reran it at 0.025, 0.033 and 0.045 s, clipped at 1e-4.
- In the five strata it is robust: 0.008–0.026 at every floor.
- In the 0-conflict strata it swings from about 0.2 to more than 20. That is the report's point: the diagnostic is
  uninformative there.
- The three intermediate strata whose CI excludes 1 give 0.10–0.36 at every floor.

**My conclusion on attack point 1.**
1. Where X1 already needs 0 conflicts, the handover ratio is 1.00 ± 0.02 to 1.09. The CPU advantage there is not
   representational. **The report is right.**
2. **Shorten g = 16 at 1e4–1e5 is uniformly representational:** median per-instance ratio 0.14, and 95% of instances
   save more than Pseg costs.
3. **The other four "representational" strata are heterogeneous.** The ratios of means are 0.07–0.25, but the
   per-instance medians are 0.45–0.85. Only 53–79% of instances save more than Pseg costs. The large mean effect
   comes from a subset of instances on which CMS loses its XOR reasoning.
4. **Three strata outside the report's list have a modest but statistically clear saving:** shorten g = 8 and g = 16
   at 1e3–1e4, and mixed g = 16 at 1e3–1e4. Their CIs exclude 1, at 0.67–0.92, and 42–85% of instances save more than
   Pseg costs.
   - Shorten g = 4 and mixed g = 8 are not supported: their CIs include 1 and the effect is tail-driven.
5. **Better wording:** "The representational advantage grows with g and h. It is uniform at shorten g = 16,
   1e4–1e5. Elsewhere at g ≥ 8 it affects a subset of instances: a large saving in ratio of means at h ≥ 1e4, and a
   modest one at 1e3–1e4. It is absent where X1 needs 0 conflicts." The claim "limited to shorten g ≥ 8 and mixed
   g = 16 at h ≥ 1e4" holds as a statement about large ratio-of-means effects, but not as a boundary.
6. **The report's other diagnostic sentence is wrong in two ways.** It reads "0.10–0.91 in strata where CMS already
   needs 0 conflicts (split, shorten g ≤ 4)":
   - I cannot reproduce it. For split plus shorten g ≤ 4 at 0.025 s I get 0.096–0.596; the 0.91 probably comes from
     mixed g = 2 at ≥ 1e5 (0.893).
   - Shorten g = 4 at ≥ 1e5 does not need 0 conflicts (X1f median 16).

**Is "conflicts only" a clean separation?** Not entirely. CMS's preprocessing (probing, BVE, distillation, XOR
finding) does work that the conflict counter does not see. For example, the intact V = 60 instance has 0 conflicts
but takes 17 ms. The conflict tables therefore understate CMS's work where it reports 0. That does not change any
verdict.

### 2. Ps soundness argument. PASS

See row 2. There is no case where something unimplied is promoted. Implication follows from subsumption by clauses of
F itself. Dropping only the exact patterns is correct when duplicates or clauses of the other class are present:
- other-class clauses stay in the residual;
- duplicates of a dropped pattern are all dropped, and each is implied by the equation.

The exact > 0 rule (A1) is conservative and is not needed for soundness.

**Correction to my own row-2 label.** The hand case "class entirely by shorter clauses" does not actually reach
exact = 0: each class has one exact clause. I added genuine exact = 0 cases (`exact0.out`):
- `(a), (¬b), (¬a∨b)`: class 0 on (a, b) is covered only by the two units. As A1 requires, it is not promoted. Class 1
  (one exact clause plus a subsumed pattern) is promoted to a⊕b = 0. The model sets are equal.
- Two 3-variable variants behave the same way: OK, with no unwarranted promotion.

**Side note.** Clauses with a repeated literal, such as (a ∨ a ∨ b), are excluded from `present`. They therefore
never act as subsumers. This is conservative, and none occur in E003b.

### 3. The Pe one-pass rule and reconstruction. PASS

See row 2. A variable occurring twice in one clause is never eliminated (index duplicated in `occ`). The tautological
resolvent case reconstructs correctly: if A is false, then ¬l is in B and is true. The empty resolvent is handled: the
empty clause stays and the model set is empty.

There is one latent edge case, which does not occur in E003b. An empty resolvent `[]` passed to the CMS writer becomes
a bare "0" line. I did not test how CMS reads that.

### 4. The hardness claims. PASS, with a caveat on independence

- Bins and overlap counts are as described: every (mode, g) has at least 38 instances in 1e3–1e4 and in 1e4–1e5.
- **X2ref is not independent of X2.**
  - Spearman(X2ref, X2) = 0.993.
  - In 571 of 2,080 instances the conflict counts are identical, almost all at h < 1e4.
  - X2/X2ref at h ≥ 1e3 has p10 0.71, median 1.00, p90 1.41.
  - X2ref is a near-replicate of X2, not an independent hardness measure. The ledger's phrase "an independent CDCL
    reference" overstates.
- **Does it matter?** I checked for selection effects:
  - median X2/X2ref by bin is 1.00, 1.00, 1.00, 1.007 and 0.92, so there is only mild regression in the top bin;
  - binning by X2 (seed 0) instead leaves Q4 unchanged at 0.601;
  - X1/X2ref at shorten g = 16 gives 0.86 and 1.01, against the reported 0.86 and 1.07.
  - The verdicts are robust.
- **Q4 wording.** The pooled Spearman is not computed "within" bins. Per bin, the 1e3–1e4 value is 0.32 [0.20, 0.43]:
  its CI dips below the 0.3 bar. The effect is strong at h ≥ 1e4, at 0.71–0.78. The partial Spearman controlling for
  h is 0.597. Q4 is a HIT as preregistered, because the criterion is pooled.

### 5. The Q7 interpretation (CMS repairs split by itself). PASS on mechanism; PARTIAL on wording

What the data show directly:
- Psx needs 0 conflicts on all 472 mixed instances at h ≥ 1e3, at every g.
- Ps refutes 0 mixed instances.
- **"0 conflicts on every hard split instance" is false.** For split g = 16 at h ≥ 1e4, 7 of 77 instances need more
  than 0 conflicts with X1: 32, 32, 64, 2,058, 7,337, 7,520 and 15,029. Over split g ≥ 2 at h ≥ 1e4, 19 instances
  are non-zero, with a maximum of 23,325. Medians are 0 and, at ≥ 1e5, every instance needs ≤ 64 conflicts. "Almost
  always" is accurate; "every" is not. For reference, intact g = 0 at h ≥ 1e4 is also non-zero on 4 of 73.
- **Flag confound.** Psx runs with the X1f flags (Gauss forced), and the report contrasts it with X1 defaults.
  - At g = 16, X1f on the original file is no better: medians 1,578 / 2,838 / 11,125 across the three bins, against
    X1's 2,457 / 3,678 / 11,125.
  - So handing over the XORs matters at g = 16, and the composition claim stands there.
  - But for Q7's actual scope (g ≤ 8), X1f on the original already reaches medians of 0–124 conflicts. Much of Q7's
    "HIT" relative to X2 would come from the Gauss flags alone. Q7 compared Psx against X2, not against X1f, so it is
    still a HIT as worded, but the contrast is weak.
- The "Q6 HIT (… 0 vs 0 above)" is a degenerate ratio: the medians are 0 at both g levels. It is consistent with
  "within 3×", but it adds no information beyond 1e3–1e4 (2.0×).

**Mechanism test (my own runs).** I sampled 8 instances per check from the raw seeds, regenerated each, and confirmed
it matches its record. I then ran CMS 5.18.1 with variable elimination off (`--varelim 0`, a flag taken from
`cryptominisat5 --help`), and separately with `--occsimp 0`. Outputs are in `cms_mech_split.out` and
`cms_mech_mixed.out`.

| set | default | `--varelim 0` | `--occsimp 0` |
|---|---|---|---|
| split g = 16, h ≥ 1e4, X1 recorded 0 conflicts (8 instances) | 0 conflicts on all 8 (rerun matches the record) | 7,547 – 2,285,892 conflicts on 8/8 (up to 17.4 s) | 1,797 – 42,459 on 8/8 |
| mixed g = 16, h ≥ 1e4, Psx input = Ps equations + residual, X1f flags (8 instances) | 0 on 8/8 (matches the record) | 3,184 – 139,760 on 8/8 | 3,184 – 90,133 on 8/8 |

In all 8 mixed instances, the Ps residual still contains every split group: 8 of 8 hidden, 16 auxiliary clauses, and
no equation on their variable sets.

**Negative controls for the varelim test** (`cms_control.out`). These check that `--varelim 0` does not break CMS's
XOR route in general:

| control | default | `--varelim 0` |
|---|---|---|
| (a) intact g = 0 at h ≥ 1e4, X1 on the original CNF (8 instances) | 0 conflicts on 8/8 | 0 on 8/8 (CPU 0.015–0.016 s) |
| (b) shorten g = 16 at h ≥ 1e4, Pse handover file (x lines + residual, no auxiliary variables), X1f (8 instances) | 0 on 8/8 | 0 on 8/8 |

Turning BVE off leaves CMS's XOR finding and Gauss intact where no auxiliary variable must be eliminated. The blow-up
is specific to the split groups, so the test discriminates.

**Conclusion: D5 and Q7 PASS on mechanism.**
- CMS's 0-conflict repair of split groups depends on its bounded variable elimination. With elimination off, the
  same files need thousands to millions of conflicts.
- Psx's input really does still contain the hidden split groups.
- So "subsumption repair (probe) + elimination repair (CMS) compose" is supported at g = 16. The flag confound and the
  "every" wording above remain as caveats.

**Handover replication** (`cms_handover.out`; 8 instances, 3 repetitions each).
- X1f on the original file against X1f on the Pse structure handed over: today's ratios match the recorded ones
  (for example 0.14/0.018 today against 0.233/0.031 recorded).
- Today's absolute CPU is about half the recorded values, which confirms the session dependence noted in attack
  point 1.

### 6. Wording. PARTIAL

- **"Across the grid the guard costs 0.05–0.08× of CryptoMiniSat in CPU"** (summary paragraph). The table and the
  packet say 0.007–0.083. The summary drops exactly the low, representational end. It should read 0.007–0.083
  (0.046–0.083 outside the five representational strata).
- **"CryptoMiniSat repairs these by itself, with 0 conflicts on every hard split instance."** False as worded; see
  attack point 5.
- **"Most of that is CryptoMiniSat's fixed per-call cost (process start, parse, preprocessing pipeline)"**, and the
  ledger's "33 ms fixed per-call cost". Process start plus parse is about 2.5 ms. The rest, about 85–90%, is CMS
  preprocessing. It is near-constant on this grid, but it is not exec. Its absolute size differs between sessions:
  17 ms today against 33 ms in the run.
- **"The representational advantage is confined to shorten g ≥ 8 and mixed g = 16 at hardness ≥ 1e4."** These are
  the large effects in ratio of means. But in 4 of those 5 strata the effect is carried by 53–79% of instances
  (per-instance medians 0.45–0.85). Three more strata (shorten g = 8 and g = 16, and mixed g = 16, all at 1e3–1e4)
  have a modest saving whose CI excludes 1 (attack point 1).
- **"No break-even: the refuting guard is cheapest in every bin, including h < 1e2."** This holds only under the
  preregistered in-process accounting of the probe. If both sides are charged a fresh process, the 0-conflict
  strata are about break-even (0.7–1.2×).
- **"…leaves the ratio at 0.10–0.91 in strata where CMS already needs 0 conflicts (split, shorten g ≤ 4)"**: not
  reproducible (I get 0.096–0.596), and shorten g = 4 at ≥ 1e5 does not need 0 conflicts.
- **"Effects of g are reported within hardness bins" and D3 "within hardness bins ≥ 1e3".** The Q4 Spearman is
  pooled across bins and across V.
- **"Split groups do not affect X1" (D3).** Pooled, yes (0.027). But in ≥ 1e5 the Spearman is 0.127 with a CI
  excluding 0, and in 1e3–1e4 g = 16 needs 2.0× the conflicts of g = 0. "Barely" would be accurate.
- **Ledger: "hardness measured by an independent CDCL reference".** It is the same solver at a different seed, with
  rank correlation 0.993.
- **Base instance "⌊ρ·|E|⌋ edge swaps".** The code uses round; the two differ at V = 60, ρ = 0.05.
- **Q2's "14/30".** It counts the shared g = 0 series three times, so it is 14 of 26 distinct series. This does not
  change the MISS.
- **Q9.** The oracle is a per-instance minimum over 4 noisy ms-scale timings of near-identical refutations. Pseg
  "wins" 793 instances against E0g, Psg and Peg, although Pse does strictly more work, so the oracle is biased low.
  The MISS at 1.257 against 1.25 is therefore conservative and fine as scored.
- **The prediction scores are correct as scored: 6/9.** Q1, Q3, Q4, Q5, Q6 and Q7 are HITs; Q2, Q8 and Q9 are
  MISSes.
  - Q5's numbers hold: 640/640 refuted, and median ratios 0.010–0.074 over 8 strata.
  - Q8 holds: the ·x arms are at 0.89–1.27, and some are below 1, so the MISS is right.
  - The Q6 and Q7 qualifications are above.

## Premises

- **"CMS 5.18.1 parses native x lines correctly."** PASS. I ran 6 toy cases × 2 configurations with my own writer,
  covering rhs 0 and rhs 1, forced UNSAT and SAT, and pure-x systems. All 12 gave the expected status
  (`cms_premise.out`).
- **"X2ref is a fair, independent hardness measure."** Fair: yes. Independent: no (attack point 4). The results are
  insensitive to this.
- **"Arms composed offline equal what a real pipeline would cost."** Under-justified, in two ways.
  1. The probe is never charged a process start or interpreter cost, while CMS is: about 11–19 ms against CMS's
     2.5 ms floor.
  2. Absolute timings shift about 1.7–2× between sessions. Within-session ratios are stable.

  Neither changes a sign in the representational strata. Item 1 removes the probe's advantage in the 0-conflict
  strata under symmetric accounting.

## Scorecard

| item | verdict |
|---|---|
| Row 1: tests | PASS (48 passed) |
| Row 2: Ps and Pe sound | PASS (my brute force: 0 failures in 4,000 Ps, 8,000 Pe and 8,000 Pse instances, plus 22 adversarial hand cases and 3 exact = 0 cases; both planted bugs caught) |
| Row 3: instances UNSAT; hidden groups imply their XOR | PASS (360/360 odd-parity instances UNSAT at small V; 5,040/5,040 local groups; 60 regenerated E003b instances match and are proved UNSAT by local implication) |
| Row 4: analysis replay | PASS for `summary.json` (byte-identical). PARTIAL for the report: the CIs, the fixed-cost statistics, the diagnostic and the "14/30" come from uncommitted code; I recomputed them, and all but the "0.10–0.91" range agree |
| Row 5: provenance | PASS (ff5a9dd, clean; A1 precedes the data; no code change since the pilot) |
| Attack point 1: fixed cost | PARTIAL: direction right (handover ratio 1.00 where X1 needs 0 conflicts); the cost is mislabelled (exec ≈ 2.5 ms, the rest preprocessing); the five-stratum boundary is a ratio-of-means effect carried by a subset of instances, and 3 more strata show a modest saving with CI excluding 1; "no break-even" depends on the in-process accounting |
| Attack point 2: Ps | PASS |
| Attack point 3: Pe | PASS |
| Attack point 4: hardness | PASS with a caveat (X2ref is not independent; the results are insensitive to it) |
| Attack point 5: Q7 / composition | PASS on mechanism (varelim-off test, with negative controls that stay at 0); PARTIAL on wording ("every hard split instance" is false; Q7's contrast at g ≤ 8 is weak because the X1f flags alone do most of it) |
| Attack point 6: wording | PARTIAL (corrections listed above) |
| Prediction score 6/9 | PASS |

## Overall verdict: established with caveats

**Established** (my own code and runs reproduce these):
- **D1:** 0 wrong answers; all certificates valid; Ps and Pe sound.
- **D2:** numbers exact.
- **D3:** the Q4 Spearman exact.
- **D4:** the Pseg cost, and the five strata with large ratio-of-means representational effects, are confirmed by an
  independent same-solver handover ratio (0.07–0.25).
- **D5:** composition. The mechanism is now confirmed by elimination-off runs with negative controls.
- **D6:** guard and oracle numbers exact.

**Caveats, which should be recorded with the result:**

1. **CMS's per-call cost is mislabelled.** Exec plus parse is about 2.5 ms. About 85–90% of the roughly 30 ms is
   CMS's default preprocessing.
   - It is near-constant on this grid, but it would scale with formula size.
   - Absolute CPU shifts about 1.7–2× between sessions, while within-session ratios are stable.
   - The probe is not charged an interpreter start (about 11–19 ms). Under symmetric fresh-process accounting, the
     0-conflict strata are about break-even (0.7–1.2×), so "no break-even difficulty" holds only under the
     preregistered in-process accounting.
   - The direction of the conclusion holds. In the 0-conflict strata the advantage is not representational: the
     same-solver handover ratio there is 1.00 ± 0.02 to 1.09.
2. **The representational boundary is a ratio-of-means effect, not a clean partition.**
   - Shorten g = 16 at 1e4–1e5 is uniformly representational: per-instance median 0.14, and 95% of instances save
     more than Pseg costs.
   - In the other four listed strata the large mean effect is carried by 53–79% of instances (medians 0.45–0.85).
   - Three unlisted strata (shorten g = 8 and g = 16, and mixed g = 16, all at 1e3–1e4) have a modest saving of
     0.74–0.83 with CI excluding 1.
   - At shorten g = 4 and mixed g = 8 the CIs include 1.
   - The report's diagnostic sentence ("0.10–0.91 … where CMS already needs 0 conflicts") is not reproducible, and is
     wrong for shorten g = 4 at ≥ 1e5.
3. **"0 conflicts on every hard split instance" is false.** At split g = 16, h ≥ 1e4, 7 of 77 instances are non-zero
   (up to 15,029). The medians are 0, and ≥ 1e5 needs at most 64.
4. **Q4/D3 are pooled across bins and V, not computed "within" bins.** The 1e3–1e4 bin alone gives 0.32
   [0.20, 0.43]. "Split does not affect X1" should read "barely": ≥ 1e5 gives 0.127 [0.05, 0.23], and 1e3–1e4 g = 16
   needs 2.0× the conflicts of g = 0.
5. **X2ref is a near-replicate of X2,** not an independent measure: rank correlation 0.993, and 571 instances
   identical. Re-binning by X2 changes nothing.
6. **The summary paragraph's "0.05–0.08×" should be 0.007–0.083.**
7. **Q7's HIT at g ≤ 8 is mostly obtainable from the X1f flags alone** (X1f median 0–124 conflicts on the original).
   The composition claim rests on g = 16, where X1f does not help.
8. **Several reported statistics come from uncommitted post hoc code:** the Q4 CIs, the 0.033 s statistics, the
   diagnostic and the 14/30 count. The script that produced them should be committed, or the numbers marked as
   recomputed by this review.
9. **Minor:** the code uses `round`, not ⌊⌋, for the number of swaps (V = 60, ρ = 0.05: 5 rather than 4). "14/30" is
   14 of 26 distinct series. "About 9,200 ops" does not match the maximum total probe and Gauss ops (13,954).

None of these changes a preregistered verdict or the 6/9 score. Caveats 1, 2, 3 and 6 change the prose of the report
and the ledger row.
