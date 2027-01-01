# Review of THINKPRICE (1 January 2027, fresh independent reviewer)
**Verdict: established with caveats.** The numbers are right, and R1, R2 and R3 hold as registered. But the sentence under "Reading" is too wide. It gives the prices of the **two ways that were tried** as conditions on foresight as such. A simple third way breaks even at .41 on fresh worlds where the registered rehearsal stands at .35.

Own programs: `scratch/review_thinkprice/` (that folder is not kept by git). New worlds: seeds 42500-42599. Square brackets: 95% limits, worlds drawn again.

|point|verdict|evidence|
|---|---|---|
|Numbers in the reading|PASS|All recomputed from `test.jsonl` with other draws; the limits agree within .01|
|The bill and the rehearsal|PASS|Own values, closure, drawers and price (borrowed: worlds, list of terms, order rule S): same S bill and same paid part to the unit in 16 of 16 worlds (7 test, 9 new)|
|Head steps of "think everything"|PASS|Own count equals the file in 4 of 4 test worlds. Its paid part agrees in 4 of 4 by my bill, given their list of surviving terms|
|Registered before the run|PASS|Registration committed 03:39, run committed 11:47; no rule, world or threshold changed between them|
|"No world was computed" at first|PASS, by the code|`rehearse.py` cuts the argument list before the workers start, so every worker had to fail on line 2. The log shows that. That the result file stayed empty rests on the note. It matters little: worlds are fixed by their seeds|
|The one-line fix|PASS|It only lets a worker start without an argument|
|Paid part reaches 95%|PASS|In my 16 worlds, and in 124 (24 practice, 100 new) with their bill, the kept terms alone reach it, with no fall-back on S. The column "fell back" (1 everywhere) is misleading: the next term is fetched before the goal is checked|
|R1 and R2 as news|WEAK|See 1|
|The bill is fair|PASS with remarks|See 2|
|"Only if less than about a third"|FAIL as worded|See 3|
|"Must be about fifty times cheaper"|FAIL as worded|See 3|
|Weighting of worlds|PARTIAL|See 4|

## 1. What is new
- The paid part *is* the older quantity "S without its useless terms": the same construction as `hindsight` in PROPOSE2. It was .661 there and is .653 here. With the head run priced at exactly p x S, everything else is addition: .011 + .1 + .661 = .77 (measured .765), .011 + .25 + .661 = .92 (measured .915), break-even .33 (measured .335). R1 **and R2** were settled by one known number. The reading admits this for R1 only.
- "The saving can be had" is also certain beforehand: once the tables are read, the run in the head is the same computation with the same result.
- New: .66 repeated on 120 fresh worlds, and the head cost of one way of thinking everything (6.3 times S).
- So the rehearsal is a simulation with a **perfect** model. Nothing is guessed, and nothing can go wrong in the head. That is the main limit on any wider meaning, and the reading does not say it.

## 2. The bill
- Steps and looks in the head are both charged, and the tables are read at full price (if anything charged twice, since the paid part works some of the same values out again).
- Choosing terms and drawing conclusions from found laws are free for both sides. Choosing happens once on each side, so charging it alike would not move the break-even price.
- Both sides stop at 95% of the **true** number of connections, which no one in a life would know. Equal for both, but it should be said.
- For "think everything" the cheaper of two rules is taken in each world afterwards. That favours it, so R3 is safe; the reading does not mention it.
- The shorter rehearsal (M + 48) was run and is in the log (breaks even at .310 [.266, .352]) but is left out of the reading. On practice it had looked better than the full one (.39 against .36).
- **Dearer reading:** the saving lasts until reading costs 20 times its present price at p = .1, or 8 times at p = .25 (about 25% and 10% of S). "Nothing follows" can be replaced by these numbers.

## 3. Rivals
On S's own path, same prices. One liberty: after the head run only the *proofs* of laws are paid (both terms worked out to the end, one look), not the comparison with all other drawers again. Variants were tried on practice worlds 0-23, then run once on 100 new worlds.

|way|paid part|breaks even at p|p = .335|
|---|---|---|---|
|registered rehearsal|.640|.346 [.327, .367]|.989|
|rehearse, pay proofs only|.609|.377 [.359, .394]|.958|
|**the same, and first drop laws the others make superfluous**|**.574**|**.412 [.395, .430]**|**.923 [.905, .940]**|
|stop a check in the head after 48 assignments|.637|.375 [.355, .397]|.963|
|think only about kinds with little success so far (below .5)|.770|.349 [.327, .372]|.991|

- The third row gains .066 [.055, .080] in break-even price and is cheaper than the registered way in 96 of 100 worlds. On practice it reached .47.
- What did **not** help much: shorter checks, rehearsing only doubtful terms, mixing thinking and paying. Nothing I tried breaks even at one half. So "a third to a half" is fair for what has been tried; no limit is proved.
- **Thinking everything.** .021 belongs to this sieve *and* to paying all comparisons afterwards. With the best paid part known (.60, practice worlds, FREETHOUGHT review) the same 6.3 S of thinking would break even near .06, about sixteen times cheaper, not fifty. This is arithmetic, not a run. A cheaper sieve was not tried by anyone.

## 4. Weighting
|test worlds|rehearsal|think everything|
|---|---|---|
|summed: breaks even at|.335|.021|
|typical (median) world: breaks even at|.32|.005|
|middle half of worlds|.24 to .39|0 to .016|
|dearer than S at p = .1|11 of 120|112 of 120|
|dearer than S at p = .25|34 of 120|120 of 120|

The dearest quarter of worlds holds 65% of the sum. For the rehearsal this changes little. For thinking everything it matters: "fifty times" is the summed figure, and in the typical world it is about two hundred times. In very small worlds reading the tables alone costs more than S (worst case 3.8 times S at p = .1).

## 5. What it bears on
Not on whether a system can *learn* to tell useless terms (H2): nothing is learned. It sets a price mark for a later learner. **Fair statement:** "In these made worlds, whose rules can be read cheaply and exactly, running the best known untrained rule in the head first and then paying only for what worked saves about 23% when a step in the head costs a tenth of a real one, and breaks even at about a third. That follows almost entirely from the known fact that a third of this rule's bill goes to useless terms; better ways of using the head run reach about .4."

## Change
1. **Wrong as worded:** "foresight pays only if a step of thinking costs less than about a third of a real step, and only if one thinks along the good rule's path". Say "this rehearsal pays only if ...", and drop the second "only if": two ways were tried, not all.
2. **Wrong as worded:** "thinking about everything must be about fifty times cheaper than doing". Say "this way of thinking everything breaks even at about a fiftieth in the sum, about a two-hundredth in the typical world".
3. "R1 follows nearly by arithmetic": say R1 **and R2**, and the break-even price.
4. Registration, "what is new is that the saving can be *had*, and the break-even price": leave the file, but note in the reading that both follow from .66.
5. Add: perfect model; both sides are told when 95% is reached; the better of two rules was taken for thinking everything; the shorter rehearsal's result; the worlds where it loses.
6. Replace "where operations cannot be read cheaply, nothing follows" by the 20 and 8 times above.
7. "S, the best untrained rule": say "the best untrained rule **found**". Remove "not reviewed yet".

## Not checked
The true best way at any price; cheaper sieves; an imperfect model; other kinds of worlds; the order rule S itself (used as it is).

**Chosen after seeing results:** the rivals came in three rounds on practice worlds 0-23 (about 20 variants); the eight variants of the third round plus the pruned one were run once on the new worlds, and the table shows four of them. **Slip:** for a minute or two, two of my programs may have run at once (up to 8 processes, 4 were allowed); no result depends on timing.
