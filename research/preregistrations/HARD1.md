# HARD1: is there a size at which a problem is hard alone and solvable with the right method?
*26 December 2026, 07:19. Frozen by the commit that adds this file; no try has been made on any of these problems. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md). Prior art here: [BARE1](BARE1.md) (12 arrays: 10 of 10 alone); no trial with the method told was found.*

**What it is for.** The [coarse look](../assessments/hrlr/COARSE_LOOK.md) for HRLR needs problems the solver mostly fails alone but could solve with the right view. *This is only that precondition, for one build and one solver. "Told" is the method in plain words in the problem's own language, not a far relative; a pass says nothing for HRLR, a miss nothing against it.*
**Problems.** The build of the sample set (two memory banks, savings and losses) with 24, 40 and 60 arrays, 16 new ones each, [made](../../experiments/hard/hard1.py) before any try: [problems](../../results/HARD1/problems.json). The lines can be drawn without crossing; 4, 6 or 8 regions are odd. Answers from two different exact methods, both equal to brute force in 60 small cases. Taken only if the plain way (biggest numbers first, then improve one array at a time) misses the best and random climbs hit it in at most 10 of 100. *So the problems are chosen against simple shortcuts; the share solved holds for such problems, not for any.*
**Arms.** *Bare:* the question. *Told:* the question and the exact method in ten sentences. Claude Haiku, no tools, thinking only, one try per problem and arm, last line "ANSWER: number".
**Stage 1 (finds the size):** 4 problems each with 24 and 40 arrays, both arms, 16 tries. A size is picked if bare has at most 2 of 4 and told at least 3 of 4; of two, the one with more bare right, then the smaller.
- None picked, and bare has at least 3 of 4 at both sizes: the same with 60 arrays, once.
- None picked otherwise: **size is the wrong knob for this solver.** Then stop; the next knob (less effort, or another solver) needs its own registration.
**Stage 2 (decides):** 12 other problems of that size, both arms, 24 tries. **Usable** if bare has at most 8 of 12 and told at least 5 more than bare. Else **not usable at this size**, and no other size is tried under this rule. Stage 1 does not count here.
**Can it tell?** Same true share in both arms: passes stage 2 in at most 3%. Bare .45, told .90: 68%; bare .30, told .80: 77%; bare .10, told .80: 98%; bare .45, told .70: 26%.
**Beside:** two separate calls, one per size, show a bare problem and ask, without solving, which problems outside computing have the same form. Does the solver already name magnets with mixed couplings (spin glass, Ising)? Then the far relative of the sample set brings it no new *link*, at most a reminder.
**Bad tries.** A try that used a tool, or came back without the last line, is repeated once; the second time it counts as wrong. The transcripts are searched for tool calls. All tries see the start-up text of this project, the same in both arms.
**Forecast:** 24 arrays, bare at least 3 of 4: .60. 40 arrays, bare at most 2 of 4: .65. Stage 1 picks a size: .40. "Usable" in the end: .28. Both side calls name spin glass or Ising: .90.

## Result (26 December 2026, 07:43): no size picked; by the rule, size is the wrong knob for this solver
|arrays|bare|told|
|---|---|---|
|24|3 of 4|4 of 4|
|40|1 of 4|2 of 4|

At 24 the problem is too easy alone; at 40 told has 2 of 4 where 3 were asked for. So stage 2 and the size 60 are **not** run ([tries](../../results/HARD1), score with `experiments/hard/score1.py`; no try used a tool, every one gave a number). Four problems per size are few: this stops the search over sizes, it does *not* show that no good size exists.
**Why, as far as the texts show (read afterwards):** the method was often not used as told. To use it one must first draw the picture from a list of 56 pairs; that is as long and as error-prone as the search it replaces, and told took no fewer tokens than bare (at 24: 23, 40, 40, 66 thousand against 40, 21, 23, 40). *The right view helps only if it makes the work short.* That is a demand on the choice of the build, not of the size.
**Both side calls named the spin glass first.** For this link a far relative could only remind Haiku of what it knows.
**Forecasts:** 24 bare at least 3 (.60) yes; 40 bare at most 2 (.65) yes; a size picked (.40) no; usable (.28) no; side calls (.90) yes.
