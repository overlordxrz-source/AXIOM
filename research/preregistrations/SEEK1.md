# SEEK1: all pieces are there and the solver does not join them. Does it only fail to *look*, or can it not *find*? (registered 27 December 2026, 18:55, before any try; exploratory, 8 machines)
**Fundamental question:** HRLR, second capability ([owner and Astra, 18:50](../directives/2026-12-27_KNOWN_PIECES_UNKNOWN_LINK.md)): "A solver could know every individual fact necessary to solve a problem and still fail because it cannot discover their composition."
**Nearest tried:** [BOXES](BOXES.md): 8 machines, both needed notes on the shelf: 0 of 8; one sentence giving the *form* ("may take its way of numbering from one workshop and its way of moving from another"): 7 of 8; form without notes: 0 of 8. In at least 6 of the 8 failures the solver had programmed the right way of looking itself and never paired it with the other note. [FORM1](FORM1.md): the form *shown* once: 3 of 16. **Left open there:** "the form against the mere pointer". **Different now:** the sentence says nothing about the sort of link.
**Competing explanations:** (1) it can find the link and does not think of looking; (2) it looks only if it knows that there is one; (3) it cannot find it unless told what sort of link it is; (4) any push to go on would do.

## Run
Same 8 machines, shelves, task text, solver (Claude Haiku, agent type Explore, no help allowed) and 24 fresh tests each; one try a machine. One sentence is added at the end:
|arm|sentence|when run|
|---|---|---|
|*habit*|"General advice: if no single note fits, do not stop there. Ask what each note could contribute, and whether notes belong together in a way that nobody has pointed out."|first|
|*placebo*|"General advice: if no single note fits, do not stop there. Go through your calculations once more, and look for slips and for things you may have overlooked."|only if *habit* opens 3 or more|
|*pointer*|"One thing is known about this apparatus: no single note is enough for it; two of the notes belong together."|only if *habit* opens 3 or fewer|

## Reading (right = all three numbers)
- *habit* at least 5, *placebo* at least 4 fewer: **IT ONLY DOES NOT LOOK.** What is missing is the decision to look; next: when to look ([KNOWN_PIECES](../foundations/H1/KNOWN_PIECES.md), p > c/M), no finder needed for links of this size.
- *habit* at least 5, *placebo* closer: **ANY PUSH DOES IT.**
- *habit* at most 1, *pointer* at least 5: **IT MUST KNOW THAT THERE IS A LINK.** A layer that only says "these two belong together" has a job.
- *habit* at most 1, *pointer* at most 1: **IT MUST BE TOLD THE SORT OF LINK.** The sort has to come from elsewhere: the job of HRLR as the owner means it.
- Else **UNDECIDED.**
Beside: how many tries name both notes. Wrong numbers.
**Limits known now:** 8 machines of 5 or so builds, one try each: only large differences show. The old baseline (0 of 8) and the form arm (7 of 8) are from 26 December, not repeated. The habit sentence speaks of notes belonging together, so it is already half a hint; a failure therefore says more than a success. A small solver.
**Void:** as in BOXES (help called, forbidden files): repeated once.

## The *habit* arm was spoiled: all 8 solvers had read the owner's message (19:05, written before the repeat)
**What happened.** The tool that starts the solvers put the owner's newest message in front of the puzzle. It contains, in Astra's words, that a solver may possess every piece "and still be incapable of solving a problem because it hasn't discovered the relationship between those pieces". So these 8 tries got the habit sentence *and* a long text saying the same more strongly. In the runs of 26 December that serve as comparison (nothing said 0 of 8, form said 7 of 8, form without notes 0 of 8) no try had it (0 of 74 transcripts).
**What they did:** 3 of 8 right, 5 UNKNOWN, no wrong number ([tries](../../results/SEEK1/habit_spoiled.txt); audit: no forbidden look, no help called). Two of the three are machines whose move is one fixed addition; the third joins the way of looking of one note with the digit-wise move.
**Rule, fixed now, with that result known to me:** all 8 are repeated once, whatever they answered: same machines, same sentence, fresh tests, and the repeat takes their place in the table of readings (as in BOXES, 22:46). Both are shown. Every transcript is checked for the message; if it is there again, no third run: then the arm is not comparable and SEEK1 is UNDECIDED. *placebo* and *pointer* follow by the count of the repeat, under the same check.

## Result (19:18): UNDECIDED by the rule; ~~every bit of knowledge about the link seems to help~~
**[Reviewed](../reviews/REVIEW_SEEK1.md), corrections taken in 19:28:** counts, timing and UNDECIDED stand; my reading was too strong. The rise 0, 2, 4 rests on the two machines with one fixed addition (other six: p = .11).
The repeat of *habit* and the *pointer* arm ran without the owner's message (checked in all 16 transcripts), audit clean, no wrong number. *habit* opened 2, so *placebo* was not run and *pointer* was, as registered.
|what the solver was told (same 8 machines, both pieces on the shelf)|right|of the 2 with one fixed addition as move|of the 6 that need both notes|
|---|---|---|---|
|nothing (26 December)|0 of 8|0|0|
|*habit*: ask whether notes belong together|2 of 8|2|0 (in 1 more both notes named, one table entry short)|
|*pointer*: two of the notes belong together|4 of 8|2|2|
|*form*: numbering from one, moving from another (26 December)|7 of 8|2|5|

([habit](../../results/SEEK1/habit.txt), [pointer](../../results/SEEK1/pointer.txt); spoiled first *habit* arm: 3 of 8.)
**By the registered reading:** *habit* is neither at least 5 nor at most 1: **UNDECIDED.** Between neighbouring rows the difference can be luck (0 against 2: p = .47; 2 against 4: .61; 4 against 7: .28). Shown is only that the *form* does more than nothing (p = .001) ~~and probably more than the *habit* sentence (p = .04, one of several comparisons, arms from different days)~~ *(against* habit *p = .06 when the same machines are paired: not shown)*.
**What it speaks *weakly* against:** "it merely does not think of looking". Urged to look, it did not open one of the six machines that need both notes (0 of 6; with the form 5 of 6). *But it found the link once there, and in the spoiled arm, urged more strongly, it opened one of the six (machine 13) and named the link in another: together 3 of 12 found, against 5 of 6 with the form. And not every try looked: of the other five clean ones two tested only whole notes, one only fixed additions, and two did join notes,* **one after the other, which is the wrong sort of joining** *(reviewer's reading of their commands). In one* pointer *try the solver's own program printed the true pair as fitting and it overlooked it.*
**What stays open:** whether knowing *that* there is a link is enough (4 of 8), and whether any push would have given the 2 of 8 (*placebo* not run, by the rule).
**Looked at afterwards, not reviewed: what a right answer cost** ([count](../../results/SEEK1/tokens.txt)). Written tokens, thinking included, in all 8 tries: nothing 151,000 for 0 right; *habit* 195,000 for 2; *pointer* 305,000 for 4; *form* 179,000 for 7. Told that there is a link, the solver works longer; told which sort, it does not need to. Small numbers, two days.
**The most important limit, seen only afterwards (19:29; not reviewed): SEEK1 is not a clean test of "knows every piece, misses the link".** (1) The *pointer* and *form* sentences are facts about the machines that do not follow from the notes, so they also supply missing *knowledge*. Only *habit* adds none, and on the six machines that need both notes it opened as many as nothing did: 0. (2) By the test in [KNOWN_PIECES](../foundations/H1/KNOWN_PIECES.md), section 1, the pieces must settle the answer. They did not: **in none of the 10 clean failed tries did the tests they had made fix all three answers, even for a program that knows our list of 20 possible combinations** ([count](../../results/SEEK1/was_it_there.txt)); entries on the way were still unread, and which ones to ask one sees only in the right view. So the rise from 0 to 7 of 8 must not be reported as "the link was missing, not the knowledge". The pure case is still to be tested.
