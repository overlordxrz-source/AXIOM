# LOOP1: find a far relative, throw out the false ones, solve with it. Part 1: is there room? (27 December 2026)
*Fixed at 03:17 by the commit that adds this file. No question written, no try made.*
**Nearest tried:** [INNER5](INNER5.md) (finding only: yes; since 03:21 reviewed, with caveats: many question texts hint at the law), [ROOM1](ROOM1.md) (rule told to the 3B model: solver too weak), BARE1 (Haiku alone 10 of 10, one problem), HARD1 (one kind of problem), BOXES and CHAIN1 (made-up machines; all notes tried, or a complete list). **Different now:** natural laws; not the rule but a *relative from another field*; found by the inside of a model among about 190; a solver on a short budget.
**Which question:** HRLR, the line "never done": one run in which a system finds the link, throws out a false one and solves something with it. **Rival explanations:** the solver knows it anyway; any text helps; reading everything does as well. [Whole design](../ideas/2026-12-27_LOOP1_draft.md).
**What part 1 changes.** *Room* → part 2, the loop, is registered with fresh draws. *No room because alone solves it* → natural laws are finished as a testing ground for this solver, the next world is made up. *No room because the relative does not help* → translation is the wall; no finder is built further before that is understood.

## Part 1
1. **Situations:** one per law by lot (seed 20261227), blind to its place in any order; needs a relative in another field; INNER5's marked ones excluded: [drawn](../../results/LOOP1/drawn.json).
2. **Questions:** two fresh agents write for each a question with numbers whose one right number needs the law; it may neither state the law nor hint at it. They may drop laws without such a number. A program computes the answer. Two other fresh agents get question and law and compute it themselves. Kept: both agree within 1%, and the checker finds nothing missing, ambiguous or given away. No repairs.
3. **Alone:** Claude Haiku, no tools, at most 40 words of working per question, about 12 questions a call, never two of one law, same effort setting in all arms; four draws, order of questions by lot each time. Right = within 2%.
4. **Relative told:** for each question with at most 1 of 4 right, *one* card: the result in another field (relative by lot), in that field's words, with formula, naming no other field. Same solver, same budget, four draws; the card stands with its question and is called "a result from another field that may or may not carry over".
5. **A question has room** if alone gets at most 1 of 4 and the relative at least 3 of 4.

|questions with room (all from different laws)|then|
|---|---|
|12 or more|part 2|
|6 to 11|once: a second situation for every kept law, same steps; then 12 together or no room|
|fewer than 6|no room; stop for tonight|
The reason is read off as well: *alone too strong* if more than two thirds of the kept questions are solved in at least 2 of 4; *relative does not help* if it rescues fewer than a third of those alone fails.

**Already known for part 2** ([count](../../results/LOOP1/share.txt), totals only): a true relative is among the first five in .71 (step 29), .46 (shared words), .08 (blind). Finder's input stays INNER5's text, not the question with numbers. **Deciding pair planned there:** first five by step 29 against the same list without the true relatives, next ones moved up. "All cards at once" is expected to do as well as the loop: seeing pays only when the list is too long to read.
**Cannot be shown:** that Haiku would not solve it with more time; that laws, situations and texts would look the same if people had written them.
**Forecasts** (ledger): 12 or more at the first go .22; 6 to 11 .33; fewer than 6 .45; if fewer than 6, then mainly because alone is too strong .75; relative rescues at least a third of what alone fails .80.

## Result of part 1 (03:26): **no room. Haiku alone is far too strong**
([Read](../../results/LOOP1/read_alone.txt).) 40 of 48 questions kept: 5 thrown out by the checkers, 3 dropped by the writers. **Alone, on about 14 *shown* words of working a question, Claude Haiku is right in ~~155~~ 156 of 160 tries *(added 27 December, 06:48: hidden thinking was not limited; the 12 calls wrote 4,000 to 6,800 tokens each, about 420 a question, hidden ones included)*; 39 of 40 questions at least 3 times of 4.** One question is left with at most 1 of 4, and there only the sign is wrong (asked: by how many points does it fall; answered: -30.1). Fewer than 6 → no room, by the table. Cards were not written: one question cannot become six. No tool used for calculating; 12 calls, all alike in setting.
**The reason, by the rule:** alone too strong (39 of 40, limit two thirds).
**What it teaches.**
1. ~~For science that has been written down, this solver needs no link. It has each law already in the field of the question, also for the 19 laws whose *link* nobody was known to state.~~ *(too much)* **On these 40 questions, written from the law as exercises and with hidden thinking left free, this solver needs no link.** That includes the 16 kept questions on laws whose *link* nobody was known to state. Some answers name the law, others compute from the situation; the hidden thinking is not stored. A link between two known places saves nothing if you can walk to both.
2. So neither "can it use a relative from another field" nor HRLR is tested here, for or against. "Unfamiliar problem" has to mean *unfamiliar to the solver*, not to us. ~~A test on known laws can show finding, never the use of a find.~~ *(Too general: harder questions, another solver or a budget that really is short were not tried.)*
3. The two solvers at hand stand on either side: the 3B model fails even with the rule (ROOM1), Haiku answers 156 of 160 of these. Natural laws are finished as a testing ground for the loop with these two.
**By the rule:** stop tonight; the next world is made up: nobody can have read its laws.
Forecasts: fewer than 6 (.45) came true, and for the expected reason (.75); 12 or more .22 and 6 to 11 .33 did not; "a relative rescues a third" not run.
**Reviewed by a fresh agent, 27 December ([review](../reviews/REVIEW_MORNING.md)):** "no room" established with caveats: not under a budget that really is short (about 416 written tokens a try); exercise-like questions.
