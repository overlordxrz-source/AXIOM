# REVIEW 001b: follow-up review of the r2 charge sites, the r2 numbers, and the revised records

**Reviewer:** the same agent that wrote REVIEW_001. Date 2026-12-14. Reviewed tree: HEAD `bf1dd1f`, clean.
`REVIEW_001.md` as committed in c2d1b62 is byte-identical to the file I wrote.

Scratch outputs are in `scratch/review001b/`, which is gitignored. No tracked file was modified, there were no git
writes, and nothing touched the network.

Tests at HEAD: `34 passed in 0.92s`. The E001-r2 rerun is bit-identical to `results/E001_r2/`:
```
$ .venv/bin/python scratch/review001/compare.py results/E001_r2 scratch/review001b/E001_r2
route-records with differing ops: 0 status: 0 verdict: 0 other fields: 0
summary fields compared (ops/censoring/counts/correctness): 1581 differing: 0
```
I did not rerun E001b-r2. Instead, the reconstruction in item (i) reproduces its op counts instance by instance.

## Item (i): the r2 charge sites. **PARTIAL**
(Every site I listed is charged and the counts reproduce exactly; the sort charge is an upper-bound formula rather than counted touches, and the SCC side was not re-audited.)

**Method.** I took the r1 sources (`c307fdf:axiom/solvers/sat.py` and `gf2.py`), injected *counters* (not charges)
at each candidate site, and replayed every instance with the scripts' seeds and renderings. I then predicted
r2 = r1 + counted extras (`twosat_variants.py`, `parity_variants.py`):
```
E001  2-SAT DPLL:  r1 A0 + undo + pops + w^2 + n*bitlen(n) == r2 A0 on 480/480 instances
E001b DPLL:        mismatches 0/734 (all uncensored r1 runs; 9 runs newly censored in r2, each exceeds the budget)
E001b GF(2) route: r1 + 2/literal recognition + one per row test (incl. pivot row) + ceil(m/64) per mask XOR: 0/792 mismatches
SCC route (2sat_scc): unchanged r1 -> r2 on every instance (r1_r2_diff.txt: only csp.direct, hops_sat, xor_gauss changed)
```

**Every site I listed in REVIEW_001 is now charged, with the counts I measured.** One site is new: the pops of flipped
decisions during backtracking, one op each. It is real loop work and is correctly charged.

**One site is over-charged relative to the ledger's own unit: the branching sort charged as `n·bit_length(n)`.**
Every other site is charged per actual touch. The sort is charged by an upper-bound formula instead.
- I counted the comparisons Python's `sorted` actually makes:
  - On 2-SAT they are 0.48–0.66 of the charge (for example 25,330 actual vs 53,248 charged at n=4096).
  - On Tseitin every occurrence count is equal (8), so the sort makes n−1 comparisons: 59 actual vs 360 charged at
    n=60.
- The keys are small integers, so a bucket sort would do the same job in O(n + max occ).
- CPU time, where Python's C sort is nearly free, ranks the routes the other way from r2 ops on α=1.0 2-SAT (item ii).
- So `n·bit_length(n)` is *defensible only as an upper bound*. It is the most SCC-favourable convention in the range,
  not a neutral one. I recommend charging the counted comparisons, or n for a bucket sort, and reporting
  `n·bit_length(n)` as a sensitivity variant.

**Two smaller points:**
- The O(w²) tautology charge is "as coded", which is consistent with per-touch charging. A one-pass O(w) check is
  equally generic. This also matters for direction (item ii).
- The SCC route was not re-audited in r2. These sites are still uncharged on *both* routes: array allocations and
  initialisation (DPLL ≈ 5n + 2m with its clause copy; SCC ≈ 8n), and the final model extraction (n each). These are
  estimates; I did not compute them. They roughly offset each other, so I do not expect them to change a sign, but they
  are not charged.

## Item (ii): r2 ratios against my own variants; the author's 2-SAT claim. **PARTIAL**
The numeric claim is verified exactly. The conclusion drawn from it is too broad for the α=1.5 UNSAT stratum.

Geometric-mean A1/A0 in total ops, built from my own counters (`twosat_variants.txt`). The columns are:
- **r1:** the original run.
- **r2:** my reconstruction of r2, which equals the committed r2.
- **r2 − sort:** r2 with only the sort charge removed.
- **sort = cmps:** the sort charged as the comparisons actually made.
- **w-taut + cmps:** a one-pass tautology check plus the counted sort comparisons.

| cell | r1 | r2 (mine = committed) | r2 − sort | sort = cmps | w-taut + cmps |
|---|---|---|---|---|---|
| α=1.0 all, n=64 | 1.445 | 0.941 | **1.207** | 1.018 | 1.092 |
| α=1.0 all, n=512 | 1.461 | 0.869 | **1.219** | 0.984 | 1.053 |
| α=1.0 all, n=4096 | 1.491 | 0.807 | **1.236** | 0.985 | 1.054 |
| α=1.5 UNSAT, n=64 | 1.976 | 1.212 | **1.517** | 1.299 | 1.431 |
| α=1.5 UNSAT, n=512 | 2.039 | 1.143 | **1.563** | 1.272 | 1.397 |
| α=1.5 UNSAT, n=4096 | 2.043 | 1.059 | **1.568** | 1.260 | 1.384 |

- **The author's numbers are verified.** Removing only the sort charge gives 1.21/1.22/1.24 (α=1.0) and 1.52/1.56/1.57
  (α=1.5 UNSAT), exactly as claimed.
- "The sign flip comes entirely from the sort charge" is **true for the sign** at α=1.0. The *size* of the drop from r1
  (1.44 → 1.21) comes from the other charges: the w² tautology scan and the backtrack undo.
- The sort's share of r2 A0 is 0.19–0.30 for n = 64..4096, matching the "19–30%" claim.
- **The conclusion "no robust direction on random 2-SAT" is too broad:**
  - α=1.0 (mostly SAT): the sign does flip with convention: 0.81–1.24 in ops across variants, and 1.10–1.27 in CPU
    (CI excludes 1). The charter rule therefore gives "no robust direction". **Correct.**
  - **α=1.5 UNSAT: DPLL is cheaper under every variant.** Ops are r1 1.9–2.2, r2 1.06–1.40, and my variants 1.26–1.68.
    CPU is 1.61–1.72 in both runs. The r2 lower CI bound exceeds 1 at every n (1.048 at n=4096). Under the project's own
    robustness rule (RESEARCH_CHARTER §4), this ratio **is directional**: the translation costs more, by a small,
    accounting-dependent margin. Under the r2 convention alone, that margin shrinks with n (1.40 → 1.06).
- **E001b (`parity_variants.txt`).**
  - The r2 numbers equal my reconstruction.
  - UNSAT stays ≪ 1 under every convention from V=10 on (e.g. V=26: r2 0.00339, w-taut + cmps 0.00339).
  - At V=4, r2 gives 0.73 and the most DPLL-favourable variant gives 0.86.
  - SAT runs from 0.95–1.24 (r2) to 1.18–1.59 (w-taut + cmps) to 0.77 (REVIEW_001's DPLL-only correction): no robust
    direction, as the addendum says.
- **r2 CPU is not an independent cross-check.** The new `led.tick()` calls sit inside timed stages; the per-row-test
  tick in elimination is one example. So r2 CPU includes the instrumentation's own cost. For example, tseitin_even CPU
  moved from 0.91–0.97 (r1) to 0.94–1.41 (r2) with no algorithmic change. Use r1 CPU, or time the routes without the
  ledger, for the CPU leg of the robustness rule.

## Item (iii): addenda, ledger rows, HANDOFF §3 (and §2). **PARTIAL**
**Numbers.** Every number quoted in the E001 and E001b addendum tables matches the r2 summaries.
- E001: 1.04 [1.03, 1.04], 0.94, 0.87, 0.81 [0.79, 0.82]; 1.40 [1.30, 1.51] … 1.06 [1.05, 1.07]; hops 3.3 / 8.3 / 13.7.
- E001b: 0.73 [0.70, 0.75], 0.30, 0.036, 0.0034, ≤ 0.0014 with 19–24/24 censored; SAT 0.95 … 1.24; broken 1.65/1.36 …
  1.40–1.56/1.19–1.26.
- The ledger figure "A2/A0 down to 0.61" is correct. It comes from a single-instance subgroup (csp_2sat UNSAT n=1024,
  k=1); in total, 40 of 92 cells have A2/A0 < 1.
- The corrections to "4× → 3×", to the broken-twin overhead and to the CPU qualifier are accurate.
- Q1–Q5 and P1–P5 were not re-scored. The E001-r2 prediction is honestly scored MISS, and E001b-r2 HIT is correct
  (the CI excludes 1 at every V ≥ 10).

**Places that claim more than the data show, or misstate them:**
1. **"No robust direction on random 2-SAT"** appears in the E001 addendum, the ledger row (with "1.06× on UNSAT α=1.5"),
   HYPOTHESES.md, audit_001.md, and HANDOFF §2/§3 ("within 0.8–1.4×, sign set by whether DPLL's branching sort is
   charged"). It should read:
   - α=1.0: no robust direction (0.81–1.24 across conventions).
   - α=1.5 UNSAT: SCC costs more under every convention and in CPU (1.06–2.0×); this is a robust but small direction.
   - The sort sets the sign only at α=1.0.
2. **HANDOFF §2: "≤ 1/1400 at V ≥ 30".** This is false in r2: V=30 gives 0.00101 (≈ 1/990) and V=40 gives 0.00139
   (≈ 1/720). It was already false in r1 at V=40 (0.00085 ≈ 1/1180). It should read "≤ 0.0014× (V ≥ 30; direct
   censored, so upper bounds)". §2 also still quotes the r1 figure "0.79× at V=4"; r2 gives 0.73.
3. **HANDOFF §2: "all caveats have been acted on".** This is overstated:
   - CDCL is still unmeasured (§6 says so).
   - The point that Q1/Q2 were registered after a same-distribution pilot cannot be acted on.
   - E001b-r2 still uses the delete-mode broken twin. That is acceptable, since flip mode is reserved for E002, but it
     means the cue remains in the r2 data.
4. **Review labels.**
   - The ledger row "MEASURED, independently reviewed" for the E001b-r2 UNSAT numbers (0.30×, 0.0034×, ≤ 0.0014×) was
     not accurate when written, because REVIEW_001 reviewed r1 plus variants. The da3a61f commit message says the same
     thing ("robust and independently reviewed"). bf1dd1f's labelling row partly corrects this.
   - **This review now does review the r2 charge sites and numbers.** The E001b UNSAT row and the HANDOFF §3 labels can
     cite REVIEW_001b. The 2-SAT rows can too, once the α=1.5 wording in point 1 is fixed.
5. **HANDOFF §3, E001b UNSAT row ("all costs charged").** It omits the comparator. The scope is "vs DPLL without clause
   learning; CDCL not measured" (the E001b addendum states this; HANDOFF §3 does not). Also, "all costs charged" is
   true except for allocations on both routes (item i).
6. **HANDOFF §4: "CPU time is the cross-check".** As noted in item (ii), r2 CPU includes the instrumentation's cost.
7. **Correct as written:**
   - The ledger downgrade of "a selector must predict hardness" to a hypothesis.
   - The E001b addendum's scope sentence (UNSAT, V ≤ 40, growth measured to V = 26–30, DPLL without learning).
   - The H1-R2 row: INCONCLUSIVE.

## Summary of verdicts
- **(i) PARTIAL.** All listed sites are charged, plus a correct new one (the flipped-decision pops), and the counts
  reproduce exactly. The sort charge `n·bit_length(n)` is an upper-bound formula that over-charges DPLL by 1.5–2×
  (2-SAT) to about 6× (Tseitin) relative to counted comparisons. The SCC side's allocations were not audited.
- **(ii) PARTIAL.** The author's 2-SAT figures are verified exactly, and the sort does set the α=1.0 sign. But
  α=1.5 UNSAT has a robust direction (DPLL cheaper in every variant and in CPU), contrary to "no robust direction on
  random 2-SAT". E001b-r2 is verified: UNSAT is robust, SAT has no robust direction.
- **(iii) PARTIAL.** The numbers are quoted correctly. Fix the α=1.5 wording, HANDOFF's "≤ 1/1400" and "all caveats
  acted on", the missing DPLL-only scope in HANDOFF §3, and the CPU-cross-check note. Update the review labels to cite
  REVIEW_001b.
