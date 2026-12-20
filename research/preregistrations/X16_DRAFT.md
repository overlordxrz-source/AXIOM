# X16 (DRAFT, not registered, nothing built): what carries over when representation, population and structure change separately?
Written 2026-12-20 after X14 was closed. Proposed by the owner ("independently varying representation, population and underlying structure").

## Question
A network practised correspondences under one population of items, 16 kinds of surface and 256 rules. Which of these can change before the learned ability is lost, and do two changes cost more than the sum of each?

|axis|levels|
|---|---|
|representation|trained kind; unfamiliar family|
|population|practised; changed|
|structure|practised rule; new but close rule; clearly different rule (below 80% agreement); later, a second problem type|

## What X12 and X14 leave open
- Matching gain by changed population: +0.5, +0.7, +2.3, +0.3, +3.3, +6.6 (review of X14, exploratory). One population keeps half the gain, three keep almost none. Unexplained.
- Methods that never practise fall too (Gromov-Wasserstein −10.7), while the network without pairs hardly falls (−1.0). So "it saw only one population" is at most part of the reason.
- With true attributes the rules are as easy as before. The loss is in reading the surfaces.

## A trap to settle on paper first
For a single surface, **a bend of the surface and a change of the population can look the same**: stretching an attribute's scale and crowding the items there give the same readings. With one known population a network can undo the bend. That the two can be exchanged freely is already shown ([X14 note](../foundations/X14_IDENTIFIABILITY.md), section 1: moving the items by σ and bending the surface by σ⁻¹ changes no reading). What is new, and only a conjecture so far, is what follows for a network that describes each surface alone and has practised many populations:
- practice on many populations may *lower* the score on the practised one;
- a network that describes each surface alone may have a ceiling that one reading both surfaces together does not.

**Settled 2026-12-20:** such a limit exists for rule transfer when bends are limited and the populations form a suitable loop ([Result 4](../foundations/X16_POPULATIONS.md)); its size is open.
That is a possible mathematical limit for this architecture. It must be worked out before any training is bought.

## Gates, cheapest first
0. **Free, on the Mac, exploratory.** The saved X14 networks (`true`, `none`, `met`), Gromov-Wasserstein and the true attributes, on every cell of the table above. Spent families only. **Partly done:** X14's reviewer already crossed all 6 changed populations with all 6 seeds for matching on unfamiliar families ([output](../../results/X14/review_scripts/popx.txt)); do not repeat it. Missing: trained kinds under changed populations, the rules near and far, and the conventional methods on the same grid. Output: which axis costs most, and whether losses add.
   *Predictions:* population costs `true` more than unfamiliar families do, in matching (p .65); clearly different rules cost more than new close ones (p .9); the losses of representation and population add up to within 3 points (p .45).
1. **A note on the consequences of the trap above**, with a numerical ceiling: the best possible matching for a reader of one surface and for a reader of both.
2. **Positive control, about 6 trainings:** practice on the changed population itself, `true` and `none`, 3 seeds. **Stop if** matching on that population does not come within 5 points of the level reached on the practised one. Then varied practice cannot be expected to help either.
3. **Main experiment, only if 2 passes:** one population against a new population at every draw, equal steps, `true` and `none`; tested on fresh families *and* fresh populations, written by separate authors after the code is frozen.
4. **Second problem type.** Same surfaces, a task that is not ranking by a rule. The only part that touches the Vagalinski Conjecture.

## Lessons from X14 to build in
- "New rule" is defined by measured agreement on the population used, checked by a test, and the near and far rules are scored separately. X14's registration said 90% where the code did 95%.
- Intervals over seeds *and* families (and populations) for every verdict, the practical one included.
- Matching is also scored in a distance fitted on trained kinds, since plain distance is what training used.
- All populations crossed with all seeds, not one per seed.

## Before registration
Prior art, internal and published (search terms: domain shift, covariate shift in representation alignment, identifiability under a changed source distribution, compositional generalisation over factors). Power simulation. Independent design review. Owner's approval for any cloud run.
