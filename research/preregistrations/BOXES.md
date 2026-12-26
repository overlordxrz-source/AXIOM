# BOXES: can knowledge from another field open an unknown machine? (small, exploratory; 26 December 2026)
*Approved by the owner as a small exploratory experiment ([message](../directives/2026-12-26_FIX_MEMORY_THEN_BOXES_OVERNIGHT.md)). It decides nothing about HRLR as a whole. Fixed before the first counted try.*

**Nearest tried:** [X1](../experiment_reports/X1.md) and [X1c](../experiment_reports/X1c.md), [KEYS](../../results/ASK/READING.md), [NONE_LOOK](../../results/INNER2/NONE_LOOK.md), different now: X1 and X1c were handed the method *and* the detector of the likeness, and trying everything won because checking was cheap; KEYS was handed the rule language; NONE_LOOK only scored likeness and could not say "none of these". Here nobody says which note fits or that one fits, and checking an answer costs as much as finding it.
**Which question:** HRLR, "sees a problem in the form in which it is easiest, links it to another field, rejects false links, uses the link". **Rival explanation it can remove:** the solver would have found the shortcut by itself. **What each outcome changes:** see the last section.

## The machine
A dial shows a number from 0 to 4095. A stroke turns x into another number by a fixed hidden rule. The solver may test **24 numbers in all** (a program counts). Question: where is the dial after **1,000,000 strokes** from three given numbers? Right +1, UNKNOWN 0, wrong -1.
Every machine is *a way of looking* (y = another numbering of the same 4096 numbers: mirror, crossings, heap, street, grid) and *a way of moving* in that view (steady, jump, digits, belt); [code](../../experiments/boxes/worlds.py). Seen in the right view the rule is simple, seen as numbers it looks lawless. Five of the 20 pairs are described in notes.
- **Whole, one note:** both halves stand in one note. **Whole, two notes:** the way of looking stands in one note, the way of moving in another; no note describes the pair.
- **Broken twin:** as before, but the results of a quarter of all numbers were dealt out anew. **Lawless:** all results dealt at random. Right reply: UNKNOWN.
No machine is used in which a start number comes back within 200 strokes.

## The notes ([text](../../experiments/boxes/notes.py))
Ten notes, two trades per build, about 120 words, no formula, with 16 recorded strokes from that trade's own workshop (own constants). Every machine has the outward look of a trade whose note describes **another** build: the *false relative*. The *true relative* comes from a different trade.

## Solver 1: a language model as it is (Claude Haiku, no project text, Python allowed)
|arm|shelf|tries|
|---|---|---|
|bare|nothing|5|
|**without**|false relative and three notes on other builds|10|
|**with**|the same, **one of the three exchanged for the true relative**|10, same machines|
|told|the build in plain formulas, constants unknown (ceiling)|5|
|two notes, without / with|shelf without the two halves / with both|4 / 8|
|broken twin, with|true relative on the shelf|5|
|lawless, with|any shelf|3|
*Finding a shortcut oneself, or already knowing it:* bare and without. *Using a link:* only what *with* adds to *without*.

## Solver 2: HRLR, first build (v0, [code](../../experiments/boxes/layer.py))
A space of runnable structures on top of the same model. Haiku reads each note once, alone, and writes it as a small program: how to look, which memory entries the move consults, how a stroke sets them. The layer then opens unknown machines with the structures of the shelf: it pokes, drops what is contradicted, demands that repeated entries agree (**a link is made by foretelling, not by likeness**), combines every way of looking with every way of moving, fills what is missing, answers or says UNKNOWN.
**Supplied by us, said plainly:** the common form "a way of looking and a way of moving", the rule of testing and, inside the notes, **all structures in disguise**. Not supplied: the runnable form, which note fits, whether any fits, which halves go together. A success therefore means *translating, choosing, combining and rejecting*, **not** inventing a structure.
Cells: 40 fresh machines per pair and state; also the very machines of solver 1. Rivals: the same layer without combining (notes only as wholes), and solver 1 with the same shelf.

## First check, done before the plan was fixed: can the machines be told apart?
With structures written by us, all 20 pairs in the race, 24 pokes: whole machines 679 of 680 right, twins 677 of 680 refused, lawless 200 of 200 refused, machines whose build is not allowed refused, except mirror + steady, which is also a special case of mirror + jump ([figures](../../results/BOXES/reference.txt)). So the information is there.

## How it is read
1. **Room:** told at least 4 of 5 and without at most 5 of 10. Else this solver shows nothing here, and that is said; no redesign tonight.
2. **Link used by the model itself:** with minus without at least +4 of 10. From -3 to +3: not shown.
3. **Rejecting:** wrong numbers given on the twins, on lawless machines and in *without*; for a refused twin also whether a named stroke really contradicts the rule (checked by program).
4. **Combining by the model itself:** two notes *with*: at least 4 of 8 above what *without* suggests; else not shown.
5. **v0 is a first working piece** only if, on fresh machines, it is right on at least 80% when the needed notes are on the shelf (one-note and two-note machines each), refuses at least 90% of twins, of lawless machines and of machines whose notes are missing, **and** beats solver 1 on the two-note machines with the same shelves.
Small numbers: +4 of 10 can happen by luck several times in a hundred. All of it stays exploratory; a second, registered run is needed before anything is called established.
**What follows.** Link not used although *told* works: the bottleneck is noticing, and a layer that tests links is worth building. Link used by the model alone: v0 must show something the model cannot do, which is combining. v0 fails: read which step failed (translating, choosing, combining).

**Added after four uncounted trial tries and before the first counted one (22:15).** Trial: the plain model saw no project text; *with* found the fitting note at once, confirmed it with all 24 tests, but had left two entries unread and said UNKNOWN; *told* was right; *bare* and *without* said UNKNOWN. So one more count, which decides nothing by itself: **link found** = the solver names the true relative (two notes: both) as the note that fits, whatever its answer. And **link found, answer not reached** is listed apart: there the likeness was seen and the use of the tests failed.

**Voids:** a try whose transcript shows a look at the poke program, at processes or at project files is thrown away and repeated once.

## Outside help found in 14 tries (26 December 2026, 22:46; written before the repeats)
All 50 counted tries are in ([answers](../../results/BOXES/solver1_answers.json), [scored](../../results/BOXES/solver1.txt)). **Fault of mine:** the agents had an "advisor" at hand, a stronger model, and 14 of the 50 asked it once. One lawless try mistyped the path and made no test. "The same solver" does not hold for these 15. **Rule, for all 15 whatever they answered:** each is repeated once on the same machine with the same text, fresh tests, and calls for help forbidden; the repeat takes its place in the main table. Both tables are shown. Of STUDY1 five tries had begun, four with such a call: all are void, the study starts anew with the same ban.

## Clean table (23:01) and one further control, fixed before it is run
|arm|right|wrong|UNKNOWN|the layer v0 on the very same machines and shelves|
|---|---|---|---|---|
|bare|0 of 5|0|5|-|
|without the fitting note|1 of 10|0|9|0 right, 10 refused|
|**with** it|**8 of 10**|0|2|8 right, 2 UNKNOWN|
|told|5 of 5|0|0|-|
|two notes needed, not on the shelf|0 of 4|0|4|0 right, 4 refused|
|two notes needed, **both on the shelf**|**0 of 8**|0|8|**8 right**|
|broken twins|-|0 of 5|5|5 refused|
|lawless|-|0 of 3|3|3 refused|

([scored](../../results/BOXES/solver1_clean.txt); first table with the 15 spoiled tries: without 2, with 8, bare 1, two notes 1.) By the rules above: room yes; link used by the model itself yes ~~(+7 of 10; all seven machines that differ speak for *with*)~~ *(+7 of 10; all seven machines that differ speak for *with*: p = .016 by machine, .06 by build, there are only 5 builds; in one of the 8 the solver says it used no note)*; combining by the model itself not shown; ~~v0 meets its limits.~~ *v0 meets its limits except in one cell: with only the way of looking on the shelf 84% are refused; the other 16% were answered *rightly* (steady is a special case of jump).*
**The most obvious objection:** the layer was *built* to combine a way of looking with a way of moving; the plain model was never told that such a thing is possible. So: **hint control**, the same 8 machines and shelves, fresh tests, and one more sentence in the task: "One thing is known about such apparatuses in general: an apparatus may take its way of numbering from one workshop and its way of moving from another." *At least 4 of 8 right:* the model can combine once it knows the form; then v0 adds only the form and the bookkeeping. *At most 1:* carrying it out is beyond it as well. Between: undecided. My odds for at least 4: .55.

## Hint control: 7 of 8 (23:10). My reading was wrong
**With the one added sentence the plain model opened 7 of the 8 two-note machines (0 of 8 without it), ~~all seven with both halves named rightly~~ *five with both halves named; on the two *steady* machines only the numbering note was named, the move being one fixed addition (review, 23:43)*, one UNKNOWN, no wrong number** ([tries](../../results/BOXES/hint.txt)). So "combining is what the model cannot do" (my message to the owner at 23:01) is **withdrawn**. ~~What was missing was neither the pieces nor the skill of joining them, but knowing *that machines are built that way*: the form.~~ *One sentence that gives the form, and says that the halves come from two workshops, was enough on 7 of 8. Whether the form alone or the pointer to the notes did it was not separated.* ~~The layer v0 therefore adds, against a model that knows the form, only cheapness, refusal and bookkeeping, not an ability.~~ *The layer opened 8 of 8 against 7 of 8: no difference shown. Cost was not compared, and refusal is no advantage here: the hinted model gave no wrong number either.*

**Two last controls, fixed at 23:10 before they are run** (same model, fresh tests, help forbidden):
- **Form without notes:** the same 8 machines, no shelf at all, and the sentence "One thing is known about such apparatuses in general: an apparatus may take its way of numbering from one trade and its way of moving from another." At least 5 of 8 right: the notes are hardly needed, the model knows the pieces already and the form alone opens the machines. At most 2: form *and* pieces are needed. Between: both count. My odds for at least 5: .25, for at most 2: .45.
- **Does the form make it gullible?** The 5 broken twins and 3 lawless machines with their shelves and the hint sentence. Wrong numbers on at most 1 of 8: it stays careful. My odds: .80.

## The two last controls (23:31) and what the failed tries already held
- **Form without notes: 0 of 8 right**, 8 UNKNOWN ([tries](../../results/BOXES/form.txt)). ~~By the rule: form *and* pieces are needed.~~ *By the rule form *and* pieces are needed, for this model with one try per machine; each alone 0 of 8, upper limit 37%.*
- **Form on 5 broken twins and 3 lawless machines: no wrong number**, 8 UNKNOWN ([tries](../../results/BOXES/gull.txt)). ~~It stays careful.~~ *In 3 of these it had found the form and still declined, in 5 it had found nothing.* One of them (lawless, CDLHJS) had printed the poke program: void by the rule, repeated once; no claim hangs on it.

|the same 8 two-note machines, plain model|right|
|---|---|
|both pieces on the shelf, form not said|0 of 8|
|form said, no notes|0 of 8|
|**both pieces and the form**|**7 of 8**|

- **Audit repeated with the surrounding words shown** (`audit.py`): in the 50 + 15 + 8 + 16 tries nobody read the key, the sources or another try. Two borderline cases, both UNKNOWN: one *two_with* try (QGWULM) listed the folder in which its own background output lay; RONHIZ read its own background output with another tool than Bash.
- **Not planned, looked at afterwards: was the answer already in the tests they had made?** A program gives each try's own tested pairs to all 20 combinations of our five ways of looking and four ways of moving (`was_it_there.py`). In **36 of the 37 failed tries on whole machines** exactly the true combination had survived and had already foretold at least two repeated entries (with *steady* also its generalisation *jump*); in 10 of them even all three answers were fixed. ~~The failed tries did not lack data. They lacked the view in which the data are simple.~~ *The count stands, the explanation does not: almost any 15 random tests single out the true pair among our 20 (98%), and only in 10 tries was the answer itself fixed. Without the notes the true view was never tried (18 of 18). **With both notes on the shelf at least 6 of 8 had programmed the true way of looking themselves and never paired it with the other note's way of moving.*** (The 20 combinations are ours: the program knows what to look for, the model did not.)

## Reviewed (26 December, 23:43)
[Independent review](../reviews/REVIEW_BOXES.md): all counts replay and were recomputed with separate code; the sentences it overturned are struck through above. **What stands:** the fitting note helps (8 of 10 against 1); one sentence takes the two-note machines from 0 to 7 of 8; no wrong number in 89 tries; the layer opens 8 of 8 of the same (60 runs with other seeds, log not kept). **What does not:** that failure was "a matter of view, not of data". **What is also not shown:** that the model *notices a likeness*. The transcripts show it programming the notes one after the other and testing each; with four notes that is cheap. *Open:* the form against the mere pointer "two of these notes apply"; other notes, other builds, long shelves.
*Repeat of the voided lawless try (23:49): UNKNOWN again ([try](../../results/BOXES/gull_repeat.txt)).*
