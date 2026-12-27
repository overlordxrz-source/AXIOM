# WHY1: where ROOM1's wrong tries go wrong, in the method or in the calculation
*26 December 2026, fixed at 19:28 EET by the commit that adds this file. Asked for by the [owner](../directives/2026-12-26_CONTINUE_ROOM1_THREE_POINTS.md), point 1. At that moment ROOM1 was running (6 tries saved). I had seen of its counted tries only that the first pair, on problem 1, was cut off; nobody had read any text or any mark. **ROOM1 is not changed by this, neither its run nor its rule nor its reading.***

**Question.** ROOM1 counts right numbers. A wrong number can mean two things: the model did not see how the problem works, or it saw it and slipped in the sums. The first is about understanding. The second a calculator could cure.
**Material.** From every problem of ROOM1 that is not easy, at most 3 wrong tries alone and 3 told, and 1 right one of each if there is one, drawn by a fixed lot. Mixed in: 8 planted tries whose fault is known (3 with only a wrong number, 2 with a unit or algebra slip, 3 with a wrong method).
**Two fresh agents sort them,** each two thirds, one third in common. They see problem, rule and try; not whether the try had been given the rule, not our mark, not the true answer. They do **not** name the kind of fault. They write down, as one line of arithmetic:
1. *setup:* the try's own way of solving, with the relations and numbers it uses, all sums done exactly. Nothing is improved. A wrong total or a wrong sine is recomputed, a wrong relation stays wrong.
2. *setup_repaired:* only if there is a slip in units, in copying a number or in solving an equation the try itself wrote down: the same line with that slip undone.
3. *rule_used:* rightly, wrongly, not, or cannot be told. 4. The first sentence that is wrong.

**The program decides** (`experiments/solver/why.py`), by computing the line and comparing it with the answer (2%, whole numbers exactly): **E1** *only the sums:* line 1 gives the right answer. **E2** *a slip a calculator does not cure:* only line 2 does. **M** *method:* neither. A try that was cut off is sorted by what it had set up; without a usable line it is M, and those are counted apart.
**The sorting counts only if** each agent's lines put at least 7 of the 8 planted tries in their place. Agreement on the common third is reported.
**What follows, fixed now.** For each problem the share of E1 among its wrong tries gives an estimate of how many of 8 would be right if every number were computed rightly, *in both arms*, since a calculator helps the model alone as well. A problem "would be usable" if told then reaches 5 of 8 and leads alone by 3.
- **4 or more such problems:** a run with a calculator is written, registered separately and made, before this model is given up. (4 and not 6, because three tries per arm are a rough sample, and the run costs only hours on this Mac.)
- **Fewer than 4:** arithmetic is not what holds this model back in a way that matters here; ROOM1's reading stands with its consequence.

If ROOM1 reads *room* or *room, but costly*, the sorting is reported and decides nothing.
**Tried first on the 24 spare tries of the trial,** with the same planted ones. If the sorting fails there, the instructions may be repaired once; after that they are frozen.

> **Addition, 26 December, 19:31, after the first commit and before any counted result was seen (ROOM1 at 10 tries; I had looked only at the number of lines and the clock).** Found by the advisor and by a small simulation:
> 1. *Four labels, not three.* The first program put tries without a usable line under M, so a cut-off try would have been reported as "not understood". Now **N, cannot be told**, is its own label, kept out of M and E1; cut-off tries are printed apart.
> 2. *The split the owner asked for* is printed as such: **method right, carried out wrongly** = E1 + E2; **method wrong** = M; cannot be told = N or the two sorters disagree. Only E1 speaks for a calculator.
> 3. *Tightened:* "4 or more problems" would come up in up to 45% of cases in a world where the rule does nothing at all, because three tries are few. **New rule: the number of problems where told would lead, minus the number where alone would lead by the same measure, must be 4 or more.** False alarms then about 10% at most (ten worlds, two simulations); a rule that lifts right set-ups from .2 to .5 is still seen in 95%, from .1 to .3 in 56%.
> 4. *What the trigger means:* a calculator run is worth making. **"Arithmetic is the bottleneck" is said only if, besides, more than half of the wrong tries told whose method can be told are E1.** Whether it is *the* bottleneck only the run itself can show.
> 5. The sorters' exact instructions are kept in the repository ([file](../../results/WHY1/INSTRUCTIONS.md)) and frozen after the trial on the spare tries.
> 6. *(19:33, after the trial below)* A line counts as giving the answer within .1%, not 2%: one trial try reached the right number by a wrong way (74.19 for 73.99, .3% off). *A first tightening to .5% was tried and did not catch it.* ROOM1 itself keeps its 2%.
> The forecast for "4 or more" (#379) is scored by the tightened rule.

**What it cannot show.** A right line may be written for a wrong reason. "Understanding" here means: the try set up the right relations between the right quantities; it says nothing about what goes on inside the model. In 15 of the 24 problems the rule is a formula written out, so a right set-up *told* may be copying. A calculator could also change how the model sets things up; this estimate leaves that out.
**The calculator run, only sketched:** the model's own built-in way of calling a tool, the same calculator in both arms, every call counted, the same 24 problems and the same rule for "usable", limits fixed on the spare problems, one control (are calls made and their results really used?). It gets its own registration and its own fresh check.
**Forecasts:** sorting usable on the spare tries .75; at the end, among wrong tries told: M more than half .7, E1 at least a quarter .45; 4 or more problems would be usable with perfect sums .4.

## Trial on the 24 spare tries (26 December, 19:32): the sorting works
([score](../../results/WHY1/spare/score.txt), scored with 2%; with .1% in [score_strict.txt](../../results/WHY1/spare/score_strict.txt): the same table, only that lucky try changes to *method wrong*.) Both sorters put 8 of 8 planted tries in their place, and agree on 24 of 24. Sheets with every line left empty are refused, as they must be. **Instructions frozen as they are.**
|spare tries|method right, carried out wrongly|method wrong|cannot be told|
|---|---|---|---|
|11 wrong ones alone|1|10|0|
|11 wrong ones told|4|6|1|

*Six problems, two tries each: this proves the instrument, not the answer.* Three things to watch: (1) in 7 of the 11 wrong tries told, the rule stood in front of the model and was used wrongly. (2) The slips are elementary: 318 + 96 + 90 + 78 + 18 comes out as 590 instead of 600. (3) **A right number can come from a wrong method:** the only right try alone (problem 25) got within .3% of the answer by a wrong formula. ROOM1 cannot see that; the one right try per problem and arm that is sorted here can, and it is reported.

## Result on ROOM1 (27 December, 00:59): the rule helps the method, but method is still what fails most
([score](../../results/WHY1/room1/score.txt), [sorted 1](../../results/WHY1/room1/sorted_1.json), [2](../../results/WHY1/room1/sorted_2.json).) 154 tries. Both sorters put 8 of 8 planted tries in their place and agree on 47 of 51 common ones; every id returned once, `key.json` not opened. *A blemish:* the system's automatic adviser commented on both drafts once; it saw only the sorter's own chat, and sorter 1 changed two set-ups after it.
|wrong tries sorted|method right, only sums wrong (E1)|method right, slip (E2)|method wrong (M)|cannot be told|
|---|---|---|---|---|
|alone, 72|6|0|**54**|12|
|told, 70|14|13|**36**|7|

1. **By the rule: a calculator run is worth making.** With perfect sums in both arms told would lead on 5 problems (8, 10, 11, 22, 24), alone on 0; limit 4.
2. **"Arithmetic is the bottleneck" may not be said:** E1 is 14 of the 63 told tries that can be told (22%), more than half was asked for.
3. **What we learn:** the rule in hand does change how the problem is set up. The method is right in 27 of 63 wrong tries told against 6 of 60 alone (*own comparison, not planned as a test, three tries per problem*). And even then it is used wrongly in 42 of 70. So this small model has two gaps, one after the other: it often cannot *use* a right rule, and when it can, it often cannot *carry it out*.
4. Right by a wrong method: 1 of 3 right tries alone, 1 of 9 told.
Forecasts: more than half of the wrong told tries are M .70, came true (36 of 70, barely); 4 or more .40, came true (5).

### Added after the independent review (03:20, [review](../reviews/REVIEW_NIGHT2.md))
Confirmed. Problem by problem the method is right more often when told in 11 problems, alone in 3 (sign test p .03). **Weaker than it looked:** the call for a calculator run is close to its limit (5 against 4; problem 22 meets its condition exactly; by the lines of sorter 1 alone 3, no run). 13 of the 27 count only after a sorter undid a slip; without them 14 of 63 against 6 of 60 (p .055). Sorter 1 changed two set-ups after the automatic adviser's comment, and the drafts were not kept.
