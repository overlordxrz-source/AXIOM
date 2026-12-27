# METHOD1, draft: does a *method* from a near relative save work where its number cannot help? (27 December 2026; not registered, nothing asked)
**Why:** [SHELF2](../preregistrations/SHELF2.md) hands over a number and a conversion between two tellings of the *same* process. The owner asks for more: a way of solving carried over to a problem that is only *related*. SHELF2's own rule says: met → next stage hands over a method, not a number (waits for the review).
**What is already known:** the arm *without* of SHELF2 shows near relatives with their number only. It gained nothing: right .77 against .79 alone, work not settled.
**Idea.** The 48 questions, true relatives taken out. With each question comes one near relative of the same kind, from another trade, in which one or two rules differ, picked by the finder. Arms, alike in everything else:
- *alone*;
- *near + number* (as in *without*, one card);
- *near + method*: the same card with a worked way to its number, in the words of its own trade, with every step, so that the changed rule has to be carried through;
- *placebo*: a worked way of about the same length for a process of another kind.
**Measure:** as in SHELF2, call by call, **what is read counted from the start**, number of questions per call fixed; share right.
**What would count:** *near + method* writes clearly less than *alone* **and** than *placebo*, at no loss of quality; or is right clearly more often at the same work.
**Rivals:** the solver knows each method already (then no gain: link worth nothing for this solver, as in LOOP1); any worked example makes it write less (placebo); the method misleads because the changed rule is overlooked (then answers fit the near relative: can be counted, its number is known).
**First, cheap:** (1) who writes the methods, and are they right? A program must follow each written method and get the known number; else thrown out. (2) Is there room? Alone needs about 6,100 tokens a question here, and is wrong in one of five. (3) Do methods in fact carry over inside a kind? For each pair: how many steps stay the same, counted before any solver is asked.
**Seen in SHELF2 and to be watched:** with easy cards in a call, the rest of the call was solved less well (.72 against .89, few tries). So in METHOD1 every question of a call gets the same sort of card.

## After the review of SHELF2 (07:50)
- **Nearest tried:** SHELF2 *without* (near relative with number only: open), FORM1 and BOXES (a shown exchange did little, a *told* form helped; made-up machines), WHY1 (told rule helps the method of a small model), X1 to E003b (method supplied by us: carrying over saves a lot where trying is dear). Different now: the method belongs to a *near* relative and must be changed; work is counted; placebo.
- **Card:** for each question the first story of its kind but another build in the order of step 29 ([list](../../results/SHELF2/near_first.json)), fixed before any method is written. **Placebo:** a card with method from the same pool, other kind, by lot: no new texts.
- **Methods** are being written now (material only, no solver asked) by four agents who get story and known number, not the question it will serve, and may not say what would change under other rules.
- **Solvers without the project's frame** (no project rules, no commit titles), else the run is void; no results in commit titles while calls are to come.
- **The call is the unit.** SHELF2's two draws of the same arm differed by a factor of two, so more than two draws, and the arms of a group are asked side by side.

## Design as decided at 07:57 (to be registered; program `experiments/shelf/method1.py` not written yet)
- **Ways:** 45 written ([ways](../../results/METHOD1/ways.json)), own numbers within 1.1% of the known ones. One writer (texts of `writer` 2) asked an adviser although told not to: the texts are material, their truth is what is checked. **Being checked now** (workflow `wf_32d3c851-24d`, files in the scratchpad `method1/`: `check0/1.json`, `rate0/1.json`): two agents carry out every way as written and simulate the story; two others judge, blind, how much of the way carries over to its question (0 to 3).
- **Solver frame:** `agentType: 'Explore'`, model haiku, effort medium: a probe showed no project rules and no commit titles (only the folder's name and the list of skills). Check every transcript for the words HRLR, SHELF, METHOD1: found → call void.
- **Arms (4):** *alone*; *number* (near story + its number); *method* (the same + the way); *placebo* (story + number + way of another kind). Same head in the three arms with notes: the note's number is never the answer, at least one rule differs, use what helps.
- **Calls of 6 questions, 6 different kinds; placebo notes come from the other 6 kinds,** so that no note helps another question of the call. 8 calls a draw and arm, 3 draws: 96 calls. Arms of one group are asked side by side, order of arms turning.
- **Groups by carry-over:** the 24 questions with the higher mean judgement in 4 calls, the 24 lower in the other 4 (ties by lot).
- **Price:** written tokens + a fifth of the tokens read (frame left out), call by call, against each rival; unit = call; every draw printed separately.
- **Limits:** *method carries over* = against each of *alone*, *number*, *placebo*: price at most .75, range below 1, below 1 in every draw, and right at most .05 less often (range above -.15); **or** right at least .10 more often than each (range above 0, sign the same in every draw) at a price of at most 1.10. Else no. Second question, decides nothing about the first: is the saving (method against placebo) larger in the high half than in the low half?
- **Harm:** answers within 4% of the near relative's number after conversion.
- **Before the first call:** program tested on made-up solvers, registration, forecasts, no results in commit titles until all calls are in.
