# F007 independent review

**Overall: established with caveats.** PASS for the theorem, witness and finite results under the stated interface. Propagate those, not a certified pre-execution timestamp or a clean independent process exit. No mathematical discrepancy found.

## Evidence and replay

**PARTIAL — registration timing.** Commit `7f45d10` adds both registration and program at 2026-12-15 17:35:52 −0500. Local birth times were 17:35:41 and :49 respectively; the untracked log was born at :52 and modified at :54. Consistent with registration first, but same-second ordering and absence of earlier trials are not established.

**PASS — recurrence and output; PARTIAL — process hygiene.** `experiments.ax6.roots` tests constancy over every completion, otherwise minimizes price plus the mean of both child values over every untested bit, retaining all minimizers. Independent fair bits justify conditional halves. States shrink strictly. Replayed `experiments.f007` as `__main__` via `.venv/bin/python -B` and `runpy`; stdout matched `results/F007/run.jsonl` byte for byte:

```
{"costs": [1, 2, 6], "after_failure": 1, "first": [0], "value": "933/32"}
{"costs": [1, 3, 4], "after_failure": 3, "first": [4], "value": "117/4"}
{"unique": 260, "tie": 260, "excluded": 260}
```

**PASS — independent grid.** For each of 120 permutations, count each probe over all 32 worlds, skipping remaining OR inputs after success and stopping on determination. This covers reduced adaptive policies: the only continuing OR outcome is failure, and only true continues past an unresolved veto. Thus one permutation records the failure prefix, veto, and conditional suffix; an earlier success jumps to the veto. Dot counts with quarter-unit prices, divide by 128 and collect all minimizing initial labels. Obtain standalone and extended OR minima similarly without veto. For each of 20 triples × 13 backup prices × 3 offsets from eight times the enumerated extended value, both exact value and full root set matched unconstrained DP and the formula. Final independent output:

```
exact matches [260, 260, 260] peak ru_maxrss 20611072
```

Two Darwin data-limit setup attempts raised `ValueError` before computation. The single computation used a 55 s alarm and sampled peak RSS guard at 500 MiB; ~4 s, no overrun, zero assertion failures, Python errors or warnings during computation. After the last check printed, exit 155 (signal 27, PROF), consistent with leaving the profiling timer armed at interpreter shutdown. Not a clean exit. No second computation launched. Original stderr is not evidenced by JSONL.

**PASS — witnesses and controls.** Both standalone values are 7/2, root 0. With d, first-failure residual orders are (2,5/2,6) and (5/2,3,4), costing 19/4 and 5. Hence 1 plus half gives 27/8 and 7/2. Tie roots [0,4] at 27 and 28 cost 459/16 and 119/4; increasing each by 1/4 breaks the tie. At 55/2, OR-first minus veto-first is −1/32 and +1/32 respectively. The distinct unique roots above defeat a decoder receiving identical summaries. Continuations refer to the extension before adding e; the second veto instance does not start with bit one.

## Proof attacks

**PASS — exchange and ties.** In a reduced policy, after OR success further OR information cannot affect e. If e occurs before exhaustion on the failure path it is paid everywhere. Prepending it saves all previous probes when false and reproduces the conditional path when true. Any nonempty prefix therefore loses strictly. Otherwise OR is completed first. Conditional adjacent inversion penalty is half the price difference. With F the OR failure probability, OR-first minus e-first is V/2−Fs. Below threshold only e wins; at equality e and all minimum-price OR labels win; above only those OR labels win, including d if tied. Without veto, d is eligible exactly at t≤a₁; varying a₁ across t rules out zero coordinates.

**PASS — identification and dimension.** Distinct continuous piecewise-linear value curves differ at some positive t; a strictly intermediate s forces disjoint answers even for arbitrary tie breaking. On each insertion interval only t varies, with weight 2^(−j); each distinct price halves that slope. Thus identical responses imply identical ordered prices. The encoder, not decoder, must be continuous on the open chamber for zero-padding and invariance of domain. On a fixed-minimum, fixed-value slice, the nonzero last coefficient solves uniquely for aₙ; strict gaps preserve an open chart in the n−2 free variables. Apply the theorem in that chart, not ambient n-space.

**PASS — coding.** Known grid and n give exactly C(M,n) ordered inputs; unrestricted external prices distinguish every pair. Fixed binary words require the ceiling log count, attained by subset rank (zero bits when M=n). This is not a bound for arbitrary discontinuous real encodings or restricted challenge sets.

**PASS — approximation.** Evaluate the same true sorted optimum under inflated prices. Probe j requires all earlier internal failures, so added expected cost is at most the geometric tail 2^(1−k)(1−2^(−(n−k))) for 0≤k≤n. Surrogate optimization can only improve that comparison; restoring prices cannot hurt its chosen policy. Ties at 1 are harmless. No uniform root recovery follows.

**PASS — network.** For two-terminal connectivity, parallel edges give an OR, then the single series edge requires e. This uses no alternate path, independent edge states, and identical observation costs. It does not establish a result for arbitrary networks.

**NOT RUN — external attribution and novelty.** No network. Invariance of domain assumed as requested. Known label order, positively priced exact probes, no side channel and arbitrarily precise outside challenges are substantive premises. The proposed research direction is not a consequence of the proof.

## Follow-up — independent check only

**PASS — process hygiene caveat closed for the independent check.** Repeated permutation/world enumeration against `solve` and the closed form, without running the experiment entry point. Both witnesses and tie/perturbation controls reproduced; all 780 values and full root sets matched. Disarmed the profiling timer and wall alarm and asserted both inactive before teardown. Exit 0 in 2.642 s; zero warnings or errors. Final output:

```
exact matches [260, 260, 260] peak ru_maxrss 20578304 timers off
```
