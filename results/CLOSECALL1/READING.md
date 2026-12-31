# CLOSECALL1: reading, corrected after [review](../../research/reviews/REVIEW_CLOSECALL1.md) (31 December 2026)
**This line of tests rests.** The verdicts stand; several of my sentences went too far and are struck through.
Registration: [CLOSECALL1.md](../../research/preregistrations/CLOSECALL1.md). Raw: [test.log](test.log), [practice.log](practice.log), [made_up.log](made_up.log), [build.log](build.log) (file counts, sums of the two data files, which are not in the repository).

**In one line:** knowing how close each race is would save 19% of the bill; what a file looks like ranks closeness weakly across kinds (correlation about .4, .28 inside kinds), too weakly to save 1% of the bill or anything measurable in close files. ~~It tells next to nothing of it, and nothing about the hopeless calls.~~

|question (price 10⁻³, six races, 15 kinds)|saves|of it in close files|verdict|
|---|---|---|---|
|1. look, learned on **other** kinds|+0.2% [-0.5, +0.8]|0.0 [-0.1, +0.2]|**FAILED**|
|2. look, own kind among the training files ~~known~~|+1.4% [+0.7, +2.3]|0.1 [-0.1, +0.2]|**OPEN** (saves, but not in close files)|
|3. hopeless calls, within question 2||0.1 [-0.1, +0.2]|**FAILED**|
|*for comparison:* size of d told exactly|+18.9% [+16.7, +20.9]|7.3 [5.9, 8.6]||

At prices 10⁻² and 10⁻⁴ question 1 gives -0.7% and +0.6% [+0.2, +1.0].

**Reading.**
- ~~The paper result holds on real distributions.~~ Put into the same calculation, real distributions of d give a similar figure: 19%, or 15 to 17% against a rival who knows the true mix. This does not test the paper result. It is also out of reach: |d| comes from 200 places, and a sign as good as a second 200 saves 9.9%.
- What these traits carry between kinds is worth less than 1% here. No support for VC: the registered prediction, a saving of at least 1%, failed. ~~Its prediction failed in this material~~ says too much: this judge also says FAILED in made-up worlds with weak shared structure (3 of 3 at correlation .37, and HELD in 0 of 3 at .55), so it does not show that none exists.
- **How firm is the no?** The bill figures were repeated with the reviewer's own program. Three other learners in six versions save 0.0 to 0.6% across kinds, nothing in close files. But FAILED sits near its edge: with the handicap at 40% or 60% instead of the median it would read OPEN (+1.3, +2.5%), and OPEN without near-copies (+0.6%). Never HELD, since nothing is saved in close files.
- With the own kind among the training files, the little that is saved comes from *clear* races; without near-copies it falls from 1.4 to 0.9%. Simply being told the kind (its mix, side included) saves 20.8%, and the look then adds 3.4%, 0.4 of it in close files.

**Seen beside, not registered as a question:** the same look, asked **who wins**, does carry over: +10.8% [+6.0, +16.3], 1.3 [0.7, 2.0] of it in close files. All of it comes from two races, sort (+34%) and repeat (+34%); in pack it does harm (-6%). Explained in review: both races count repeated numbers (their d correlates .91), and the commonest letter's share alone does as well. Running the race itself on the four looked-at places would save 24.2%. ~~To be explained before it means anything.~~ No evidence for VC.

**When to come back.** A sign must foretell |d| to about .15 to save 5%, with under 2 of that in close files. Without such a sign in hand, not.

**Forecasts:** 1 FAILED (.75) came true. 2 OPEN (.35; I had HELD at .40). 3 FAILED (.68) came true. Exact size 17 to 23% (.7) came true.
