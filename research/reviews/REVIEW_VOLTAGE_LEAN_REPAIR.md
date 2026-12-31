# Review of the Lean part on repairing wrong replies (formal/HRLR/voltage/SpecRepair.lean)
31 December 2026, fresh reviewer, read-only, commit 7a225686. Shortened by the author from the reviewer's report; the numbers are the reviewer's.

**Verdict: pass with corrections.** The four theorems are proved exactly as fixed, no counterexample found. The README misdescribed the note's code and left out some limits. The checker could still be fooled by a malicious proof file; the real one holds no such trick.

## Blind reading (before README, note and proofs)
- The program sees only the panel, the replies and t, never the true walk. It takes the first way of leaving out up to t replies in which every row has *exactly one* solution.
- RepairWorks: not empty, not trivial. VerdictWorks: for true walks only. RepairIsBest: compares only with rules that, on the same fixed panel, name every walk under every set of at most t wrong replies; "best" says nothing about speed, fewer questions, adaptive asking or restricted classes of walks. TriesAtMost: counts tries, not computing; loose (56 against 121 for ten questions, t = 2). Beyond t nothing is claimed.

## Findings
1. The note's code `recover.py` does not grow weights along a tree; it uses the stationary vector and compares flows, checks the panel (when t > 0) and the replies, rejects results that are no walk, names the wrong replies. The tree is in the note's written proof, step 3.
2. Beyond t the result need not be a walk: five labels, all ten questions, t = 1, uniform walk, two replies replaced: one row came out as 7/4, -1/4, 0, -1/4, -1/4, without warning.
3. With `debug.skipKernelTC` and `addDecl` a proof file could give `repair_works` the proof of `True`; the comparison of types and the axiom list stayed clean. `leanexport` with `leanchecker` rejects it and accepts the four real theorems.
4. Wording: conditions missing in RepairIsBest, "can be solved" for "exactly one solution", n >= 3 and two different labels not said, a stale count, the examples show one fixed kind of wrong reply though the theorem covers any.

## Attacks
- At or below t: **7,220 cases, 0 failures.** n = 3 (t = 0, 1, 2, repeated questions), 4 and 5 (t = 1), 6 (t = 0, 1); wrong replies: true ones of another walk, turned, swapped, noise, one number slightly off; rings, paths, sparse walks. Four more at n = 7, t = 2.
- A panel that just fails the cut (n = 5 less one question, t = 1): one lie gives a wrong walk and a wrong verdict. More than t lies on good panels: a wrong walk at n = 5 (two, t = 1) and n = 7 (three, t = 2).
- Verdict against an independent cycle test, n = 4: 75 walks, no disagreement.
- Statements match 51ffe886, which holds no proof; whether a proof existed outside the repository git cannot show. All modules rebuilt; full check passed with the saved output.

**Not checked:** larger n or t, real numbers, running time, `recover.py` by running it, the older theorems beyond the rebuild; "tried on small walks before" cannot be confirmed from the commits.

## What was done (author)
All wording corrections taken over. `check.py` now replays every proof with Lean's separate checker, and the kernel trick is the seventeenth wrong version; it is refused there. Finding 1 and 3 were confirmed by the author before the change.
