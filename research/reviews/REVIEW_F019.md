# Independent review of F019 rev 2 (vote-splitting among tied optima)

Reviewer: a fresh agent with no shared context. Reviewed on 2026-12-17. HEAD was `74d45e1` when the review started and `e21ecfc` when it finished; neither commit touches the F019 files, which are unchanged since `45acb84`.
Material: `research/reviews/PACKET_F019.md`, `research/preregistrations/F019.md`, `experiments/f019.py`, `experiments/f017.py`, `results/F019/*`, `research/experiment_reports/F019.md`, `research/foundations/H1/F017.md`, `research/reviews/REVIEW_F017.md`.
Scratch work: `scratch/review_f019/`, containing reruns, instrumented copies, the reviewer's own code and its outputs. No committed file was modified. Nothing was fetched from the network. Every job was small: under 100 MB, the longest about 3 minutes, and no more than 2 ran at once.

**Summary.** Every number replays exactly. The rerun is byte-identical, the pooled table matches, the Brier score is .1115, and the timestamp imprint equals the SHA-256 of the preregistration. The reviewer's own code, run on fresh instances, reproduces the sign and the size of Δcp in both domains. The statistics are sound: standard errors are clustered at the instance level and they are calibrated.

The main finding is about construction:
- In D2, the negative sign looks like a near-deterministic consequence of the model. All paths have equal length, so pairwise Jaccard overlap is a monotone function of pairwise noise covariance, and the noise is i.i.d.
  - The exact computation is negative in **219 of 219** instances with three optima.
  - The Monte Carlo estimate is negative in **668 of 668** non-flat instances, and none is above +3 Monte Carlo se.
  - Under the model, the registered falsifier (Δcp ≥ +.03) had almost no chance to fire in D2. V2's "not by construction" label is too generous.
- D1 is not forced: 6 of 127 non-flat instances are positive.
- The pooled magnitudes, including V3's miss by .0008, are mostly set by the share of "flat" instances. Most of those are flat by definition, because every instance with exactly two optima is flat.

---

## Dependency rows

| row | verdict | evidence |
|---|---|---|
| 1 preregistration and stamp | **PASS** | Both `digicert.tsr` and `sectigo.tsr` are status Granted, with time stamp `Dec 18 03:01:43 2026 GMT`. Their message imprint is `45fe3df9…501195`, which equals `sha256(research/preregistrations/F019.md)` both at HEAD and at `b20077c`. The registration commit is 22:01:43 and the stamp commit 22:01:48 (−05:00). Birth times: `results/F019/stdout` and `stderr` were created at 22:01:48, which is the launch time, and `run.json` at 22:02:17, both after the 22:01:43 stamp. The 29 s window is consistent with the reviewer's 37.9 s rerun on a loaded machine. The results commit `45acb84` is 22:02:51. *Limit, as in REVIEW_F017:* the run is deterministic with fixed seeds, so the files cannot exclude an earlier, unrecorded run with the counted seeds. The preregistration and code are unchanged since registration (`git diff b20077c HEAD` is empty for both). `openssl ts -verify -data research/preregistrations/F019.md -in <tsr> -CAfile /etc/ssl/cert.pem` returns `Verification: OK` for both tokens (offline, using the system CA bundle). |
| 2 `f019.py` hash | **PASS** | `09b5652c225c3a9cac329404d4d4596466b7397378a3e01aa9d77b701ad7064a`, as registered. |
| 3 `f017.py` hash | **PASS** | `5ea4283c0c8ee77896029ccdb3de6c807e9198e13d38df9c8d89648827f21820`, as registered. |
| 4 rerun | **PASS** | The script writes only to `argv[1]` (opened with mode `'x'`). Command: `.venv/bin/python -m experiments.f019 scratch/review_f019/run.json`, exit 0, 37.88 s, 19 MB RSS. `cmp` shows the output is identical to `results/F019/run.json`; both have SHA-256 `33554ffb8eb88804fc4f1df4b09ad543667380d37fa9429dc921d8ceba286d2f`. Two instrumented copies, which only add logging, also reproduce `run.json` byte for byte. |
| 5 pooled numbers and scoring | **PASS** | The reviewer's own pooling (`scratch/review_f019/pool.py`) gives D1 δ=1/10 Δcp −0.0292 (0.0145); D1 δ=1/2 −0.0246 (0.0151); D2 δ=1/10 −0.0452 (0.0088); D2 δ=1/2 −0.0326 (0.0081). Central-minus-uniform: −0.0029 (0.0101), −0.0035 (0.0107), −0.0134 (0.0055), −0.0142 (0.0050). The rates and outsider fractions match `pooled.txt` and the report table. Largest \|random − uniform\| is .0203 (D1, δ=1/10). Brier ((.05)² + (.25)² + (.5)² + (.2)² + (.45)²)/5 = .1115. V1, V2, V4 and V5 are hits and V3 is a miss, all as worded. |

## Attack points

### 1. By construction, again? **PARTIAL: not forced by the selector definitions, but near-forced by the model in D2**

- **Not a definitional artefact.** CAP never fired: `skipped_cap = 0` in every cell, and a code reading confirms that a truncated sub-list always pushes the root above CAP, so such an instance is skipped rather than kept with a truncated list. Centrality comparisons use exact `Fraction`s, so there are no float ties. Selector tie-breaks are uniform (see attack 3). If the noise were perfectly correlated across components, every path would move by the same amount and Δcp would be 0. So the sign comes from the i.i.d. noise model, not from how "central" and "peripheral" are defined.
- **D2 is near-forced by the model.** All lattice paths have 2k−2 edges. For two paths sharing i edges, Jaccard = i/(4k−4−i), and the covariance of their cost noise is σ²·i. Jaccard is therefore a strictly monotone transform of covariance. The preregistration's hedge ("the reading could be wrong for this overlap measure") has little room to bite in D2. It is not literally ruled out: centrality uses *mean* Jaccard, and Jaccard is convex in the number of shared edges, so mean Jaccard is not a monotone function of mean shared edges.
  - **Exact** (exact discrete distributions, evaluated in float64): all 219 instances with three optima have Δcp in [−.145, −.033] (attack 6).
  - **Monte Carlo** (`indep_d2.py`, seed 4242, 300 instances per cell, 4,000 draws per instance, tie-breaks averaged exactly): the estimated Δcp is negative in **668/668** non-flat instances at δ=1/10, and none is above +3 Monte Carlo se. The smallest estimate in size is .0144, which is only about 1.4 Monte Carlo se from 0, so individual estimates near 0 are not certain. At δ=1/2 it was negative in **688/688**.
  - Over pairs of members within an instance, centrality and survival rank concordantly in 2,364 pairs and discordantly in 19,271 (δ=1/10).
  - So under the model, D2's sign looks close to a theorem of DP-structured optimal sets plus i.i.d. noise. *This is the reviewer's unproved conjecture.* Opt is closed under crossover at shared nodes, so near-duplicates come in families, and correlated members split their wins. The experiment measures only the size of the effect, diluted by flat instances. The falsifier "Δcp ≥ +.03" had essentially no chance in D2.
- **D1 is not forced.** Survival depends only on usage vectors, but centrality is computed on (promise, test) pairs. In the reviewer's own D1 sample (`indep_d1.py`, seed 5151, 900 instances, 20,000 draws), 94 of 127 non-flat instances have Δcp < −.01, 27 have \|Δcp\| ≤ .01 and 6 have Δcp > +.01. The largest is +.146.
- **Consequence.** V2's "holds by construction? no" should read "near-forced in sign by the model; only the size is empirical". V5's "candidate cross-domain regularity" is two instances of one mechanism, as the preregistration's own §1 predicts. It is not independent evidence.

### 2. Standard errors: **PASS**

- `summarise` takes one value per tied instance (the mean over its 5 draws) and computes sd/√n across instances. This is clustered at the instance level, not over draws. The selector choice is made once per instance, so its randomness is inside the instance-level variance.
- The pooled formula √(Σ n_c² se_c²)/Σ n_c is correct for a weighted mean of independent cells.
- **Calibration check.** For the reviewer's 16 independent D2 cells (8 cells at each of 2 values of δ), z = (mine − script)/√(se_mine² + se_script²) lies between −1.89 and +1.75, with Σz² ≈ 15.0 on 16 degrees of freedom. If the script's se were too small, these z's would be inflated.
- **Caveat.** The two δ cells of a domain share instances, selector picks and the random stream. They are not independent replications. This matters for V5 (attack 5 and below), not for any single se.

### 3. Selector ties: **PASS**

- Ties in centrality are broken by `rng.choice`, uniformly among exact-equal values.
- `selectors()` runs before any perturbation of that instance is drawn, so the pick cannot depend on that instance's draws.
- Central and peripheral are drawn independently. On flat instances this gives a zero-mean contribution, which the instance data confirm: flat-instance Δcp is +.0007 (D1) and −.0016 (D2) at δ=1/10, while the reviewer's exact tie-averaged flat Δcp is 0.
- The tie-break cannot correlate with survival except through pseudo-random stream overlap, which is negligible.

### 4. D1 flatness: **PASS (the claim holds), with a reframing**

Per-instance data from an instrumented copy (byte-identical `run.json`):

| domain, δ | flat: n, Δcp (se) | non-flat: n, Δcp (se) |
|---|---|---|
| D1, 1/10 | 275, +.0007 (.0164) | 116, **−.1000 (.0284)** |
| D1, 1/2 | 275, −.0131 (.0170) | 116, −.0517 (.0313) |
| D2, 1/10 | 628, −.0016 (.0132) | 668, **−.0862 (.0114)** |
| D2, 1/2 | 628, +.0013 (.0121) | 668, −.0644 (.0106) |

- All of Δcp comes from non-flat instances. Most flatness is definitional: every instance with |Opt| = 2 is flat, because each member's mean overlap is the single shared pairwise overlap. These account for 220 of 275 flat instances in D1 and 543 of 628 in D2.
- The pooled thresholds −.03 in V2 and V3 are therefore partly a bet on the share of instances with exactly two optima, a property of tie geometry, not of the mechanism.
- **V3's miss** (−.0292 against −.03, a gap of .0008 with se .0145) carries no statistical meaning. The reviewer's independent D1 sample gives −.034 (se .004). The true value for this design sits near the bar.
- The miss stands as worded, and the report correctly scores it as a miss.
- **D1 variance confound (checked).** Tree cost-noise variance is proportional to Σᵢcᵢ², which unlike path length is not constant. Among the 116 non-flat D1 instances, the peripheral pick has the larger variance in 30, the smaller in 36, and an equal one in 50.
  - Δcp in the equal-variance subset: −.068 (se .040) on the committed data, and −.136 (se .0125, n = 33) in the reviewer's own sample.
  - So the D1 effect is not a variance artefact, although variance adds to it where the peripheral tree has the larger variance (−.207, n = 30).

### 5. Random-selector control V1: **PASS as scored, but uninformative**

- V1 holds in expectation by construction, as the preregistration says. It is also blind to the failures it might be expected to catch.
- **Negative control.** In a scratch copy, survival was judged with the *old* prices against the *new* optimum, which is a broken pipeline. All rates fell to about 0, and |random − uniform| = 0.0000 in all four pooled cells, so **V1 still passes**. Only V4's outsider rate (≈ 1.0) exposes the break.
- **Selector swap.** The committed data already show that V1 cannot catch a biased selector. Replacing "random" with central or peripheral would pass V1 in every cell: the largest |central − uniform| is .014 and the largest |peripheral − uniform| is .032, both below .04.
- V1 checks only that the random member is drawn from Opt.

### 6. Independent recomputation: **PASS**

The reviewer's own code is `scratch/review_f019/indep_d2.py`. It uses its own generator (numpy, seed 4242), its own depth-first path enumeration (70 and 252 paths, 40 and 60 edges), its own Jaccard and selectors, and integer-exact costs on the same 1001-point grid.

- **Exact values for |Opt| = 3**, at δ=1/10 only. The edges split into six membership regions. With a = |X∖(Y∪Z)| and the other regions named similarly, P(X is a minimiser) = Σ_t P(g − a = t)·P(e − b ≤ t)·P(d − c ≤ t). This is computed with exact discrete-uniform convolutions, with ties counted as survival and outsiders ignored; the reviewer's Monte Carlo shows outsiders at 0.0000 for δ=1/10.
  - Unit check on a 3×3 grid: exact (.35487, .29121, .35487) against 400,000-draw Monte Carlo (.35454, .29151, .35489). The middle (central) path survives least.
  - Over all 219 instances with three optima, the per-member Monte Carlo minus exact has median max-abs .0094 and maximum .0239, consistent with Monte Carlo se ≈ .0077 at 4,000 draws.
  - The exact Δcp averages −.087 and lies between −.145 and −.033.
- **Pooled D2, δ=1/10.** Mine: −.0396 (se .0013, 1,353 tied instances). Script: −.0452 (se .0088), z = 0.63. Mine, non-flat only: −.0801 (se .0014). Cell by cell, for example k5 W2: mine −.0558 (.0032) against the script's −.0618 (.0212); k6 W2: −.0546 (.0027) against −.0639 (.0169).
- **Pooled D2, δ=1/2.** Mine −.0345 (se .0012) against the script's −.0326 (.0081). The reviewer's outsider rates per cell (.027 to .225) match the script's (.028 to .232).
- **D1** (`indep_d1.py`, members from the repo's `d1_members`, whose `A(S)` REVIEW_F017 verified independently; survival from usage vectors computed by the reviewer): pooled −.0342 (se .0038) against the script's −.0292 (.0145).
  - Bellman spot-checks: 1,200, of which 1 showed an outsider at δ=1/10.
  - So in D1 an outsider at δ=1/10 is possible, though rare.

### 7. The identity claim (§1): **PASS on substance; "exactly" is mis-stated for F017's selector**

`scratch/review_f019/f017_identity.py` replays F017's random stream with the same calls in the same order, and adds measurements that consume no random numbers. Every chosen tree was asserted to be in Opt.

- It reproduces F017's `tree_stay` = 6,498/10,000 exactly, and P(some old optimum stays optimal) = 8,978/10,000 = .8978. This matches the like-for-like .898.
- **Exact sample identity.** gap = (8,978 − 6,498)/10,000 = .2480 = P(some old optimum survives and the chosen tree does not) = 2,480/10,000. On instances with a unique optimum the gap is 0 in all 5,230 trials. This identity is forced by set inclusion, since the chosen tree is in Opt. **Its sign is forced; only its size is empirical, and the size is fixed by the tie rate and by how ties break.**
- **But** F017 breaks ties uniformly *at each node* (`one_tree`), not uniformly over Opt; REVIEW_F017 §3 says so. Its survival probability is therefore Σ_x π(x)·1[x ∈ Opt′], where π(x) = Π 1/|A*(S)| over the nodes of x. It is not |Opt∩Opt′|/|Opt|.
  - On F017's stream: uniform over Opt gives .6503 (gap .2475); π-weighted gives .6534 (gap .2444); observed .6498 (gap .2480).
  - The conclusion is unchanged. The sentence "a uniformly tie-broken member stays optimal with probability exactly |Opt ∩ Opt′|/|Opt|" is true, but it does not describe F017's selector.
- A note on the wording "positive whenever a tie is broken". Read as "whenever the perturbation separates the tied members", it is true. But in D1, members with identical usage vectors are never separated by price noise. In the reviewer's D1 sample, **32 of 400** tied instances have a single usage vector shared by all their optima, so the gap is identically 0 on them even though |Opt| ≥ 2. A further 67 have some duplicate usage vectors. `residual_tie` = 309 of 1,955 trials at δ=1/10.

## Forecast-level remarks

- **V4.** The first half (outsiders < .02 at δ=1/10) is close to forced. Integer prices put a non-tied competitor at least 1 above the optimum in D2 and at least 1/6 above in D1. A δ=1/10 change moves a path by at most 0.8 to 1.0, and a tree by at most δ·10/3 = 1/3. The report's "Small changes never let a non-tied competitor win" is too strong: 0 were observed in the counted run, but the reviewer saw 1 in 1,200 in D1.
- **V5.** The four cells are two independent sign comparisons, not four: each domain's δ cells share instances and selector picks. D1 at δ=1/2 is only 1.6 se from 0. Given attack 1, the sign agreement is expected from the shared mechanism.
- **Attribution (optional note; not verified, no network).** Debreu (1960) made the vote-splitting point using recordings of music. The "red bus / blue bus" wording is usually traced to later authors. Check the citation before any external use.

## Premises judged wrong or under-justified

1. *"V2: not by construction."* Under-justified. In D2 the overlap measure is a monotone transform of noise covariance, and the sign held in every non-flat instance. It is near-forced by the model (attack 1).
2. *"A uniformly tie-broken member … exactly |Opt∩Opt′|/|Opt|", applied to F017.* F017's selector is per-node, so the exact expectation is π-weighted (attack 7).
3. *"Positive whenever a tie is broken."* The wording is ambiguous. About 8% of D1 instances counted as tied have optima that price noise can never separate (attack 7).
4. *The pooled −.03 thresholds.* They mix the mechanism with the share of instances with |Opt| = 2, which are flat by definition (attack 4). A non-flat-only statistic would have tested the mechanism directly.
5. *"300 instances per cell give independent samples."* True within a cell. Across δ the cells are not independent (attack 2, V5).
6. *The Jaccard measure in D1.* It is a weak proxy for usage geometry, as the preregistration says. In D1 the sign is not forced (6/127 positive), so D1 is the more genuinely empirical half of the result.

## Overall verdict: **established with caveats**

The numbers are exact, reproducible and independently confirmed in sign and size in both domains. The reading as random-utility vote-splitting is right, and no novelty is claimed, which is appropriate. Caveats:

- (a) In D2 the sign is near-forced by the model (equal path lengths, i.i.d. noise, overlap monotone in covariance). Only the size is empirical, and the D2 falsifier was nearly unreachable.
- (b) The pooled magnitudes, and V3's miss, are mostly dilution by instances that are flat by definition.
- (c) V1 is uninformative as a pipeline check.
- (d) V5's "cross-domain regularity" is one mechanism observed twice, over two independent comparisons, not four.
- (e) The §1 identity is right in substance, but its wording for F017 is inexact.

## Required corrections

1. **Preregistration, V2 row, or report reading.** Add a dated note after review that in D2 the sign of Δcp appears near-forced by the model. Pairwise Jaccard is monotone in noise covariance because path lengths are equal. In the reviewer's recomputation the sign was exactly negative in 219/219 instances with three optima, and estimated negative in 668/668 non-flat instances. So V2 effectively tested magnitude, not direction. Keep the original wording.
2. **Report.** State that every instance with |Opt| = 2 is flat by definition (220/275 in D1, 543/628 in D2). Report non-flat Δcp: D1 −.100 (.028), D2 −.086 (.011) at δ=1/10. Mark this as post hoc.
3. **Report, V1.** State that V1 passes even with a broken survival pipeline (the reviewer's negative control) and with either biased selector, so it validates only the draw of the random member.
4. **Preregistration §1.** Amend in place with a dated note. Two points:
   - F017's tie-break is per node, so its expected survival is π-weighted (.6534), not |Opt∩Opt′|/|Opt| (.6503). The sample identity gap = P(some survives and the chosen one does not) holds exactly (.2480).
   - Optional: clarify "positive whenever a tie is broken" as "≥ 0, and positive unless the tied members always survive together, as happens with identical usage vectors (32 of 400 tied D1 instances in the reviewer's sample)".
5. **Report, Outsiders.** Replace "never" with "0 of 8,435 trials at δ=1/10; possible in principle (the reviewer found 1 in 1,200 D1 Bellman checks)".
6. **Report, V5.** Say that each domain's two δ cells share instances and selectors, so V5 rests on two independent sign comparisons, and that the agreement is predicted by the single mechanism of §1.

## Reproduction

```
cd /Users/overlord/Projects/AXIOM
.venv/bin/python -m experiments.f019 scratch/review_f019/run.json   # cmp equals results/F019/run.json
.venv/bin/python scratch/review_f019/pool.py scratch/review_f019/run.json
.venv/bin/python scratch/review_f019/f017_identity2.py                # F017 replay: 6498, 8978, 2480, .6503, .6534
cd scratch/review_f019
../../.venv/bin/python f019_instr.py instr.json                       # per-instance flat/non-flat split
NEG=1 ../../.venv/bin/python f019_instr.py neg.json                   # negative control for V1
../../.venv/bin/python -I indep_d2.py 4242 300 4000 10 indep_d10.json # reviewer's D2, delta=1/10
../../.venv/bin/python -I indep_d2.py 4343 300 4000 2  indep_d2h.json # reviewer's D2, delta=1/2
../../.venv/bin/python indep_d1.py 5151 20000 indep_d1.json           # reviewer's D1, delta=1/10
```
