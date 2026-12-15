# REVIEW_003: independent review of E003 (partial structural translation under controlled corruption)

- **Reviewer:** a fresh agent that shares no context with the author. It read the packet, the report, the
  preregistration with amendments A1 and A2, the registry entry, the source and the raw data.
- **Date:** 2026-12-14.
- **Scope:** `research/reviews/REVIEW_PACKET_003.md`, claims C1–C7.
- **Constraints kept:**
  - No network access, and no existing file modified.
  - No commit, checkout, stash or reset.
  - Scratch files are only under `scratch/review_003/`. This file is the only file written outside scratch.
  - At most two heavy processes ran at once. Nothing came near the limits:
    - the analyse replay took 101 s and peaked at 132 MB RSS;
    - the V = 14 brute force took 58 s.
  - Nothing was killed.

**Overall verdict: ESTABLISHED WITH CAVEATS.** Every number in C1–C7 that I recomputed replicates. Some
sentences claim more than the data show, or the wrong mechanism, and must be corrected; see the caveats at the end.
None of the corrections changes a preregistered verdict or the score.

## Scratch artefacts

All under `scratch/review_003/`:

| file | what it is |
|---|---|
| `replay/` | a copy of the raw data and the replayed `summary.json` |
| `indep_analysis.py` and `indep_out.txt` | my own analysis; it imports nothing from the repo and has its own CART tree |
| `g1_detail.py` | per-V detail of the g = 1 effect |
| `learned_drill.py` | where the learned selector loses |
| `r4_grid.py` | reconstruction of the R4 freezing rule |
| `check_correct.py`, `check_V10.txt`, `check_V14.txt`, `check_constructed.txt` | brute-force correctness checks |
| `neg_control.py` | negative control for my brute-force checker |

---

## Dependency chain

### Row 1: tests. **PASS**

```
$ .venv/bin/python -m pytest -q -p no:cacheprovider
42 passed in 1.84s
```

Gaps that the review closed itself, under row 2:

- The equivalence corpus in `tests/test_partial_xor.py` uses the E001 generator `generate_tseitin`, both intact and
  broken. It does not use the E003 generator `generate_tseitin_corrupt`, so it has no xswap and no multi-group
  corruption.
- The tests do not brute-force R3c or R3b answers.

### Row 2: `xor_partial.py` promotes only complete parity classes. **PASS**

**Code reading.** Clauses are keyed by their sorted variable set; clauses with a repeated variable or a tautology go
to the residual. Within a key, the clauses are deduplicated and split by parity class. Outside the planted-bug flag,
a class is promoted only if it holds exactly `2^(d-1)` distinct clauses, which is the whole class. If both classes
are complete, two contradictory equations result, which is correct. Nothing else is promoted.

**My own brute force** (`check_correct.py`, numpy enumeration of all 2^n assignments; no repo test helpers):

- **Real E003 test instances.** I regenerated them from their seeds,
  `instance_seed("axiom-u0.1.0", "e003-test", family, parity, V*1000+level, i)`:
  - V = 10 (n = 15): 456/456 have model sets equal, and the brute-force truth equals the recorded truth on 456/456.
  - V = 14 (n = 21): 408/408 have model sets equal, and the truth matches on 408/408.
  - The recomputed residual and equation counts match the recorded `stats` on 864/864.
- **400 constructed instances**, at V ∈ {6, 8, 10} and n ≤ 15. They were built to hit R3c's enumeration-UNSAT path:
  - even-charge plus a random remainder;
  - corrupted instances plus random 2-clauses;
  - random 3-SAT.
  - Results: model sets equal on 400/400 (241 SAT, 159 UNSAT).
- **Negative control for my checker.** With `_bug_promote_near_complete=True`, it detects a model-set mismatch on
  **309/336** corrupted V = 10 test instances.

### Row 3: analyse replay. **PARTIAL** (every ops number identical; 24 CPU values in the learned stage differ by about 1e-4 relative)

```
$ cp results/E003/raw_*.jsonl scratch/review_003/replay/
$ .venv/bin/python experiments/e003_partial_translation.py analyse --config configs/e003.json --out scratch/review_003/replay
"wins": [flip|odd|1:R3c, flip|odd|1:R3b, flip|odd|1:R4, remainder|odd|{V,V/2,V/4,V/8}:R3b/R4,
         remainder|odd|{V/2,V/4,V/8}:R3c, xswap|odd|1:R3c, xswap|odd|1:R3b, xswap|odd|1:R4], learned_P8 false, learned_log_P8 false
EXIT 0      101.57 real, 131956736 maximum resident set size
$ cmp results/E003/summary.json scratch/review_003/replay/summary.json
differ: char 930617, line 70684
```

- **Where the copies differ.** A structural diff finds differences only under `learned/ns/*` and
  `learned_log_target/ns/*`. Example: `learned/ns/L/S` is 5.68587 committed and 5.68547 replayed.
- **Why.** `learned_stage` adds `led.ns["recognise"]` for the tree prediction (lines 364–369). That is
  `time.process_time_ns()` measured during `analyse` itself (`axiom/costs.py:41`). The CPU figures of the learned
  stage therefore cannot reproduce byte-for-byte.
- **Effect.** It is harmless to the conclusions. Every ops and ops-ex-parse value, every stratum, every cell and the
  win list are identical.
- **Request.** The packet should not promise "identical".

### Row 4: meta files. **PASS**

- Both `meta_test.json` and `meta_train.json` record commit `b2dbb8b4347…`, `dirty: false` and start time
  2026-12-14T18:50:48.
- The config embedded in meta equals the current `configs/e003.json`: `True`.
- There is a gap: the meta `cms` field holds a banner line, not a version. A local `cryptominisat5 --version` prints
  `c CryptoMiniSat version 5.18.1`, which is consistent with the report.

### Row 5: A2 precedes the confirmatory data. **PASS**

- Commit b2dbb8b is dated 18:50:40. It contains:
  - A2 in the registry and the preregistration;
  - the residual-fraction fix;
  - the raw-cost learned target;
  - thresholds (18, 0.6) in both configs.
- Both meta files record that commit, and measurement started at 18:50:48.
- `git diff --stat b2dbb8b HEAD` touches no code or config. It changes only reports, registry text, the handoff,
  results and the ledger.

---

## Attack points

### A1: composition arithmetic. **PASS**

- `arms()` sets R1, R2 and R3c to `cost(route) + R0` exactly when the route did not answer, or its self-check failed.
- In the data, every R3c refusal (1,287) carries nonzero `parse`, `encode` and `decompose` ops. The refusal cost
  ranges from 1,191 to 6,994 ops. **So the decomposition cost is charged when R3c refuses.**
- `total_ops == sum(stage ops)` holds for every route record.
- Parse cost is equal across routes on 3,552/3,552 instances.
- There are no refusals with interface ≤ 20, and no answers with interface > 20.
- The fallback charges parse and encode twice, once in the refusal and once in R0. This is conservative against the
  partial routes, and it is why R1 comes out at 1.01× rather than 1.00×.
- R4's R0 branch adds R3b's measured `decompose`. There is no double count.
- My independent recomposition reproduces the pooled ratios:

```
ops pooled R4/R0 0.0367 R3b/R0 0.0590 R3c/R0 0.3714 R1/R0 0.7461
ns  pooled R4/R0 0.0265 R3b/R0 0.0465 R3c/R0 0.3349 R1/R0 0.7232
without hard strata: n=2880 R4/R0 1.667
```

The report gives 0.037, 0.059, 0.37 and 0.75, then 0.027, 0.047, 0.33 and 0.72, then 1.67, all as reported.

**Wording.** The report's oracle (0.886 on the non-hard strata; 0.020 ops and 0.014 CPU pooled, which I
reproduce: 0.886, 0.0202, 0.0138) gets recognition *and decomposition* free. With every stage charged, my oracle is
**0.940** on the non-hard strata. "Even the oracle saves only 11%" should say that the oracle is not charged for
decomposition.

### A2: R4 thresholds. **PASS** (one minor misstatement)

`r4_grid.py` is my own re-implementation of the A2 rule on the pilot raw data (train + test, 880 records), over the
grid iface ∈ {0, 2, …, 20} × frac ∈ {0, 0.05, …, 1}:

```
pilot top grid points: (0.02858, 18, 0.6), (0.02877, 20, 0.6), (0.02898, 18, 0.65), ...
pilot argmin: (18, 0.6)   exact ties at the minimum: [(18, 0.6)]
TEST: R4/R0 at frozen (18,0.6): 0.03667; test-optimal grid point: (20, 0.5) 0.03208
seed overlap pilot-test/pilot-train vs e003-test/e003-train: 0 for all 6 pairs
```

- The frozen point is the unique pilot argmin, and the frozen value 0.029 equals the A2 text.
- The test set prefers another point, which is evidence against tuning on test.
- No pilot seed equals a test seed.
- The pilot records lack `stats["clauses"]`, which confirms the bug described in A2. With the old formula, R4 on test
  would have been 0.407.
- **Misstatement in A2:** "the four nearest grid points are within 2%". In fact they are:
  - (20, 0.6): +0.7%
  - (18, 0.65): +1.4%
  - (18, 0.55): +2.2%
  - (16, 0.6): +2.5%
- The registry's pilot facts say "320 train"; `results/E003_pilot/raw_train.jsonl` has **288** lines.

### A3: learned stage. **PASS on mechanics; FAIL on the report's explanation of why it lost**

**Mechanics are correct:**

- The train rows sit only at train levels (`True`).
- The held-out set is the test levels that are not train levels at the same V (n = 1,824).
- Static is chosen on train only. The train means are R0 283,507, R1 170,883, R3c 69,482 and R3b 11,766, so static
  is R3b.
- Features are charged: `feat_ops` plus the tree walk.

**My own CART** (same hyperparameters, raw-ops target, independent code) reproduces the selector exactly:

```
own learned choices: {'R3b': 408, 'R3c': 600, 'R1': 84, 'R0': 732}    (report: identical)
own learned/static(R3b) 5.01, free features 4.97, learned/R0 0.470, static/R0 0.094
```

So static "always R3b" really is about 5× cheaper than the learned choices on held-out levels, and C5's numbers
stand. P8 is a MISS as preregistered.

**The mechanism in the report is not what the data show.** I split the learned-minus-static excess by stratum:

```
remainder ('odd','V/4')  choices {'R3b': 12, 'R3c': 84}   excess ops vs R3b: +1.09e8
remainder ('odd','V')    choices {'R3b': 96}              excess 0
every other stratum: excess NEGATIVE (learned cheaper than static)
held-out excluding remainder-odd: n=1632 learned/static 0.482
```

- Essentially the whole 5× loss comes from **one held-out level**: remainder-odd at r = ⌈V/4⌉, V ≥ 14.
- There the trees choose R3c, but the interface exceeds 20 variables, so R3c refuses and falls back to R0. R0 is
  often censored at 5e6 ops.
- This is one systematic interpolation error. The training levels V/8 (where R3c is cheap) and V/2 (where it refuses)
  bracket V/4, and the features exclude the interface size by design.
- It is not the diffuse "fit noise in the heavy tail" that Interpretation 4 describes. "Its decisions are poor" is
  also overgeneral.
- The 0.48 figure is a **post-hoc subset** and is diagnosis only. It is not evidence that learning works, and it
  does not rescue P8.

**Deviation not reported:** preregistration §7 also promised a test "on larger V". It was not run (train and test
share the same V set), and the report does not say so.

### A4: is the g = 1 effect driven by censored R0 runs? **PARTIAL: the sign is robust, the size is a tail effect**

Recomputed with my own code. The bootstrap is stratified by V, 2,000 reps:

```
flip g=1  n 96 R3c refused 0 R0 censored 1
   ops R3c/R0 (0.01643, 0.00955, 0.04006)  xparse (0.01131, 0.0066, 0.0279)  ns (0.00775, 0.0045, 0.01942)
   censored R0 EXCLUDED (n=95): ops (0.02027, 0.01161, 0.04889)
   R0 capped at 1e6: 0.039 [0.026, 0.071]; at 3e5: 0.100 [0.072, 0.158]; at 1e5: 0.212 [0.166, 0.289]
   per-instance R3c/R0: median 0.910, frac<1 0.60;  top-5 R0 instances carry 0.73 of R0 sum; top-10 0.96
   drop top-1/3/5/10/20 R0 instances: 0.020 / 0.036 / 0.057 / 0.322 / 0.720
   geometric mean 0.362
xswap g=1 n 96 R3c refused 0 R0 censored 6
   ops (0.01032, 0.00694, 0.01924)  xparse (0.00712, ...)  ns (0.00537, 0.0036, 0.01014)
   censored R0 EXCLUDED (n=90): ops (0.03703, 0.01849, 0.15877)
   R0 capped at 1e6: 0.038; 3e5: 0.098; 1e5: 0.217 [0.166, 0.301]
   per-instance median 1.038, frac<1 0.47; top-10 carry 0.96
   drop top-1/3/5/10/20: 0.012 / 0.016 / 0.025 / 0.232 / 0.909
   geometric mean 0.388
```

The R0 cap is valid because R3c never refuses at g = 1 and costs at most 8,742 ops there.

**What this establishes:**

- The effect is significant (CI < 1) with censored runs excluded, and at every R0 budget down to 1e5.
- The ratio of means is carried by roughly 10 of 96 instances per family, mostly at V ≥ 30. On those, DPLL's cost
  explodes (up to 5e6 ops), while R3c's cost stays near-linear (median 1.7k to 8k ops).
- The **typical** instance gains nothing: the median ratio is 0.91 for flip and 1.04 for xswap.
- The magnitude 0.01–0.02 depends on the budget. It falls to about 0.2 at a 1e5 budget.
- Correct summary: R3c removes DPLL's heavy tail on these instances. It does not cut the cost of typical instances
  by 50–100×.

**Unreported deviation.** Preregistration §6 names the geometric mean as the secondary statistic. The report does
not give it. It is 0.36 for flip and 0.39 for xswap at g = 1.

Per-cell CIs (from `summary.json` cells, ops) also show that the g = 1 win is not significant at every V:

- flip V = 10: [0.69, 1.03]
- xswap V = 10: [0.91, 1.02]
- xswap V = 14: [0.78, 1.06]
- xswap V = 18: [0.44, 1.03]
- xswap V = 30: [0.02, 1.12]
- flip V = 26: [0.16, 1.04]
- flip V = 40: [0.004, 1.25]

"The break-even sits at g ≈ 2–4 at every V" is true of the point estimates only. At V = 10 there is no significant
advantage at any g.

### A5: correctness. **PASS** (with one unreported deviation)

- **No wrong answers.** My recount against the recorded truth:
  - R0 3,455 agree and 97 budget.
  - R1 192 agree; R2 480 agree; R3c 2,265 agree; R3b 3,552 agree.
  - X1, X1f and X2: 3,552 agree each.
  - DISAGREE: 0 everywhere.
- **Ground truth for UNSAT is doubly supported.** All 480 UNSAT instances have X2 = UNSAT *and* a route answer
  whose GF(2) certificate the verifier checked (`certified`).
- **Ground truth for SAT** comes from an exact model check: 3,065 from R0's model and 7 from R3c's model.
- **Can an R3c "UNSAT" come from the cap or a projection error?**
  - The cap raises `NotApplicable` (a refusal), never UNSAT.
  - The projection is exact. `rref` eliminates the inner columns first, and Gauss–Jordan leaves each inner pivot
    variable in exactly one row. So the rows with only interface bits are exactly the projection, and every other
    row can always be satisfied by its pivot.
  - Enumeration UNSAT is returned only after the backtracking over the interface is exhausted.
- **In E003 the enumeration-UNSAT path never fired.** All 327 R3c UNSAT answers (96 flip-odd g = 0 and 231
  remainder-odd) carry GF(2) certificates with `self_check: pass`.
- **Exercising that path myself:** across 158 constructed enumeration-UNSAT cases and the 864 regenerated test
  instances, the routes run now gave 0 answers that disagree with brute force.
- **Unreported deviation.** Preregistration §3 promised "one GF(2) certificate per branch, plus a check that the
  branches exhaust" for R3c. The code returns `"self_check": "enumeration"` with no certificate. This changes no E003
  result, because the path was unused, but the report should say so.

### A6: wording. **PARTIAL**

The numbers in the report match `summary.json`. I checked:

- every stratum ratio and CI in the main table;
- the pooled ratios, the censoring counts and the 65% share;
- the per-V crossover table, which matches my own recomputation;
- the CMS counts: X1 skipped Gauss on 9/12 at V = 26 and 4/12 at V = 40; X1f used a matrix on 24/24 with 0
  conflicts; X2's median at V = 40 is 8,406.5 conflicts; X2 has 0 conflicts on every corrupted flip, xswap and
  remainder-even instance;
- the learned stage, and P3, P9 and P10.

The prediction scores are correct:

- P6 is a HIT. X1's median conflicts are 0 against X2's 320 at g = 0, and both are 0 at g ≥ 1. Note that the edge
  "vanishes" because the instances become easy, not because Gauss stops helping.
- P10 is a HIT on point estimates (1.01–3.59). Two even strata have CIs below 1 (flip-even g = 4 and xswap-even
  g = 2), but the prediction did not require a CI.

Sentences that claim more than the data show, or misstate them:

1. **Inaccurate:** "pays off sharply" and "R3c costs about 0.01–0.02× plain DPLL". See A4. This is a ratio of
   arithmetic means carried by about 10 of 96 instances; the median instance ratio is about 1; the magnitude depends
   on the budget.
2. **Inaccurate:** Interpretation 4, and the learned-decision verdict "its decisions are poor" with the heavy-tail
   noise explanation. See A3. The loss is one systematic misrouting on remainder-odd r = V/4.
3. **Inaccurate:** "R3c wins there only at the smallest remainder". `summary.json` lists `remainder|odd|V/4:R3c`
   (0.72 [0.60, 0.81]) and `V/2:R3c` (0.996 [0.993, 0.998]) as preregistered-criterion wins. The prose is
   conservative and the table is not bolded, but the two disagree.
4. **Inaccurate:** "1,536 train instances". `raw_train.jsonl` and `summary.learned.n_train` both give **1,728**.
5. **Inaccurate:** "the break-even sits at g ≈ 2–4 at every V". This holds for point estimates only; see A4.
6. **Imprecise:** "even the oracle saves only 11%". The oracle is uncharged for recognition and decomposition; with
   them charged it is 0.940. See A1.
7. **Imprecise (packet only):** C6 says "X2 needs 0 conflicts on every corrupted instance". Remainder-odd instances
   need 3,600–7,200 conflicts. The report's table qualifies this correctly as "(SAT)".
8. **Inaccurate (registry):** "four nearest grid points within 2%" and "320 train pilot instances". See A2.

---

## Premises

**1. Ops as a fair unit across Python routes.**

- This is accepted as the project convention and not re-examined here.
- The CPU accounting agrees in sign everywhere I checked. It is in fact more favourable to R3c: 0.008 against 0.016.

**2. R0 without learning is a reasonable baseline.**

- This premise is **under-justified for any claim beyond "vs. weak search"**. The report says so itself: CMS X2 has
  0 conflicts on every g = 1 instance.
- A4 adds a sharper point. The g = 1 effect *is* DPLL's heavy tail on satisfiable instances, which is exactly what
  restarts and clause learning remove.

**3. Offline composition.**

- This is verified correct (A1). It is conservative because parse is charged twice.

**4. Ground truth.**

- This is stronger than stated: every UNSAT also has a verified GF(2) certificate.
- The R3c enumeration path is uncertified but unused (A5).

**5. Confound acknowledged by the author.**

- Corruption turns UNSAT into SAT, so "structure retained" and "instance hardness" are confounded.
- I agree this is the main limit on what H1-R3 has shown. E003b, a hardness-preserving corruption, is needed before
  any claim about composition in general.

---

## Summary table

| item | verdict |
|---|---|
| Row 1, tests | PASS |
| Row 2, partial recovery exact | PASS |
| Row 3, analyse replay | PARTIAL (ops identical; learned-stage CPU is re-measured at analysis time) |
| Row 4, meta clean | PASS |
| Row 5, A2 before data | PASS |
| A1, composition | PASS |
| A2, R4 thresholds | PASS (minor A2 text error) |
| A3, learned stage | PASS mechanics; FAIL on the stated mechanism |
| A4, censoring and g = 1 | PARTIAL: sign robust, magnitude is a tail effect |
| A5, correctness | PASS (unreported deviation: no R3c enumeration certificate) |
| A6, wording | PARTIAL (8 items) |

## Overall verdict: **ESTABLISHED WITH CAVEATS**

**C1 is established.** There are 0 wrong answers, and I confirmed it by brute force on 1,264 instances. The
promotion bug is caught. One caveat: R3c's enumeration-UNSAT certificate is not implemented, and that path never
fired in E003.

**C2 is established as a ratio of arithmetic means against DPLL without learning, with three caveats:**

- **(a)** The ratio is carried by about 10 of 96 instances per family. The median instance ratio is 0.91 for flip and
  1.04 for xswap, and the geometric mean (the preregistered secondary statistic, not reported) is 0.36 and 0.39.
- **(b)** The magnitude depends on the budget. It is about 0.2 at an R0 budget of 1e5. The CI stays below 1 under
  every cut I tried, censored runs excluded included.
- **(c)** The result is not significant in several single cells: V = 10 for both families, and xswap V ≤ 18.

**C3 and C4 are established as stated.** C4's oracle figure needs the qualifier "decomposition free".

**C5's numbers are established, and P8 is a MISS.** The report's explanation must be replaced. The loss is one
systematic misrouting, R3c on remainder-odd r = V/4, which refuses there and falls back to censored R0. On the
other held-out strata the selector was cheaper than static (0.48×). That figure is post hoc and diagnostic only.

**C6 is established** for the corrupted satisfiable instances. The packet's wording is too broad.

**C7 (5/10, and 3/8 before the pilot) is established.**

**Corrections the report needs:**

- the train count;
- the remainder R3c win list;
- "break-even at every V";
- the missing geometric mean;
- the "larger V" held-out test, which was not run.

