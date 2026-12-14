# REVIEW 001: independent review of REVIEW_PACKET_001 (harness, E001, E001b)

**Reviewer:** fresh agent with no shared context. Date 2026-12-14. Reviewed tree: HEAD `c307fdf`, clean (`git status`
shows only ignored `.venv/`, `.pytest_cache/`, `scratch/`). No tracked file was modified. All rerun output and
reviewer scripts are in `scratch/review001/`, which is gitignored and therefore not evidence in the repo. Heavy jobs
ran one at a time: E001 took 30.1 s wall with a 48 MB peak, and E001b took 307.6 s wall with a 37 MB peak. Nothing was
killed and nothing touched the network.

## Verdicts in brief

| claim | verdict |
|---|---|
| 1. Harness soundness | **Established, with caveats**: op accounting is incomplete on both sides (see A2), and the leakage tests do not cover the Tseitin renderings (a reviewer probe does). |
| 2. E001 | **Established, with caveats**: the "about 4× on encode + solve" wording should be about 3× (see A5). |
| 3. E001b | **Established for UNSAT (odd-charge) Tseitin only, with caveats**: the claim as written in the packet omits "UNSAT", and on SAT formulas the translation does not cost less. The SAT-stratum "loss" depends on the cost unit (see A2, A6). |

---

## Dependency chain

### Row 1: test suite. **PASS**
```
$ .venv/bin/python -m pytest -q -p no:cacheprovider
33 passed in 0.96s
```
The leakage tests (`tests/test_leakage.py::_all_renderings`) render only `csp.DISTS` and graph kinds. They never render
a **Tseitin** instance, so the E001b texts are not covered by the suite. The reviewer probe in A1 covers this gap.

### Row 2: E001 rerun. **PASS** (exact)
```
$ .venv/bin/python experiments/e001_translation_savings.py --config configs/e001.json --out scratch/review001/E001
[   23.8s] graph_hops n=512 done      EXIT 0      30.08 real
$ .venv/bin/python scratch/review001/compare.py results/E001 scratch/review001/E001
records 984 984
route-records with differing ops: 0 status: 0 verdict: 0 other fields: 0
summary fields compared (ops/censoring/counts/correctness): 1581 differing: 0
```
Every per-stage op count, status, verdict, truth label, blind walk, and every ops-metric ratio and CI in
`summary.json` is bit-identical to the committed run. This holds even though the rerun was at HEAD, which includes
the later E001b code changes to `routes.py`, `oracle.py` and `csp.py`.

Negative control for the comparer: I planted one op change and one ratio change in a copy
(`scratch/review001/E001_perturbed`). The comparer reports `differing ops: 1` and `DIFF strata/csp_2sat/all/64/A1/A0_ops`.

### Row 3: E001b rerun. **PASS** (exact)
```
$ .venv/bin/python experiments/e001b_parity_control.py --config configs/e001b.json --out scratch/review001/E001b
[  305.7s] tseitin_broken V=40 done   {"certified": 264}   EXIT 0   307.60 real
$ .venv/bin/python scratch/review001/compare.py results/E001b scratch/review001/E001b
records 792 792
route-records with differing ops: 0 status: 0 verdict: 0 other fields: 0
summary fields compared (ops/censoring/counts/correctness): 271 differing: 0
correctness rerun: {"csp.direct": {"correct_certified": 600, "correct_cross-checked": 134, "budget": 58},
                    "csp.xor_gauss": {"correct_certified": 528, "not_applicable": 264}, ...}
```

### Row 4: preregistration before results. **PASS, with notes**
`git log --format='%h %ad %s' -- experiments/registry.json results/ configs/` shows this order:

- 2704381 at 12:42:58: E001 registered.
- fc9b1df at 12:43:29: E001 amendment.
- 23f3b6a at 12:43:55: analysis code. The E001 run's `meta.json` says it started 12:43:59 at commit 23f3b6a with `dirty: false`.
- 6d46956 at 12:46:40: E001 results committed.
- b0feb3a at 12:50:32: E001b registered. The E001b `meta.json` says it started 12:50:34 at commit b0feb3a with `dirty: false`.
- c307fdf at 12:56:51: E001b results committed.

For both experiments, the prediction arrays at the registration commit are identical to HEAD
(`scratch/review001/prereg_check.txt`). There has been no code change under `axiom/ experiments/*.py configs tests`
since b0feb3a.

Notes:
- **(a) The E001 amendment's pilot is not preserved.** The amendment cites a pilot in `scratch/E001_pilot`. The only
  pilot on disk was created at 12:43:50 (directory birth time), 21 s *after* the amendment commit, from commit fc9b1df
  with `dirty: true` and the post-amendment strata. The pre-amendment pilot that triggered the amendment was
  overwritten or never kept there. Its stated facts are consistent with the surviving pilot (all 12 α=1.0 pilot
  instances SAT; sham wrong on 1/24), but the trigger itself cannot be audited.
- **(b) Q1 and Q2 carry little predictive credit.** E001b was registered after a pilot on the same distribution (odd
  parity, logic encoding) that had already shown DPLL hitting the budget at V=30–40 while GF(2) stayed at ≤ 3.1e3 ops.
  The registry discloses this. The E001b pilot data is not preserved.
- **(c) Partial E001b data went into the E001-report commit.** `results/E001b/raw.jsonl` (192 lines) and `meta.json`
  were committed in 51a5847, whose message is about E001. I verified that the final file is append-only: its first
  192 lines are byte-identical, with 0 removed lines. This is a hygiene issue, not a violation.

---

## Attack points

### A1: Leakage. **PASS** (for E001b, plus one forward risk)
Probe: `scratch/review001/leak_probe.py`, `leak_probe2.py`, run over all 792 E001b texts.
```
texts with forbidden words: 0; with digits: 0; containing seed: 0
adjacent same-group line pairs: 2389/60000 observed vs 2358.5 expected by chance
answer invariant 96/96; recognise ops invariant 96/96; total-ops ratio shuffled/original: min 0.973 median 1.000 max 1.027
```
- Clause order carries no group information: same-group lines are adjacent no more often than chance. Clauses are
  shuffled in `generate_tseitin`, and the renderer shuffles them again.
- Recognition groups clauses by variable set and pays for it. Its cost and its answer do not change when the body lines
  are permuted. Only Gaussian elimination op counts move, by ±3%, because row order changes.
- Names are random, and the declaration order is shuffled.
- The routes receive only `make_blind(r).text`. The static import/attribute guard in `test_leakage.py` covers
  `routes.py` and `solvers/*.py`, including `gf2.py`.
- **Forward risk for E002 (not a leak in E001b):** every broken twin has a clause count ≡ 3 (mod 4), and every intact
  Tseitin instance has a clause count ≡ 0. A learned selector could detect "broken" from the line count alone.

### A2: Cost accounting. **PARTIAL**
- **No uncharged *stage*.** XOR recovery is charged to `recognise`, and certificate extraction and checking to
  `decode`/`verify`.
- **The E001 SCC route is charged exactly as documented, with no double-charged encode** (see A5). It also builds the
  reverse graph, and that work is charged inside `scc_kosaraju`.
- **But several *op-level* sites are uncharged, on both sides:**
  - GF(2) side:
    - The elimination loop `for i in range(len(rows)): if rows[i][0] & bit` tests (rank × (m−1)) ≈ (V−1)² rows without
      charging them. At V ≥ 14 this exceeds the whole charged solve stage (for example 1521 uncharged tests vs 642
      charged ops at V=40).
    - The combination-mask XOR (`rows[i][1] ^= ...`) is uncharged.
    - Recognition's `tuple(sorted(c))` dedup and parity sum are uncharged.
    - The control matches: the replica's charged count equals the raw solve ops on all 528 instances.
  - DPLL side:
    - The literals un-assigned on backtrack (`for l in trail[tl:]`) are uncharged.
    - So are the O(w²) tautology scan and the branching-order sort.
- The per-word charge `ceil((n+1)/64)` is 1 word for every instance here (n ≤ 60). The per-bit bound in the report
  holds. It claimed "ratio below 0.2 at V=26"; charging per bit *and* adding the scans gives 0.0086
  (`gauss_audit.txt`).

Combined two-sided correction, all 24 instances per cell (`combined_accounting.txt`, control mismatches 0). The
columns are: the repo's ratio; GF(2)-only correction; DPLL-only correction (tautology scan charged w² / w); both
corrections (w² / w).

| cell | repo | GF(2)-only | DPLL-only (w² / w) | both (w² / w) |
|---|---|---|---|---|
| odd V=4 | 0.788 | **1.014** | 0.58 / 0.68 | 0.75 / 0.88 |
| odd V=10 | 0.285 | 0.384 | 0.23 / 0.24 | 0.31 / 0.33 |
| odd V=22 | 0.0094 | 0.0137 | 0.0079 / 0.0079 | 0.0116 / 0.0116 |
| even V=4 | 1.059 | 1.338 | **0.77** / 0.94 | 0.98 / 1.19 |
| even V=22 | 1.105 | 1.578 | **0.81** / 0.98 | 1.15 / 1.40 |

Conclusions from the table:
- **The UNSAT separation is robust.** It is ≪ 1 and falls with V under every variant from V=10 on. With a fair
  two-sided correction it also holds at V=4 (0.88; worst instance 0.93).
- **The SAT-stratum direction is not robust.** It ranges from 0.77 to 1.58 depending on which uncharged sites are
  charged. CPU time also disagrees: A1/A0 CPU is 0.905–0.974 on tseitin_even for V ≤ 18 (`results/E001b/tables.md`).

### A3: Verifier independence and the polarity arithmetic. **PASS**
Derivation from `csp_text.render`: canonical literal +v is shown as option index `oi = 0 ^ flip[v]`, and the surface
literal (i, True) means option index 0. So s_v = 1 ⇔ (x_v=1 ∧ flip=0) ∨ (x_v=0 ∧ flip=1), which gives
**s_v = x_v ⊕ flip_v**. The certificate's canonical right-hand side is then rhs ⊕ ⊕flip, which matches `crhs` in
`_check_xor_certificate`.

Soundness: every accepted equation must have its full set of 2^(d−1) forbidding clauses present in the *canonical*
clause set, and the equations must sum to 0 = 1. Under those conditions acceptance is a valid UNSAT proof. The
checker does not import `gf2.py`.

Attack (`verifier_attack.py`, 180 hand-built certificates over 3 encodings, V ∈ {4..14}):
```
valid_accepted 180/180; wrong-convention (s=x) rejected 116/116; drop one equation rejected 180/180;
flip one rhs rejected 180/180; duplicate-equation trick accepted 0/180; route certificates correct under my own
semantics 180/180; SAT twin full-set certificate rejected 180/180; random-subset forgeries on SAT twins accepted 0/9000
```
On a connected graph, only the empty set or the full set of vertex equations has a zero left-hand side, and the full
set has right-hand side 0 on an even instance. So forgery is impossible, and the 0/9000 result agrees with that.

If a certificate is invalid, the checker falls through to exhaustive search (n ≤ 14) or to naive DPLL. That path can
yield "unverified", but it cannot yield "certified". DPLL UNSAT answers at V ≥ 10 are only cross-checked, as the
report says. A6 adds my own truth for all of them.

### A4: Censoring. **PASS** (with a scope note)
The GF(2) route is never censored. A censored A0 is recorded as 5,000,001, which is a lower bound on true DPLL cost. So
each per-instance A1/A0 is an upper bound, and so is their geometric mean. The CPU metric is truncated the same way. In
E001b the blind walk reaches `csp.xor_gauss` before `csp.direct`, so censoring never enters A3/A3s on tseitin_odd.

Censoring cannot exaggerate the advantage. But "grows with V" is *measured* only up to V=30 (10/24 censored). At V=34
and V=40 (24/24 censored) the ratios (0.00071, 0.00085) carry no information about growth.

### A5: E001 interpretation, recounted independently. **PASS** (with one wording correction)
`scc_recount.py` uses closed-form counts and its own Tarjan SCC (not `axiom.solvers`) on 96 instances (both 2-SAT
strata, n = 64 and 1024):
```
instances checked: 96 closed-form/encode/solve/sat mismatches: 0
```
The counts are encode = W + E and solve = E + 2(N+E) + n (reverse graph plus two passes), with no double-charged encode.
Satisfiability agrees with my own Tarjan on all 96.

The mechanism is supported. On dense UNSAT at n=1024, DPLL's solve stage minus its own setup pass is a **median of 462
ops**, against a formula of 3072 literals. DPLL refutes after touching a small fraction of the implication graph,
while SCC has to process the whole graph (solve 14,336).

Correction: the report says that on encode + solve alone "DPLL wins by about 4×". The medians give
(6144+14336)/(3072+3534) = **3.1×**, and my geometric mean is 3.10. The 4× figure is solve-only (4.06×).

Nuance: one sparse UNSAT instance (csp_2sat n=1024 i=16) has a total A1/A0 of 1.044. On encode + solve, SCC is
*cheaper* there (0.87), because DPLL's search took 13.5k ops. "Never costs less in total ops" still holds per instance
(the minimum over all 2-SAT instances is 1.044).

### A6: Selective reporting and generous scoring. **PARTIAL**
Every registered prediction's text is unchanged since registration (Row 4). Every number I checked in the
reports' tables matches `summary.json`. The scoring is honest; no HIT is generous. Specific findings:

1. **Packet claim 3 omits "UNSAT".** On satisfiable Tseitin, the route does **not** cost less in ops (1.06–1.15). The
   report body is correctly scoped; the packet's claim text is not.
2. **E001b says "CPU time agrees in direction".** That is true for UNSAT and false for SAT at V ≤ 18 (CPU 0.905–0.974,
   ops 1.06–1.10). The Q3 MISS stands, because ops is the registered metric. But the H1-ledger lesson ("the benefit
   depends on satisfiability … a selector must predict instance hardness") is **not established**: it rests on a
   6–15% op difference whose sign changes with the unit (A2).
3. **E001b headline for broken twins: "pays a 1.2–1.4× overhead".** That is the A3s (shared-parse) figure. The
   forced-translation A1/A0 in the report's own table is 1.57–1.77. The headline should say which arm it means.
4. **E001b, SAT: "loses slightly (1.06–1.15×)".** This omits V=34, which is 1.02 [0.845, 1.14] with a CI spanning 1.
   The registry entry does mention this.
5. **"With every cost charged" overstates the accounting.** It is true at the stage level, not at the op level (A2).
6. **"0.79× at V=4 … holds from V=4".** The repo's number is right. It fails under a GF(2)-only correction (1.014) and
   survives a two-sided correction (0.88). It is not part of Q1 (which covers V ≥ 10), so this does not affect scoring.
7. **Q5 is close to automatic** given Q1, because the blind library places `csp.xor_gauss` second, right after a
   one-op 2-SAT refusal and before `csp.direct`.
8. **One understatement (conservative).** The single E001 sham error (csp_mixed n=256 i=18) is labelled
   "cross-checked, not certified". But `csp.direct` returned a *certified* satisfying assignment for the same
   instance, so the sham's UNSAT claim is certifiably wrong. P3's evidence is stronger than reported.
9. **Checked and correct as reported:**
   - E001: P1a 1.43–1.46; P1d 1.43 vs 1.44 (MISS correctly scored); pooled UNSAT 1.98/2.02/2.02 at n = 64/1024/4096
     (own computation); hops 1.74 → 4.30, monotone; A3s on shortest path ≤ 1.008 for n ≥ 64.
   - E001b: Q2 strictly decreasing over V = 10..30; Q4 264/264.

### Row-3 recomputation by the reviewer's own method (task 3). **PASS**
**Truth.** I wrote my own truth for all 792 E001b instances (`own_truth.py`; it does not use `axiom.solvers` or
`axiom.verifiers`):
- I regenerated each instance with `generate_tseitin` and the script's seeds.
- I wrote my own XOR recovery and my own GF(2) consistency test (XOR-basis insertion, a different algorithm from
  `gauss`).
- I applied the parity argument: every variable lies in exactly 2 equations, the graph is connected, and the formula
  is UNSAT iff the total charge is odd.
- I brute-forced every instance with nvars ≤ 15.
- For broken twins, I decided the result exactly as a disjunction of two GF(2) systems.
```
instances: 792 parity-vs-GF2 or brute-vs-truth disagreements: 0
truth: odd UNSAT 264, even SAT 264, broken SAT 264;  brute-force checked: 288 (96 per stratum)
answers checked against reviewer's own truth: {'csp.direct': 734, 'csp.xor_gauss': 528} disagreements: 0
```
This includes the 134 DPLL answers that the repo could only cross-check, and the 264 broken-twin DPLL answers, for
which the repo has no truth label (all SAT).

**Ratios.** I re-derived the ratios from the committed `raw.jsonl` with my own aggregation (`own_aggregate.py`: numpy,
A1 written from the registry text, 20,000-rep numpy bootstrap):
```
tseitin_odd 26 | 24 | 0.002704 | [0.00236, 0.003068] | 0 censored | per-instance max 0.004392
tseitin_odd 10 | 24 | 0.2849   | [0.2568, 0.3149]
tseitin_even 40| 24 | 1.146    | [1.128, 1.165]
tseitin_broken 4| 24| 1.768    | [1.74, 1.795]
```
These match the summary (0.0027 [0.00236, 0.00308]; 0.285 [0.257, 0.316]; 1.15 [1.13, 1.17]; 1.77 [1.74, 1.79]).
Every single tseitin_odd instance at V ≥ 10 has a ratio < 0.4.

---

## Premises

- **Ops as a common unit: under-justified.** Stage coverage is complete, but op-level coverage is not, on either side
  (A2). The UNSAT conclusion survives every variant. Fine-grained conclusions (SAT stratum, V=4, "elimination alone is
  cheaper", A2/A0 0.83–0.94) do not. A2/A0 under the GF(2)-only correction is > 1.
- **DPLL as a "generic direct solver": weak for the E001b claim.** There is no clause learning, branching is
  chronological, and branching is static by occurrence, which on Tseitin is a tie for every variable, so the order is
  effectively random. CDCL was not measured, and none was available without an install. At 60 variables, modern CDCL
  plus preprocessing very likely solves these instances quickly. The measured factor is "vs this DPLL", not "vs a
  generic solver". The report says this correctly; the packet claim should too.
- **Tseitin on random cubic graphs is hard for resolution: correct as cited, but asymptotic.** It is known from
  Urquhart 1987 and Ben-Sasson–Wigderson; I did not fetch either (no network). At V ≤ 40 the experiment shows only this
  DPLL's growth (about 4× per +4 vertices: medians 3.4e3, 1.3e4, 6.3e4, 2.3e5, 1.0e6 for V = 10..26). It is not
  evidence about resolution size.
- **24 instances per cell: adequate** for effects this large. My bootstrap CIs agree with the repo's.

## Overall verdicts

1. **Harness soundness: established, with caveats.**
   - What holds: zero wrong answers (confirmed against my own truth for E001b), exact determinism across a rerun,
     a sound XOR-certificate verifier, and no leakage found.
   - Caveats:
     - (i) The op ledger leaves some op-level work uncharged on both routes (row scans in elimination; backtrack
       undo and tautology scan in DPLL), so "every cost charged" is true per stage, not per op.
     - (ii) The leakage tests do not cover Tseitin texts.
     - (iii) The broken twins carry a trivial line-count cue for E002.
2. **E001: established, with caveats.**
   - What holds: the numbers reproduce exactly, the SCC costs recount exactly, and the mechanism is supported.
   - Caveats:
     - (i) "About 4× on encode + solve" should be about 3× (4× is solve-only).
     - (ii) One UNSAT instance is near parity (1.044).
     - (iii) The amendment-triggering pilot was not preserved.
3. **E001b: established as "on UNSAT Tseitin formulas (odd total charge) over random connected cubic graphs, V ≤ 30
   measured, the CNF → GF(2) route costs less than this no-learning DPLL, by a factor that grows with V".**
   Caveats:
   - (i) The packet's claim text must add "UNSAT". On SAT formulas the route is not cheaper in ops, and that
     SAT-stratum result (and the ledger lesson about predicting hardness) depends on the cost unit, so it is **not
     established** in either direction.
   - (ii) The comparison is against this DPLL, not CDCL.
   - (iii) The trend is measured only up to V=30; V ≥ 34 is fully censored.
   - (iv) The broken-twin overhead headline is the A3s figure.
   - (v) Q1 and Q2 were registered after a same-distribution pilot.
