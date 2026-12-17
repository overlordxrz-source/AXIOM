# Review · X6 reuse (reviewed by an independent agent)

Reviewer: a fresh agent with no part in producing the work. Scope: the [packet](REVIEW_PACKET_X6_reuse.md) and every file it links. No repo file was changed except this one; all scripts, builds and outputs went to a scratch directory outside the repo (`/private/tmp/claude-501/s/351255351757/scratchpad/x6review`: `myscore.py`, `compare.py`, `rerun.jsonl`).

**Overall verdict: established with caveats.** The registered decision ("reuse of a *whole* remembered composition works in this system; claim limited to whole patterns") is correctly scored and reproduces exactly. The negative half ("pieces, alone or combined, do not help") was tested only with a shift *value* that cannot be right for Dic12 under any relabelling, so it does not show that pieces fail in general. Caveats C1–C6 are listed at the end.

## Checks

| check | verdict | evidence |
|---|---|---|
| Stamp | PASS | `scripts/verify_stamp.sh` gives four `Verification: OK`, both stamps at 23:04:44 GMT. The protocol commit 6260938 is at 18:04:43 −0500 (23:04:43 GMT). The raw-output commit ae6e567 is at 18:19:41, before the report (e851fba, 18:20:09). |
| Code hashes | PASS | All eight sha256 values in the protocol match the files now in the tree. |
| Raw output integrity | PASS | 420 rows; exit 0 for both processes; stderr empty. The `solved` flag equals `target > 0 and bits <= target + 1e-6` on every row. Every unsolved row has tries = 44,000. `memory_starts` = ⌊min(tries, 40000)/2⌋ on every memory, random and composed row. CPU total is 1,474 s. |

## Packet questions

**Q1 (usemem = 0 reproduces the frozen finder; fair paired control). PASS for memory vs random memory. PARTIAL for the composed arm.**
* Code: with `usemem = 0`, `two = t&1`, which is the same start mix as `search` in `x6_switch.c`. The grow, groups, polish, kick and simpler-story steps are unchanged, the seed hash is the same, and the only addition is the stop at `bl <= target + 1e-6`.
* Computation: the 30 source rows for seeds 6700–6709 were solved at the same seeds as the committed X6 switch run (`results/X6/switch/run*.jsonl`). In 30 of 30 they agree: same solved status, same final bits, same block pattern, and tries = frozen `found_at` + 1.
* Pairing: in mode 1, the number of `rnd` calls per memory start (`growm` plus 96 calls in `fitgroups`) and per kick does not depend on the pattern. The random streams of the memory and random-memory arms therefore stay aligned, and the even (non-memory) starts are identical in both. The data agree: in 149 memory-vs-random pairs, no arm ever beat the other at a non-memory start before the kicks. 72 of the 73 ties fall on a non-memory start. The remaining tie (Dic12 7716, from the D24 source) is at try 42,234, in the kick phase, with both runs solved.
* Not paired: mode 2 (composed) draws two extra `rnd(2)` per memory start, so its stream drifts away from random memory's from t = 1. Composed shows 0 ties in 11 seeds. Composed vs random memory is therefore an unpaired comparison, not "same random numbers".
* The control is weak: random memory is junk. Its ops are drawn uniformly from all four, including undo on x, and its shifts uniformly from 0–47. The informative wrong-but-valid controls are the cross pairs (D24→Dic12, Dic12→D24).

**Q2 (early stop and the "solved" score). PASS.**
* No row anywhere has bits below its target.
* Every solved row (all arms) has unseen = 1.0. So no run stopped at a wrong account of equal length. Equal-length alternatives that were accepted, such as the column form `[0,2,0,2,0,24,0,0]` for Dic12, are equivalent accounts.
* The tries = `found_at` + 1 match with the frozen finder shows that no run failed to stop once solved, at least on the 30 rows that can be compared.
* `solved` is recomputed from the same `account()` and `hits()` that the search uses.

**Q3 (scorer matches Q1–Q8; independent recompute). PASS.**
* I wrote my own scorer (`myscore.py`, standard library only). It asserts that each memory arm exists exactly when its source was solved and that the remembered pattern equals the source's `found`.
* It reproduces `score.json` exactly: all pair counts, ties and median ratios, the medians, Q1–Q8 = T, T, F, T, F, T, T, T (6 of 8), and Brier .10656.
* Each scorer condition matches the protocol wording: ties count as non-wins; the share is over seeds with a solved source; Q7 compares each source's median against 3 × the median of *none*; Q8 tests median source + k·memory < k·none for k = 1 or 2.

**Q4 (is "whole patterns only" supported; are the limits complete). PARTIAL.**
* Leak: the memory is 8 integers (op and shift per block), from a different relabelling (s vs s+1000) with a different sample of cells. No symbols or groups are passed. Beyond the pattern, the only thing passed is `target`, and every arm gets it. There is no leak beyond the pattern. For same-structure pairs, however, the pattern *is* the target's law up to relabelling (the report's limit 2 says this).
* Partial and composed arms, which were doomed by construction: every solved Dic12 account uses shift 24, which stays 24 when positions are rescaled by any odd factor u. The solved Z2×Z24 accounts use 2, 6, 10, 18, 26, 30, 38 and 46. These are all 2 × odd, the class −2u, and that class never contains 24. So Z2×Z24→Dic12 and composed→Dic12 always supply a shift of the wrong class. Their failure follows from that. It shows "a wrong-valued shift does not help", not "pieces do not transfer or compose".
* Also, composed always pairs the correct switch with that wrong shift. No arm composes two *correct* pieces, so Q6 cannot tell "composition fails" apart from "one wrong piece spoils it".
* `polish`/`blocks` can re-estimate op and shift after the pattern is applied, so the wrong value is a misleading start, not a hard constraint. The failure is therefore not an implementation bug.
* The pilot pointed the other way on partial transfer: Z2×Z24→Dic12 won 4 of 7 with ratio .59 on practice seeds, against 2 of 11 with ratio 1.00 here. So the negative is not robust either way.
* Seeds not fully fresh: the source tables for seeds 6700–6709 are the same tables as the X6 switch counted run, and they reproduce its outcomes exactly. Which seeds had a solved source, and so which rows Q1, Q2 and Q5 contain, was known in advance for half the seeds. The targets (7700–7719) are fresh. Small effect, but the report should disclose it.

**Q5 (reproduction). PASS.** I rebuilt `x6_reuse.c` into the scratch directory (`TMPDIR` pointed there, bytecode writing off) and ran `python -m experiments.x6_reuse <scratch>/rerun.jsonl 6700 6713` with the system Python (numpy 2.4.4; the repo's `.venv` has 2.2.6). It exited 0 with 46 rows. All 46 are identical to the committed rows in bits, target, solved, tries, memory_starts, unseen, explained, found, pattern and mode.

## Overclaims and under-justified sentences in the report (suggested wording)

1. **Title:** "remembered pieces, alone or combined, did not help". → "a remembered piece with the wrong shift value did not help, alone or combined with the right switch; composing two correct pieces was not tested".
2. **"What it shows", bullet 2:** "A piece of a pattern does not transfer here." → "A shift remembered from Z2×Z24 (class −2u) cannot equal Dic12's 24 under any relabelling, and it gave no gain (2 of 11; the pilot had 4 of 7, ratio .59). Sharing the switch alone (D24→Dic12) gave none either."
3. **"Forcing the two pieces together made the search worse."** → "was not better (4 of 11, median ratio 1.39; this comparison is not paired by random numbers, because mode 2 draws extra random numbers)".
4. **"tries rise 2–3× on clean and D24".** This is false for D24 with D24's own memory: median 136 vs 168.5 without memory. → "tries rise 2–3× on clean (218 and 277 vs 101) and with a foreign or random pattern on D24 (525 and 511 vs 169)".
5. **Limit 6:** "(24 is needed, 46 was remembered)". The remembered values were 2, 6, 10, 18, 26, 30, 38 and 46 (all 2 × odd). State the class: "no Z2×Z24 shift can be rescaled to 24, so the partial and composed arms supplied a wrong value by construction". This is the leading explanation, not merely one of two candidates.
6. **Medians of tries without memory:** "Z2×Z24 43,558 (most runs hit the cap)". → "half the runs (10 of 20) hit the cap".
7. **Q8:** add "by medians". Charging each usable memory the full source cost (Z2×Z24 sources solve 11 of 20, about 73,500 tries per usable memory) and using means, Z2×Z24 does not break even by k = 2 (77,000 vs 72,300; *none* is itself understated by the cap). The median source cost (42,094) includes capped failures.
8. **"paired control (same random numbers)":** true for memory vs random memory; add "except composed".
9. **Add to limits:** source seeds 6700–6709 are the X6 switch counted tables (their outcomes were known before registration); random memory is a junk pattern, so the wrong-but-valid controls are the cross pairs.

## Caveats for propagation

* C1. The positive claim holds: the exact whole pattern of a hard table, on a new relabelling, against a junk pattern, paired by random numbers. It shows 11/11 wins at ratio .077 and 17/18 at ratio .030. This is search with near-answer guidance, not learning.
* C2. The negative claim about pieces is confounded. The only shift piece offered was in the wrong value class, and no two correct pieces were composed.
* C3. Composed vs random memory is not paired.
* C4. Q8 rests on medians and is sensitive to source failures and to the cap.
* C5. Source seeds 6700–6709 are not fresh.
* C6. The pilot and the main run disagree on partial transfer (4/7 vs 2/11).

Not run or not checked: none of the packet questions were left unrun. Experiments that would test caveat C2 (composing two correct pieces, or a shift piece of the right class) were outside this review's scope.
