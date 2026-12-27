# WAY1: a worked *way* from a near relative, handed over: does it save work, or bring more right answers, where the number cannot help? (27 December 2026)
*Draft and earlier thoughts: [ideas](../ideas/2026-12-27_WAY1_draft.md) (there first called METHOD1; that name belongs to [an older experiment](METHOD1.md)). Registered at the time of the commit that adds this file; no solver has been asked.*

**Nearest tried:** [SHELF2](SHELF2.md): a *number* of the same process retold passes over for a quarter of the work; near relatives with only their number (*without*) gave nothing settled. [FORM1](FORM1.md), [BOXES](BOXES.md): a shown exchange did little, a *told* one helped (made-up machines). [WHY1](WHY1.md): too hard for the small model. X1, X1c, X7, E001 to E003b: methods *we* supplied, for the very kind of problem. **Different now:** the way belongs to a relative that is *not* the same process, so it must be changed before it can be used; work is counted, reading included; a placebo way stands beside it; and there are questions where the blind judges say that little carries over.

**Which question:** HRLR, the part "use a link between things built alike", not the part "find it". **Competing explanations it can remove:** (1) any worked example makes the solver write less (*placebo*); (2) a near number alone anchors or spares work (*number*); (3) the solver has the way already, so a link is worth nothing to it (*alone*). **How far each outcome reaches.** *A yes* means: a worked way carries over to a variant with a changed condition or changed sizes, told in another trade (in the high half nearly every step stays). It does not mean that a method was adapted to a different kind of problem. *A no* does not by itself say that ways do not carry over: perhaps the cost here is arithmetic by hand (tables of twenty rounds, roots by trial), which no way takes away. There is no arm that would show it.
**What either outcome changes:** yes → the next build is a shelf of *ways* out of which the system fetches and adapts one itself, with relatives further off. No → first a way for the question's *own* process, its figures taken out; only if that saves work does this no speak about carrying over. Not settled → no more calls are added; the question goes to harder things, where a solver alone is right less often.

## Material (made before this registration, no solver asked)
- **Questions:** the 48 of SHELF2, one for each made-up process. **Near relative:** for each, the first story of the same kind but another build in the order of step 29 of the local model. Leaving out the true relatives is our doing; that a near one of the same kind then stands first is not (47 of 48).
- **Ways:** 45, 129 to 170 words, by four Claude Sonnet writers who saw the near story and its number, not the question it would serve. One writer asked an adviser against the instruction (11 ways). Two other agents carried out every way as written: all 45 come within 1.1% of the known number. Five small slips in figures (at most half a percent) were put right by me afterwards; the old text is kept in [ways](../../results/WAY1/ways.json) (`before`).
- **How much carries over,** judged blind from the texts by two Sonnet agents, 0 to 3 ([judges](../../results/WAY1/judges.txt)): mean 2 or more in 30 of 48 (gate fixed beforehand: 24); agreement .95, which is two runs of one model, not two people. The 24 with the higher mean are the **high half** (mean 2.81: nearly every step stays), the others the **low half** (1.27: mostly the general idea only). The halves differ in kind of process too (all of *fund* and *walk* high, all of *stock* and *tank* low), so high against low is a description, never a cause.

## Run
**Solver:** Claude Haiku 5.5, medium effort, no tools, started so that it sees **no project rules and no commit titles** (agent type Explore, checked with a probe: only the folder's name and a list of skills remain). A call is void if project rules came attached, if project words (HRLR, SHELF1, SHELF2, WAY1, METHOD1, "Recent commits", the title lines of the two rule files) stand in what the solver was shown, or if another tool was used. (The bare name CLAUDE.md does not count: the general list of skills contains it.) A void or lost call is asked once more, the first answer is kept in `raw_void.json`; a good answer is never replaced.
**Calls:** six questions of six different kinds. High half: 4 calls in each of 6 draws; low half: 4 calls in each of 3 draws. Four arms on the same questions, side by side: 144 calls.
|arm|with each question|
|---|---|
|*alone*|nothing|
|*number*|the near story and its number|
|*method*|the same and the way to that number|
|*placebo*|story, number and way of a kind that occurs in no question of the call|

The three arms with a note share one instruction: the other thing is never quite the same, at least one rule differs, so its number is not the answer; use what helps, leave the rest. (That hint is supplied by us.)
**Price of a call:** tokens written (hidden thinking included) and a fifth of the tokens read, the common frame left out. **Right:** within 4%. **The call is the unit;** every draw is printed by itself.

## Limits
**First question, high half (24 calls an arm):**
- *Saves work:* against each of the three rivals the price is at most .75, its 95% range below 1, below 1 in at least five of six draws; and quality stays: against *alone* at most .05 less often right (range above -.15), against *number* and *placebo* at most .10 less and not clearly less.
- *More often right:* against each of the three at least +.10, range above 0, above 0 in at least four of six draws, at a price of at most 1.10.
- Either → **the method carries over**. Neither, and against some rival the price range lies above .75 and the range of the gain in right answers below +.10 → **no, nothing of that size**. Else → **not settled**.

**Second question, low half (12 calls an arm), method against alone:** at least .10 less often right, range below 0 → *misleads*; price at least 1.25, range above 1 → *dear*; range of right above -.10 and of price below 1.25 → *harmless*; else not settled. It does not touch the first.

**Described only:** wrong answers that fit the near relative's number; what the solver says about the note; both halves together.

**Program:** `experiments/shelf/way1.py`. Tried on made-up solvers (`fake`): each of seven gets the reading it should. [Chances](../../results/WAY1/power.txt) with the noise seen in SHELF2 (between calls .2, between draws of one arm .15; in brackets .25 and .3): a halved price is found in .83 (.75), four tenths saved in .79 (.45), +.20 right in .92 (.67); if nothing helps, a yes comes in 0 of 300, *no* in .78 (.68). **So a yes would mean much, "not settled" is a likely outcome for a small gain.**

**Room** (from SHELF2's own rows, two draws, looked up before registering): *alone* is right in 35 of 48 tries on the high half (.73), 41 of 48 on the low half (.85), at about 6,100 written tokens a question. So +.10 is possible on the high half.

## Forecasts (ledger)
carries over by either limit .25 · saves work .18 · more often right .10 · no, nothing of that size .35 · in the high half the method's price lies below the placebo's .70 · low half *misleads* .12 · at least one answer in twenty in *method* is wrong with the near relative's number .15
**What would make me stop:** the first draw shows project words or tools in more than two calls, or more than one answer in ten cannot be read. Between draws only this is looked at (`way1.py state`), never the arms. Results stay out of commit titles until all calls are in.

---
## Result, 27 December, 10:51: **no, nothing of that size. The method did not make the solver write less** ~~made the solver write more, not less~~ *(reviewed 10:59: established with caveats, see the end)*
All 144 calls came back at the first try, no other tool used, no project text seen, no answer unreadable ([log](../../results/WAY1/read.txt); [looked at afterwards](../../results/WAY1/look.txt)).

|high half (decides), 24 calls an arm|written a question|price against alone|right|
|---|---|---|---|
|*alone*|9,612|1|.81|
|*number*|10,150|1.06 [.93, 1.20]|.91|
|*method*|11,269|**1.18 [1.01, 1.37]**|**.92**|
|*placebo*|9,845|1.05 [.94, 1.17]|.85|

- **First question: no.** *Method* against *alone* 1.18, against *number* 1.11 [.98, 1.26], against *placebo* 1.12 [.99, 1.27]; a saving of a quarter is excluded against all three. More often right than *alone* by +.11 [+.03, +.19], but against *number* +.01 [-.05, +.08]: ~~the way adds nothing to the number~~ **no gain of the way over the number was seen** *(review: up to +.08 is not excluded, and with .91 at most +.09 was possible)*.
- **Second question, low half (12 calls an arm): not settled.** *Method* 1.25 [.98, 1.59] of *alone*, right .97 against .92. It does not mislead (that would need .10 less); whether it is dear stays open.
- Wrong answers with the near relative's number: 2 of 216 in *method*, 1 of 216 in *number*. This solver was told that a rule differs, and does not fall for it.
- It says that the note helped (yes or partly) in 179 of 216 tries with the way, 80 with the number, 1 with the placebo.
- **Forecasts:** #454 (no, .35) came true; #451, #452, #453, #456, #457 did not, as thought likelier. **#455 missed: I gave .70 that the method would at least write less than the placebo; it writes 1.12 times as much.**

**Seen afterwards, not asked beforehand (a lead, no finding).** Over both halves a near relative with *only its number* goes with more right answers: +.08 [+.02, +.14] against *alone*, +.06 [+.01, +.12] against *placebo*; 14 of 48 questions better, 1 worse (against alone); work about the same. In at least 20 of 216 workings the solver says what it did with it: it worked out *the relative* by its own way and compared with the number observed there ("Method checked against note: gives 25.29 s versus observed 25.28"). **~~So the relative may serve as a test piece for the solver's own way, not as a recipe.~~ *(Withdrawn, review: such workings are 29 of 216 by hand count, and only 1.8 of the 17 extra right answers lie there.)*** Workings are cut at 60 words and hidden thinking cannot be read, so how often this happens is not known.

**What this does and does not say.** This solver, on processes it can mostly work out alone, does not spare work by being handed the way of a near relative. As registered, that does not show that ways do not carry over: we have no arm in which even the *right* way was handed over. ~~What it writes is mostly the working out by hand, which the changed rule forces it to do again.~~ *(Untested: 98% of what it writes is hidden thinking that cannot be read.)*
**Next, by the rule above:** before anybody says that ways do not carry over, a way for the question's *own* process with its figures taken out. ~~Beside it the lead: is it the number that helps (test piece), or the story alone, and what does a *wrong* number do?~~

## Review by a fresh agent, 10:59 ([report](../reviews/REVIEW_WAY1.md)): **established with caveats**
All rows replay, all 144 transcripts agree with the kept figures, and the reviewer's own program gives the same table and the same verdict. **That a saving of a quarter is excluded holds with every unit and every price tried** (lowest lower limit .90).
**Must travel with it:**
1. 1.18 is the *price* (a fifth of what is read included). Written alone it is 1.17 [1.00, 1.36], with a median call at 1.03: "more" is a leaning, "not less" is shown. (The title of commit 011540d says "more"; read it so.)
2. The verdict *no* comes through one rival only, *number*. The road to a yes by right answers was as good as closed there (.91).
3. "Nearly every step stays" is true of 19 of the 24 high questions; the other 5 have judgements of 2 to 2.5, and six with exactly 2 went to the low half by lot. The registration did not say that ties are drawn.
4. All arms with a note carry the hint that a rule differs and that the number is not the answer. What the *no* owes to that hint is unknown.
5. The lead (a near relative goes with more right answers, +.08) holds as a pattern (p .049 against alone, .082 against the placebo, corrected for six pairs), **but SHELF2 speaks against it**: there five near relatives gave .77 against .79 alone. I had not named that.
6. In way 27 two in-between figures moved by 2% when I mended them, not by half a percent; its result did not.
