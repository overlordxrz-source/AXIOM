# Review of PROPOSE2 (31 December 2026, fresh independent reviewer)
**Verdict: the stop stands, its explanation does not.** The gate failed by its own numbers, and no repair I tried comes near .85. But T was denied traits that S uses, the reading does not say so, and once given them a trained network does beat S (.961 [.935, .989] on practice). So "a well-fed learner found nothing worth having beyond a rule" is wrong. What holds: *it found too little for this gate, about 4% on S where 15% was asked.*

All my runs: practice worlds 0-119, summed bill, intervals from drawing worlds again (10,000 times). No rule or learner was run on the check worlds; there I only recomputed `check.npy`. About 51 minutes of computing, 6 processes. Scripts in %TEMP%\rev2, not kept.

## 1. Was the stop fair to the learner? Not quite, but it does not turn the gate
**The handicap.** The amendment promised a learner that "sees everything S uses". That was true of the first S. S was then hunted again with the learner's logs in hand, while "T stays as it is". From `learner2.py` against `simple3.py`:
- *Sign* (a partner is known, for terms of two operations): T does not see it. It sees only the stricter form, partner already in a drawer (`mine`).
- *Still open*: not seen. T has the size of the term's class and shares per operation, not the count for the term.
- *Work left*: only partly seen (depth of the term and of its two halves, not of the parts inside a half).
- S's success by set of operations and by left and right half, and the count of agreeing drawers: not seen.

|practice worlds, summed bill|of S|
|---|---|
|T as in the gate (my rerun equals `noleak_practice.npy` world by world)|1.008 [.981, 1.037]|
|T, forecasts renewed after every 5 terms / every term instead of 60|1.010 / 1.004|
|T, three-letter terms made to wait for the sign, no retraining|.988 [.960, 1.018]|
|T's chance of a hit x S's open / work, no retraining|1.000 [.971, 1.033]|
|small new net A, T's own traits, 720 worlds (40000-40719)|1.071 [1.043, 1.104]|
|small new net B, same rows plus S's 12 traits|1.034 [1.002, 1.070]; B/A .966 [.945, .988]|
|C: T trained further on 280 worlds (41000-41279), own traits (control)|1.010 [.980, 1.045]|
|**D: the same, plus S's 12 traits**|**.961 [.935, .989]**; D/C .951 [.932, .967]; D/rule 1 .900 [.867, .931]|

- The traits are worth 3 to 5%, in both pairs. The lower end of the best one (.935) is still far above .85.
- These are scaled-down trainings, one seed each. C and D were added after I had seen A and B. D had no setting chosen by me; the gain weight 1 it inherits was chosen on these same worlds, and so was S. D is not confirmed on fresh worlds.
- No bug found in T. Stale forecasts cost nothing. The leak is really gone: `policy3` never reads `w.known()` or `w.goal`.

## 2. The bill
- **Same for both arms, laws sound.** After every run in the table each merged pair truly agrees (all 120 worlds). 95% is reached honestly; none failed to finish. Neither S nor T reads w.V, w.true, w.goal, w.A or w.known(); `w.goal` only entered T's training labels, which is allowed.
- **"Pays each once" is not quite true.** (a) A part without z inside a three-letter term is still charged m³, not m². (b) A three-letter term settled within the first m² assignments is compared in six namings but charged for one. Mending (a) lowers S's bill by 7.7%; mending both, by 5.9%.
- **No effect on the verdict:** T/S is 1.003 [.976, 1.033] with (a) mended, 1.006 [.978, 1.038] with both.

## 3. The table and the order of events
- Recomputed from `check.npy` with another random seed: T/S 1.021 [.996, 1.047]; rule 1 1.058 [1.031, 1.094]; earlier S 1.340 [1.269, 1.426]; T/rule 1 .964 [.927, .997]. All as printed. Leaving out any one world keeps T/S between 1.016 and 1.024. The hardest 30 worlds carry 69% of the sum.
- **Order is clean.** S and `check.py` were committed 08:48:56, `check.npy` was written 08:51:51, and the run took 166 s.
- **The switch of S was legitimate:** announced in the commit of 08:03, made before the check worlds were opened, and it could only make the gate harder. It breaks the two-sentence limit, which is disclosed. The registered limit points to rule 1, and with rule 1 the gate fails too (.964, upper end .996). So the verdict does not hang on the switch; the size of the miss does.
- **Missing:** the registration promised the floor "told the best laws" beside the result. The reading gives another number (S without its useless terms, .661) and does not say the floor was left out.

## 4. Sentences that claim too much
1. *"Here a well-fed learner found nothing worth having beyond a rule that can be written down."* -> "This learner, which did not see three things the rule uses, came out level with the rule. Given them, a further-trained copy cost .96 [.94, .99] of the rule on practice worlds (review): something, but far from the 15% asked."
2. *"So a test of learning to propose in these worlds would show little, whichever way it came out."* -> "So we do not run the full test: the gain we could show with this kind of learner is likely to be small. A third of S's bill is still open in hindsight, so this is not a statement about these worlds."
3. *"In the typical world T is a little cheaper than S (.976; cheaper in 66 of 120)."* -> "In the typical world no difference shows (.976 [.93, 1.03]; cheaper in 66 of 120)."
4. *"S, best untrained rule"* -> "S, the best of about 250 untrained rules tried in the second hunt".
5. *"the first learner was denied a trait the rule used"* -> add: "and so was the final one: when S was replaced, T was not given S's new traits (sign, still open, full work left)."

## 5. Worth keeping
- **The learner found the room first.** About 90 hand-tried rules gave the first S (hunted under the old bill). T, trained without the ideas of the second hunt, cost .762 of it on fresh worlds. A second hunt of 247 trials, with T's logs in hand, was needed to draw level.
- **Rule and learner add up.** Hand-found traits plus training beat either alone (D against S, C and rule 1). If this line is taken up again, that is the thing to register: fresh worlds, D against S, with the expected size about 4%, not 15%.
- The three ideas themselves (sign, still open, work left) are cheap, need no training and carry most of the gain.
