# SHELF2: does a link save work at the same quality? (27 December 2026)
*Fixed by the commit that adds this file. No finder result has been looked at, no model has been asked for this test.*
**Nearest tried:** [SHELF1](SHELF1.md) (same world; stopped at step 2: Claude Haiku alone gets 34 of 48 tries right, mostly derived, at about 7,000 written tokens a question), [LOOP1](LOOP1.md) (known laws, 156 of 160 (first given as 155) right alone), E001 (rewriting a problem saved nothing clear), X2b (transfer saved no training steps). **Different now:** the *work* is measured, hidden thinking included, and set against the work without a link.
**Which question:** HRLR, "never done: one run in which a system finds the link itself, throws out a false one and solves something with it"; and the owner's central question, a *more efficient* solution through a structure one already has. **Rivals:** any notes make the solver stop earlier; the solver takes the likeliest note without checking; shared words find the link just as well; reading the whole shelf does as well. **What changes:** *met* → next stage hands over a method, not a number. *Saves, but dear or misleading when nothing fits* → refusing is the wall. *Not met* → a link of this kind has no worth for this solver, and the loop of finder plus ready-made solver is dropped on this shelf.

## Taken over unchanged from SHELF1
The 192 stories and 48 builds, texts of questions and notes, answer form, "right" (within 4%), "a card is taken", the check against leaks, and the finder's step with its limits (*sees the build*, *sees the kind*, *not usable*, *needed*). Only the first is new to be run: `shelf1.py finder`. Not usable → no loop.

## Steps and limits ([program](../../experiments/shelf/shelf2.py))
1. **Finder**, as in SHELF1 step 4.
2. **Which setting.** Haiku alone at *low* effort, the same 12 questions as in SHELF1, 4 draws. At most 1 of 4 right in at least 9 of 12 → **quality** decides, at low effort. Else → **price** decides, at medium effort. No third setting is tried.
3. **Loop.** 48 questions, one per build, 2 draws, four calls of 12 a draw. **Every arm gets the same groups of questions**, clean of leaks for all short lists at once. Arms *five*, *without*, *alone* first; then *by words* and *everything* if the plan's limit allows, else they are left out and that is said.

**Price.** Unit: the call (8 per arm). Work = `output_tokens` in the transcript of the call, hidden thinking included; ratios of arms call by call (geometric mean, 95% range). Share right: builds as units.

|limit|what it rules out|
|---|---|
|*saves*: *five* writes at most .50 of *alone*, range below .75|no saving|
|*good*: *five* is right at most .05 less often than *alone*, range above -.15|cheap and wrong|
|*by the link*: in at least 40% of tries the whole chain is there (right number, true card named, a card of the same kind beside it refused), **and** useless notes do not give the same bargain: *five* writes at most .67 of *without* (range below 1) or is right at least .15 more often (range above 0)|any notes make it stop earlier|
|*unmisled*: *without* is right at most .10 less often than *alone*|misleading connections|
|*cheap*: *without* writes at most 1.25 of *alone*|nothing transfers, and looking costs too much|
**Met:** all five. **Saves work, but dear or misleading when nothing fits:** the first three. **Not met:** else.
**Quality** (only if step 2 says so): the limits of SHELF1 step 5, unchanged. The other of the two readings is printed beside and decides nothing.

**Stated beforehand:** *saves* alone is nearly certain where the finder brings a true card, since copying is cheap; the weight lies on the other four. Reading is not in the price; words read stand beside every arm. A call with any other tool is left out in all arms' group. The small model's own work for the finder (about 5 minutes for 192 stories, once) is not in the price either.
**Tried on made-up solvers** (`fake`): uses links and checks → met; uses links without checking → saves, but misleading; never uses a link → not met; any notes make it stop earlier → not met; weak on foot → decided by quality.
**What it cannot show.** A true relative is the same process in other clothes: a number and a conversion are handed over, not a method. One solver, one world, writers who knew every rule. Nothing about VC.
**Forecasts** (ledger): finder usable .65 (#446), needed .20 (#447), quality decides .35 (#448), met .30 (#449), *cheap* .60 (#450).

## Step 1, 06:56: the finder is **usable (sees the build, by a hair), not needed**
([All steps](../../results/SHELF2/finder.txt).) 192 stories, units 48 builds. Whoever knows only the kind of process has a true relative first in .200 and among five in .736. Step 29: first in .354, that is +.154 [+.076, +.233]; the limit was .15. Among five .854. Shared words: first .276, among five .823; difference among five +.031 [-.032, +.094], so step 29 is *not needed* here: the loop, if met, credits any finder. Seen beside, decided nothing: steps 8 and 15 do a little better at the first card (.39), the vectors built into macOS worse than words (.214). Nearly all of the first five cards are of the right kind (.994 for step 29, .917 for words). Four writers told one program with the same remarks in it, which helps words.

## Step 2, 07:03: **price decides, at medium effort**
([Read](../../results/SHELF2/read_low.txt), [answers](../../results/SHELF2/raw_low.json).) At low effort Haiku alone is still right in 27 of 48 tries; only 3 of 12 questions have at most 1 of 4 right (9 needed). "Low effort" is no fixed budget: the four calls wrote 18,000, 29,000, 60,000 and 70,000 tokens. The two that wrote much were right more often. (Repaired before the reading: the program that matches a transcript to its call; texts are now compared without line breaks. Four calls run side by side instead of three.)

## Step 3, main arms, 07:33: **met, all five limits, but only in the average of the two draws** *(reviewed 07:49: established with caveats, see the end)*
([Read](../../results/SHELF2/read_main.txt), [answers and token counts](../../results/SHELF2/raw_loop.json).) 48 questions, 2 draws, 96 tries an arm, 8 calls an arm, no other tool used, nothing unreadable.
|arm|written tokens a question|work against alone|right|whole chain|a card taken|
|---|---|---|---|---|---|
|**five** (first five by the inner step)|1,664|**.25** [.18, .34]|**.95**|.81|.92|
|**without** (same, true relatives removed)|6,552|1.00 [.73, 1.36]|.77|–|.14|
|**alone**|6,102|1|.79|–|–|

*Saves* yes. *Good* yes: +.16 [+.06, +.25] more often right than alone. *By the link* yes: a quarter of the work of useless notes, .18 more often right. *Unmisled* yes by the average: -.02 ~~[-.10, +.06]~~ *(review: -.23 in the first draw, +.19 in the second; with calls as units [-.22, +.18])*. *Cheap* yes by the figure fixed (1.00), **but shakily**: .68 in the first draw, 1.45 in the second; its range passes 1.25. What useless notes cost is therefore not settled. The other reading, which decides nothing here: met as well (on the 19 builds alone does not always solve: .95 against .47).
**Where a true relative lay among the five (78 of 96), the solver named a true one every time and was right every time**, with false ones of the same kind beside it. Where none lay there (18), it was right in .72 and named a false one in 3.
**In plain words:** ~~for the first time here one run holds the whole chain: a far relative found by a machine's inner order, false ones thrown out, and the question solved with it, for a quarter of the work and more often right.~~ *(Reworded after the review; STUDY1 had found, refused and solved in one run and missed its limit.)* The first run here to meet a limit fixed for the whole chain: the inner order brings a true relative among five, the solver picks it out from false ones and solves the question with it, for a quarter of the written work and more often right. Shared words bring it as well.
**What it is not.** (1) A true relative is the *same* process in another trade; a number and a conversion pass over, no method. (2) The chain was put together by us and the solver was *told* to compare rule by rule; neither machine did this of its own accord. (3) The inner step was not needed (step 1); the arm *by words* will show whether anything is lost without it. (4) Relatives of one build share their fixed numbers (1200 tries, one in four), because they are the same process. (5) One solver, one world, Claude-written stories.

## Step 3, the two other arms, 07:39: **the inner step is not needed: shared words do as well.** ~~reading the whole shelf does better than any finder~~ *(corrected 07:41, see the end: true of quality and of written tokens at twelve questions a reading, the only number run; what reading costs depends on how many share it)*
([Read](../../results/SHELF2/read_loop.txt).) One answer of *by words* came wrapped in the name of the hand-back tool; it was unwrapped, its text not changed; at first its question 1 was still read as wrong (87 of 96 are right, not 86; found by the review, repaired).
|arm|written tokens a question|against alone|right|true card named|read and written together, against alone|
|---|---|---|---|---|---|
|alone|6,102|1|.79|–|1|
|five (inner step)|1,664|.25|.95|.81|.46|
|five by shared words|1,763|.26 [.20, .36]|~~.90~~ .91|.83|.48|
|five without true ones|6,552|1.00|.77|–|1.24|
|**everything** (~~191~~ 180 notes, 23,000 words, twelve questions)|**677**|**.11** [.10, .12]|**1.00**|**1.00**|.64|

*Looked at afterwards:* the last column counts tokens read as well ([count](../../results/SHELF2/look_read_too.txt)); at a fifth of the price for a read token the order is everything .22, five .31, words .33, without 1.11.
**With the whole shelf before it, Claude Haiku named a true relative from another trade in 96 of 96 tries, with twelve near ones about, and was right in all 96.** The finding was done there by the solver itself, in one pass, for about 680 written tokens a question. *Expected* ("everything will do as well or better"), but not that it would be flawless.
**What this teaches.**
1. *A link that hands over the answer up to a conversion can be worth a lot even to a solver that can often do without:* same questions, a quarter to a ninth of the written work, and more often right.
2. *Seeing the link is not the scarce part when both sides lie in view* and the relative is the same process retold. (A program without understanding, by numbers and fixed phrases only, already names a true one in .62 with the whole shelf, .72 among the five; review.) ~~A separate finder in front of the solver gains nothing here; it only hides cards. It can earn its place where the shelf does not fit in view, and there only by bringing the true one among the few it shows: a miss costs the whole walk (right in .44 by words, .72 by step 29, where no true card was brought).~~ *(Withdrawn 07:41, see the end.)*
3. *A proposal, not a result of this run:* an open place for HRLR is what is *not* in view, what a model has once learned and does not call up. Here every relative was laid out before it; that it would fetch one from its own memory was not shown here.

## Corrections, 07:41 (by the fixed rule the verdict stays; see the review below for what it is worth)
1. **What a finder is worth depends on how many questions share one reading of the shelf** ([count](../../results/SHELF2/look_break_even.txt), arithmetic, written tokens taken as unchanged; not run). The shelf is about 40,000 tokens. With a read token at a fifth of a written one: alone 6,144 a question, *five* 1,914, *everything* 8,733 for one question a reading, 2,019 for six, 1,348 for twelve. So for a single question the whole shelf costs more than thinking alone, and it beats the finder from seven questions a reading on (from eighteen, by the review's count nineteen, if all tokens count alike). **A finder has a job where questions come singly or the shelf is long,** as long as the shelf is read anew each time (kept in a cache, the whole shelf could be cheaper even then). What stands is that the *inner step* does not do this job better than shared words.
2. **What useless notes cost is not settled.** All four calls of the first draw lie below *alone*, all four of the second above it, while *alone* itself hardly moved. The eight calls are therefore not independent and the range [.73, 1.36] is too narrow. The fixed figure (1.25) is passed, no more. No calls are added.
3. **A misleading link did harm, and the average hides it:** in *five*, the tank of build 2 took the number of build 0 in both draws and was wrong both times; alone gets it right both times.
4. **Where no true card was brought, the other arms are right less often than alone on the same questions:** *five* .72 against .89 (18 tries), *by words* .44 against .75 (16). Few tries, seen afterwards. Perhaps the solver, busy with copying, thinks less about the rest of the call; that would be a cost of links not measured here.

## Review by a fresh agent, 07:49 ([report](../reviews/REVIEW_SHELF2.md)): **established with caveats**
All rows replay; all 40 token counts equal the transcripts; the main table was recomputed with a program of the reviewer's own.
**Stands, in both draws:** with a true relative among the notes this solver writes about a quarter of the tokens and is right more often; it named a true one in all 254 tries, over all arms, that showed one.
**Must travel with it:**
1. **"Met" exists only in the average.** *Without* against *alone*: first draw .68 of the work and .23 less often right (misses *unmisled*); second draw 1.45 of the work and .19 more often right (misses *cheap*). Each draw alone gives the middle reading. What useless notes do, to work *and* to quality, is open. **So the reading to pass on is: saves work, but may be dear or misleading when nothing fits.**
2. Likeness on the surface alone finds a true one in .72 (*five*) and .62 (*everything*); by lot .33 and .02.
3. A quarter is a mixture: a question with a true card costs some hundred tokens, one without nearly a full walk. A number is copied, no method.
4. Where nothing fits, near notes are refused in 115 of 130 tries, not always.
5. **The solver was not blind:** every call carried this project's general rules and last commit titles; 12 calls of the two later arms saw the result of the main arms there. My fault: results do not belong in commit titles while calls are still to come, and solvers should be asked without the project's frame.
6. 78 tries are 39 questions, 96 are 48; one solver, one world.
