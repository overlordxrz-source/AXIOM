# Review of ORIGIN1 (independent, 24 December 2026)
**Result.** The numbers stand and the program does what the registration says. Three sentences of the reading must change:
1. **Practice does not pay** once unpractised networks get their own decay. On 20 fresh starts, decay 6 without practice beats practice plus decay 4: factor .81 [.68, .98] with practice charged. The registered "yes" on Q5 belongs to the pair 4 against 4 only.
2. **"The time follows the memory, not the weights" holds for the difference between twins only,** in the 9 of 40 starts where it could be read. Between starts, the start itself matters a great deal.
3. **"The memory holds the old weights while decay shrinks them" is supported as a combination:** in most slow runs both the hold and the decay during it are needed. **Not supported: that small weights alone explain it.** With a full memory the old weights are only about a tenth smaller than without.

Words used: *recomputed* = from the committed files with my own reader; *measured* = my own new runs; *proved* = by algebra; *assumed / recalled* = not checked. Factors above 1 favour practice; brackets are 95% intervals over starts.

## 1. Record and numbers
- *Recomputed:* 520 lines, 40 starts, every table entry, Q1 to Q5 and the secondary figures agree. Exact sign-flip p for Q2 is .00006; for Q3 and Q4 .0000002.
- *Measured:* 21 replayed lines (starts 511, 517, 540) are identical apart from the clock. Later replays agree too.
- Starts 501 to 540 appear in no earlier result of this program (search checked on starts 401 to 412, which it finds). One hit, X6 `pilot0.jsonl`, is another experiment.
- Program and reader are unchanged since the registration. Its commit and the first output file carry the same second (18:32:10), so the order is plausible, not provable from local clocks.

## 2. The program
- Exchange, size 6, times .3, decay 4 and fresh optimiser do what is registered. Twins differ only by the noise of one part in a million before practice. No leak: unseen answers are used only to read the time.
- "Memory" means squared gradients **and** running mean **and** step count. Size 6 changes only the squared gradients, so Q2 is the cleaner proof that they matter.
- The step-number tokens of the direct questions have empty memory in every arm. With a kept memory the step count is about 1,000, so their first steps are not bias-corrected; with a fresh optimiser they are. "Own" against "fresh" therefore differs in a second way. Q1 and Q2 are not touched by this.
- Decay 4 also acts on the new tokens; times .3 does not.
- Practice stops only at multiples of 100 updates; twins stopped at the same update in 12 of 40 starts.

## 3. Q1
- *Proved:* "memory part larger" is the same as (t11 - t22)(t21 - t12) > 0. Choosing starts by their own-memory times treats memory and weights alike. The cap can only make ties, and ties count against memory. No bias towards "memory".
- The exchange is not always complete: in 511 and 537 the weights part is half the memory part or more.
- *Recomputed:* times of twins correlate .93 with a fresh optimiser and .85 with decay 4, but .33 with their own memory. So the start decides much; the memory adds the accident.
- "Whether practice stops soon after a jolt **decides** whether a network is fast" is too strong. Memory of 4 or more: 0 of 31 slow. Below 4: 17 of 49 slow, so 32 were fine. A low memory is a risk.
- Q3 and Q4 compare with the worst arm (48 slow), which the wiping itself creates. Against doing nothing (17 slow): decay 4 has 3 (p = .002), times .3 has 6 (p = .003). Still a repair.

## 4. Does practice pay?
**The charge** of .191 is right as a count of passes through the loop: 59 x 8 / (1,236 x 2). Counted by answers looked at it is .382, and the registered pair then turns against practice (.85 [.76, .95]). Break-even for 4 against 4 is .25.
**On the committed data** the factor 1.10 has the interval [.97, 1.24]: the sign test passes, the size is not distinguishable from 1.
**Own tuning** (*measured*; question set 31, both sides tuned on starts 601 to 610, dials written down, then 611 to 630):

|pair, unpractised / practised|uncharged|charged .191|cheaper (charged)|
|---|---|---|---|
|decay 1, own memory (the pair of CROSS1), cap 8,000|2.34 [1.49, 3.69]|1.93 [1.28, 2.89]|15 of 20|
|decay 4 / 4 (as registered)|1.61 [1.26, 2.07]|1.09 [.90, 1.33]|16 of 20|
|**own best decay: 6 / 4**|1.20 [.95, 1.52]|**.81 [.68, .98]**|6 of 20|
|own best decay and step size (2 at .02 / 2 at .01)|.67 [.60, .74]|.26 [.24, .28]|0 of 20|
|the same, practice itself also sped up tenfold|.82 [.68, .99]|.50 [.44, .58]|0 of 20|

- Decay 6 on the registered starts 501 to 540 against the committed practised runs: .84 [.73, .96] charged, 10 of 40; break-even charge .085. Decay 6 is near a cliff: 2 of 40 never got there within 2,000 (decay 4: 0 of 40), and the cap flatters it slightly.
- Decay 8 fails in 4 of 10 unpractised and 10 of 10 practised networks, 16 in the one start tried. Of 2, 4 and 8, 4 is best for both; 6 was my addition.
- Step size is the stronger dial: unpractised networks need about 80 updates instead of 730. The best value lay at the edge of my grid, so 80 is not a floor. Dials were chosen on charged cost, and practised networks were not tried above .01 after ordinary practice, so the uncharged .67 is soft. The charged loss is safe: ordinary practice alone costs 199, the whole unpractised run 83.
- Keeping the memory *and* raising decay does not help practice (740 charged at decay 2, 1,425 at decay 4, against 602).
- My tuning cost about 545 short runs on 10 starts, charged nowhere, and served both sides.

**The sentence "most of the 3.4 times was a badly set ordinary dial"** is right in direction but compares an uncharged 3.4 with a charged 1.10. Like with like: 3.4 to 1.56 uncharged (64% of the gain in logarithms gone), 2.7 to 1.10 charged. On one and the same set of starts, decay 4 on both sides removes 44%, own best decay 78%, decay plus step size all of it.

## 5. The account of the mechanism (*measured* unless marked)
**Confirmed: jolts fill the memory.** In 8 practice runs (6 starts) the loss jumps 13- to 170-fold and the memory goes from about 2 to between 6 and 7.6 within 15 updates (three early, small rises of the memory came without such a jolt). Afterwards it fades as the forgetting rate says. Height of the last jolt and the time since then forecast the memory at the end within .22 in 8 of 8.
**Supported: hold and decay together.** 17 runs were slow with their own memory.

|treatment|hold|decay on old weights|below 1,500|
|---|---|---|---|
|size 6 (committed)|yes|yes|16 of 17|
|size 6, decay off for 500 updates|yes|not during the hold|6 of 17|
|fresh optimiser, shrunk once to .74 (about the size reached at 300)|no|shrinking given at once|2 of 17|
|the same to .60 / to .45|no|more than the hold gives|8 / 12 of 17|

- So decay is needed in most, not all: 6 of the 16 rescues survive without it. In ten fast runs, taking it away also costs time (median 950, 2 of 10 lost), so part of its effect is general.
- The project's development runs agree. On the four hard cases 206, 211, 212, 409, a hold without the memory but with full shrinking works at 500 updates (3 of 4), hardly at 400 (1 of 4) or 300 (0 of 4); the same hold without the shrinking works in 0 of 4 at 500. Shrinking once to .8 or .6 works in none.

**Not supported: small weights alone.** Traces of 5 slow runs, size 6 against own memory (they differ in the squared gradients only):

|update|size of old weights, relative|moved beyond pure decay, relative|
|---|---|---|
|200|.80 against .81 to .82|.07 to .08 against .12 to .15|
|300|.72 to .73 against .78 to .79|**.08 to .09 against .22 to .25**|
|400|.67 to .68 against .75 to .76|.11 to .14 against .29 to .30|
|700|.61 to .62 against .61 to .63|.31 to .34 against .31 to .34|

- The sizes differ by a tenth and meet again at 700; the rewriting differs about 2.5-fold. Times .3 is therefore a different, stronger treatment, not a copy of what the memory does.
- **Strongest alternative:** a full memory *protects* what practice built from being overwritten while the new tokens learn to use it. It fits the lower movement and the practised answers still right after 25 updates (.85 with size 6; with own memory .40 in runs that were fine, .23 in slow ones). But protection alone is not enough either: without decay during the hold most rescues are lost. It may be the hold's half of the story; *not proved*.
- Second rival: decay 4 speeds up unpractised networks as well (2,846 to 728), so it is a general accelerator, not a repair of this accident.
- Wording: the memory holds large remembered **gradients**, which make the steps **small**. "Large remembered step sizes" says the opposite.

## 6. Already published? (from JUMP_TIMING.md and memory only, no web; *recalled, not verified*)
- Known parts: weight size and decay move the jump (note, rival 1; "Omnigrok"); shrinking before new training (note, 1910.08475); a higher effective step size repairs warm starts (note, 2507.20057); late loss spikes of Adam-type optimisers tied to grokking (the "slingshot" paper, missing from the note and closest to the jolts).
- I know of no work that exchanges the optimiser's memory between twins and shows that the time goes with it. That small observation may be new. "Not known to me" is not "new"; search for the slingshot line before any such claim.

## Not checked
Other worlds, sizes or question sets beyond 21 and 31; float noise across machines; whether step size also removes the difference between twins; the search cost of "about 150 runs" beyond a rough count (157 lines on the dose files fit).

My own forecasts, written before the runs: 5 of 7 right. Missed: that practice still helps uncharged once both sides are tuned; that switching decay off undoes at least 70% of the rescues (it was 10 of 16).

Raw files and programs of this review: `/private/tmp/claude-501/s/578582102183/scratchpad/review_origin1/` (predictions in PREDICTIONS.txt; temporary folder).
