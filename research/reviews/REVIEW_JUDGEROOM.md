# Review of JUDGEROOM (31 December 2026, by an independent Claude)
Programs and logs: [results/JUDGEROOM/review](../../results/JUDGEROOM/review). Same worlds, histories redrawn; my rivals came after the result: exploratory. A find without a judge = 1.

**Verdict.** Registration followed: program unchanged, one run, three HELD by the letter. But the headline of 2 falls, 3 falls as a law, 1 shrinks, and the remark on 17 tests has no support.

## What falls, worst first
1. **"Below the ceiling of all judging" compares unproved with proved finds.** A perfect judge who need not prove either pays only g/p = **.21**; the short check (.35) is dearer in all 12 worlds. With every accepted pair proved afterwards the price is **.793**: .017 better than the experienced judge alone, .118 *above* the ceiling (.675).
2. **Learning the check adds little.** The same judge with 13 fresh random assignments per pair, nothing learned: .388, 3.6% wrong. Learned: .348, 4.1%. No judge, no learning, 20 random assignments: .604, 4.8% wrong, already "below the ceiling". Dropping the proof makes most of the gain.
3. **k + g/p is a floor only for a judge who filters.** One who steers proposing pays k + g = **.465**, whatever p is. Supplied descriptions reach it ("same length + same letters + outer swap": always true). Those finds are mostly trivial, but the engine counts them. Nor is k fixed: 58% of true test pairs are renamed copies of pairs in the other half, and each repeat pays a full proof.
4. **s/(s + n) is neither upper bound nor expectation.** The proof needs a list that stays the same when an unneeded case is left out. Greedy fails: at 300 false pairs the list changed for 25 left-out cases, with 3.7 steps. Slips divided by s/F:
   - engine worlds, 30 to 3,000 false pairs: 1.28 falling to .57;
   - number worlds of size 9: up to 1.9;
   - made worlds, each assignment refuting a random half: up to 4.6;
   - lists forced to double length: errors *fall*; the law says they rise.

   The band .4 to 1.1 was set after practice showed .86, .70, .55. Any constant c from 3.5 to 10 in c/(c + n) passes too. Wrong odds times n stay nearly flat (3.4 to 3.8) while s grows from 4.4 to 7.
5. **The .41 is mostly a silly rival.** Naive at 3 finds is worse than no judge. Against no judge experience saves .144 [.068, .214]; against plain single descriptions .088 [.041, .133] after 3 and **.009 [-.015, .033] after 10**. Fading is nearly built in: both choose from one finite list, and experience weighs 10 against n.

## What holds
- The arithmetic, for filtering judges who prove.
- A small early gain from experience, also against fair rivals.
- The check does not merely memorise: on pairs not in its history slips rise only from .00076 to .00092 after 100 finds.
- The short check loses to the experienced judge with proof once a wrong find costs over about 11 finds (23 proofs).

## Sentences to change
- "and then it is finished: even a perfect judge would leave two thirds" → "a judge that only filters, with full proofs, saves at most a third here."
- "(cannot be beaten by judging)" → "(filtering only, all proved)".
- "Going further took a cheaper check …" → "Giving up proof cut the price to .35 with 4.5% wrong; unlearned random checks came to .39."
- Claim 2: add "not like for like; .79 with proof afterwards."
- Claim 3: add "by a wide band; not a law."
- Strike "whatever p is" and "The lever that is left is the check".
- Strike "That may be one reason why 17 …": no index line gives k, g or b, and three of the 17 are counts that stopped before any test.

**H2, HRLR.** Keep for H2: a filter gains at most the cost of failed checks, so measure that first. Nothing here tests links between topics.

## One next step
Let the learner steer *proposing*, counting only new finds (no renamed copies, no commutativity), all proved, history charged, against the best fixed description.
