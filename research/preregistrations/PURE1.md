# PURE1: every piece in view, the answer settled by them, only the link not pointed out (registered 27 December 2026, 19:55, before the counted run)
**Question** ([the owner, 18:49](../directives/2026-12-27_KNOWN_PIECES_UNKNOWN_LINK.md), [19:35](../directives/2026-12-27_USEFUL_VIEWS_WITH_EXCEPTIONS.md): "Pursue the pure known-pieces experiment as planned"): the second capability, central to HRLR. A solver has every fact it needs and the facts settle the answer; it only does not see how they belong together. How much does that cost it, does a note from a quite different field that names the *sort* of link make it find the link itself, and does it then use it?
**Nearest tried:** [SEEK1](SEEK1.md) (nothing 0, look 2, "two belong together" 4, sort of link 7 of 8) was **not** the pure case: the tests made did not fix the answer, and the sentences supplied knowledge. FORM1: one shown exchange, 3 of 16. HOLE1: a far note told a *missing rule*. **Different now:** no rule is missing. The tables are complete, a program confirms that the answer follows from them, and what the link sentence says can be checked on any entry, so telling it adds no fact.

## Set-up
An apparatus shows two numbers modulo 19; four buttons, each with its complete table of 361 entries; asked: a sequence of at most 12 presses from one pair to another (the shortest takes 9). Hidden: two mixtures a + kb and a + mb; two buttons change only the first, two only the second. In the mixtures the question falls into two small ones of 19 places each; without them it is a search among 361 (263 to 337 places lie nearer than the goal). Solver: Claude Haiku, in its head, one command allowed (to read the text). 8 fresh worlds, each in five versions that differ only in the last paragraph:
1. **nothing**; 2. **look**: "look for a regularity in the tables that makes the question smaller. Often there is one …"; 3. **placebo note**: two pendulums on separate hooks (true, of the same length, no link of the needed sort); 4. **far note**: two unlike pendulums on one slack string, and the two fixed mixtures of their positions in which the tangle falls apart; no numbers, no tables, no buttons; 5. **link told**: the two mixtures with their numbers and which button changes which.
**Control, pieces alone:** the solver follows a given sequence of 9 presses through the tables of each world (72 look-ups).
Programs: `experiments/pure/`. Counted: right = the presses lead to the goal within the limit, checked by program. Beside: whether the true mixture is named in the solver's own account (coefficients checked up to a common factor); written tokens. Any command besides the one read makes a try void and it is repeated once.

## Trials (not counted, other worlds)
Modulo 11, shortest 6: nothing 2 of 2 (18,261 written tokens, median), link told 2 of 2 (7,517): no room. Modulo 19, shortest 9: nothing 0 of 2, link told 2 of 2, sort of link said in the puzzle's own words 1 of 2; the solver found the true mixtures itself in both. In one of these two the examples in the sentence happened to contain a true coefficient, so that arm is dropped, not reported as evidence.

## Rivals
Any extra text makes it try longer (placebo). A mere push to look would do (look). It is not the link but slips in the look-ups (pieces alone). It finds the link and does not get the answer out of it (mixture named, answer missing).

## What decides
- **No test** if nothing said is right in more than 2 of 8 or link told in fewer than 6 of 8, or if fewer than 95% of the look-ups are right.
- **Yes** (a far note that names the sort of link makes the solver find and use it): far note right in at least 5 worlds more than the placebo *and* than nothing. **More than a push to look** only if it is also at least 3 ahead of *look*. 3 or 4 more: undecided. Fewer: not shown for this solver and this sort of link.
- Next, if yes: the same with the note not handed over but standing on a shelf among misleading ones. If no, but the mixture is named: work on using links, not on finding them. If neither: far notes must say more than the sort of link.
- **Even a yes is not HRLR:** I wrote the note knowing the structure, it is handed over, and Haiku knows pendulums from training. One kind of link, one solver.
Forecasts #543 to #547.
