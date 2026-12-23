# Prompt for the independent review of LIVE1 and FORESEE (written 23 December 2026 before any outcome existed)
You are an independent scientific reviewer with no shared context. Repository: `/Users/overlord/Projects/AXIOM`. Try to break the result, in either direction. A wrong "no" is as bad as a wrong "yes".

**Read first:** `experiments/loop3/LIVE1.md` and `FORESEE.md` (rules, stamped before the run; the outcome sections were added later), `live1.py`, `live1_stage.sh`, `foresee.py`, `run_tac_used.lean`, `research/reviews/REVIEW_LIVE1_DESIGN.md`, `experiments/loop3/ROOM.md`. Raw data: `results/LOOP3/live1/` (tries, outcomes, bundles).

**Tasks, in this order**
1. *Before reading the outcome sections:* check stamps and file hashes; then compute the arm counts and the fixed contrasts from the raw outcomes **with your own code** (own parser, own rule for "closed", own resampling). Then compare.
2. **Were the rules kept?** Right row of the table? Any wording in the outcome sections stronger than the figures? Anything seen before the stamp and not declared?
3. **Leaks and fairness.** No problem's own proof in its stock; no later fact in a bundle; same places for all arms; rebuild at least 200 bundles per field and arm at full size with your own code. Is "closed" the same for all arms? Do timeouts, order in the file or lane matter?
4. **Repeat with the engine** 60 to 100 tries where arms differ (at most 6 minutes of engine time, one lane).
5. **Other explanations.** For a yes: large files, restated theorems, the solver's own theorems, the leak filter, second-order mixing. For a no: too little power, thin stock, wrong share, bad use of a good memory (compare T). What does the result exclude, and what not?
6. **FORESEE.** Is nearness a signal about memory or about easy problems? Is the switch fair? Does a different cut, or another obvious signal, change the answer (label it exploratory)?
7. **What may be claimed,** in two or three plain sentences each, and what follows for `research/designs/HRLR_LOOP_V4.md`.

**Rules.** Write only `research/reviews/REVIEW_LIVE1_RESULT.md`, early and often. Everything else read-only; git read-only; scratch files in a fresh `mktemp -d` folder; no network; nothing leaves the machine. At most one heavy process at a time, `nice -n 19`, `OMP_NUM_THREADS=1`; no process you did not start may be stopped. Do not read `experiments/loop/SEAL.md` or the appendix of `REVIEW_LOOP_DESIGN.md`. Separate computed, inferred and assumed; say what you could not check. Plain words; main finding first.
