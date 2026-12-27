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
