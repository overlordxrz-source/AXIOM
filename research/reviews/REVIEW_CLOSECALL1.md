# Review of CLOSECALL1 (31 December 2026, fresh agent)
Programs, logs: `results/CLOSECALL1/review/`. All of it was tried after the result, on the same files: it cannot turn a verdict round, only show how hard the "no" is.

**Verdict.** Registration followed; FAILED / OPEN / FAILED stand. The practical "no" is solid. "Tells next to nothing" is false.

## What falls, most serious first
1. **The traits do foretell closeness across kinds; it is worth little.** Learned on other kinds only, they rank |d| with correlation .43 over all files, .28 [.21, .35] inside kinds (own kind in training: .75, .36). Three other learners in six versions, with finer beliefs, save 0.0 to 0.6% (best +0.6 [+0.1, +1.2]; close files 0.0).
2. **The judge is blunt.** In made-up worlds where all kinds *share* what makes races close, it says FAILED 3 of 3 at correlation .37, HELD 0 of 3 at .55, 2 of 3 at .71. FAILED therefore does not mean "no shared structure". Of a planted sign with error .05 it uses 7.6%, finer beliefs 11.2%.
3. **FAILED is not safe at its edge.** Handicap at 40% or 60% instead of the median: +1.3 [+0.6, +2.0], +2.5 [+1.6, +3.7], both OPEN. Without near-copies: +0.6 [0.0, +1.3], OPEN. The ranges do not refit the plans; refitting without one kind gives -0.3 to +1.1%, jackknife error 1.5 points (rough). None saves in close files, so none is HELD.
4. **"Own kind known" is misnamed.** Nobody is told the kind; it is only among the training files. A rival who is told it saves 20.8% before any look; the look then adds +3.4% [+1.8, +5.4], in close files +0.4 [+0.1, +0.8].
5. **"Who wins carries over" is one simple fact counted twice.** d in sort and repeat correlates .91. One trait, the commonest letter's share, beats all 25 (+40, +37% against +34, +34%; picked afterwards). Counting equal numbers alone names a piece's winner in 74% (sort) and 81% (repeat). The look is free: running the race itself on those four places saves 24.2% on average against 10.8%.

## What holds
- **The bill.** My own program gives the same bills. No plan reaches 200 tries at 10⁻³, so drawing with replacement is harmless; so is the flat 5%.
- **18.9%** is partly a weak rival: 15.5 to 17.4% against one who knows the true mix, but 31% against one who knows the kind. It is out of reach: |d| comes from 200 places, and a second 200 would miss by up to .07; a sign that good saves 9.9%.
- **Question 3.** Nobody comes near 1%. Exact size gives 7.3.
- **Handicap.** Even overall, not within kinds: in a third to a half of them one way wins over 90% of files.
- **Copies.** Few between kinds (descriptions 6%). Within: licences 96%, descriptions 62%, letters 57%, setup 46% share over half their content with another file. Without them question 2 falls from 1.4 to 0.9%.

## Changes to READING.md
- "tells next to nothing of it, and nothing about the hopeless calls" → "ranks closeness weakly across kinds (correlation about .4), too weakly to save 1% of the bill or anything measurable in close files"
- "The paper result holds on real distributions" → "Put into the same calculation, real distributions of d give a similar figure: 19%, or 15 to 17% against a rival who knows the true mix. This does not test the paper result"
- "These traits do not carry it from one kind of file to another." → "What these traits carry between kinds is worth less than 1% here."
- "its prediction (...) failed in this material" → "the registered prediction, a saving of at least 1%, failed; this judge also fails worlds with weak shared structure, so it does not show that none exists"
- "own kind known" → "own kind among the training files"
- "To be explained before it means anything: ..." → "Explained in review: both races count repeated numbers. No evidence for VC."

## Another step?
No. A sign must foretell |d| to about .15 to save 5%, with under 2 of that in close files.
