# SHELF1, draft: the full loop in a world whose results nobody can have read (27 December 2026, 03:28; not registered, no text written, no model asked)
**Why:** [LOOP1](../preregistrations/LOOP1.md): Haiku alone solves 156 of 160 questions on known laws. A link can only help where the solver does not already have the answer. And the open hole of [INNER5](../preregistrations/INNER5.md): names and texts came from models that knew the law.
**Nearest tried:** BOXES, STUDY1, CHAIN1 (unknown machines, short lists of notes, all of them tried or a complete list gone through); INNER4/5 (finding on known laws, nothing solved); X12 to X16 (small networks trained on right pairs). **Different:** the result of a build is known only from simulation, so no writer can hint at it; the shelf is long; the finder sees only how a thing is built.

## The world
A row of places. *Round 1:* the places are asked once each, in random order; a place is taken if the number of taken places beside it is allowed. *Round 2:* all at once, taken places with certain numbers of taken neighbours are given up. *Round 3:* all at once, empty places with certain numbers of taken neighbours are filled. In the end some share is taken.
Told as: stalls along a street, cells along a thread, ships at a quay, atoms on an edge, seats in a row, nests on a cliff ...
**Count** ([program](../../experiments/shelf/count.py), [output](../../results/SHELF1/count.txt)): 192 builds, 114 with a result that is not trivial, about 70 different results. A change in one round mostly moves the result by more than 5%, so a false relative gives a wrong number.
**Why this world:** the build fits into 60 words; its result (say .4323) cannot be worked out on a short budget; a relative from another trade hands it over; near relatives with one changed round are the misleading ones; and nobody who writes the stories knows the results.

## Steps, cheapest deciding one first
1. *Stories:* a writer gets build and trade, not the result. A blind reader turns each story back into the build; stories that do not survive are thrown out.
2. *Room (Haiku, short budget):* alone; with the true relative; with a near relative that differs in one round. Room: alone rarely right, true relative mostly right, and the near one *refused*.
3. *Finder:* steps 8 and 29, shared words, words of the names; how early comes the true relative among 200 to 1,000 stories? First test of the finder on builds without a known law.
4. *Loop:* first five of the finder against the same list without the true relatives; beside it: words, lot, everything at once with its price.
## What each outcome would teach
*Room fails because the near one is accepted:* likeness is seen, the difference is not; rejecting is the wall. *Finder fails here, though it works on known laws:* INNER4/5 lived on what the model had read, not on build. That would be a hard blow against finding HRLR ready-made in a finished model, and worth knowing. *Loop works:* first full loop, on made-up ground.
## Weaknesses seen now
A relative with the same build is close to the same story in other words; it hands over a number, not a way of solving. The next stage would have to hand over a *method*. All builds are of one kind (rows with rounds), so the shelf is deep and not broad.
**Order tonight:** LOOP1's rule says stop. So: morning report first, then this is discussed, registered, and only then tried.

## Added 27 December, 05:58, before registering
- **"Nobody can have read it" is false for part of the world.** The draft's own example, .4323, is (1 − e⁻²)/2, the textbook share for random filling of a row when no neighbour may be taken. Builds whose result is a known textbook number, or in which rounds 2 and 3 move nothing, are left out; the count above is therefore too high.
- **Tools:** a solver that can run a program simulates this world in a second. Tools are forbidden in every arm and that is checked in the transcripts. The world stands for cases where each try costs an experiment.
- **Never two stories of the same or a near build in one call.**
- **Order of the killers:** (1) Haiku alone on about 12 builds; (2) true relative against a relative with one round changed: refusing it is the real test; (3) shared words between the stories, no model needed: if words bring the true relative as early as the inner step does, the finder has no job here, and the loop is not run. A number as limit for each step goes into the registration.
