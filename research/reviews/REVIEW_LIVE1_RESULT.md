# Independent review: the results of LIVE1 and FORESEE
*23 December 2026, 12:33 to about 13:00 local. Reviewer: a fresh agent without shared context. Own parser, own rule for "closed", own similarity, votes, filling and resampling. Figures per 100 problems, files resampled within fields, 95%. The figures of task 1 and the design of the engine check in 5 were written down before the outcome sections, score.txt, foresee.txt and after.txt were opened.*

## Main finding
**The verdict stands, computed exactly from sound data: "no more than a second order without memory was shown."** L2 − N +1.63 [0.98, 2.23]; L2 − X +0.24 [−0.81, 1.07]. I found no leak, no difference between arms except the bundle, and no wrong figure in the outcome tables. FORESEE's three "no" also stand by its own rule.
Two things are said too strongly (X "gains as much", "takes the whole lead"), and one figure is missing: **with an eighth of the stock memory closes *fewer* problems than no memory (P − N −0.48 [−0.99, −0.02]; just clear of 0, carried by sequences, not a registered contrast)**, so part of L2 − P is harm by a thin stock.
The "no" is a weak one: the error of L2 − X came out at .48, not the expected .34, so a true lead of 1.0 would have been seen in only about 55 of 100 runs, not 85.

## 1. Stamps, data, contrasts (computed, blind)
- Both receipts of both files verify offline against the texts at 0abb3e5 (05:34:31 GMT) and 7cabb8c (05:37:47 GMT); a copy with one word changed fails. Today's files begin byte for byte with the stamped texts. All hashes in both tables are right; no code file changed.
- Start of the run: 627 s of engine time lie in the first lane before 05:51:13, so the engine began at about 05:40:40 or a little earlier, after both stamps. The other stages follow each other without a gap.
- 119,569 lines, none double, none missing, no parse error, no proof refused by the kernel.

|contrast|pooled|numbers|sequences|maps|
|---|---|---|---|---|
|L2 − N|**+1.63 [0.98, 2.23]**|+2.31|+0.77|+2.02|
|L2 − X|**+0.24 [−0.81, 1.07]**|+1.42 [−0.28, 3.84]|−1.46 [−3.39, 0.29]|+1.07 [0.09, 1.76]|
|X − N|+1.40 [0.93, 2.01]|+0.89|+2.23|+0.95|
|L2 − P|+2.11 [1.76, 2.47]|+2.40|+2.15|+1.94|
|L2 − L1|+1.08 [0.72, 1.41]|+1.37|+0.72|+1.23|
|L1 − N|+0.56 [0.09, 1.01]|+0.95|+0.05|+0.79|
|L2 − D (3,600)|+4.67 [3.61, 5.82]|+5.17|+4.67|+4.17|
|D − N (3,600)|−2.69 [−3.46, −1.87]|−3.08|−3.00|−2.00|
|T − N (3,600)|−0.06 [−1.06, 1.13]|−0.42|+1.33|−1.08|
|H − N (3,600)|+11.47 [8.65, 14.55]|+12.33|+14.83|+7.25|
|M2 − B2 / M2 − X2 (6,543)|+3.38 [2.26, 4.48] / +0.47 [−0.74, 1.56]| | | |
|*not reported:* **P − N**|**−0.48 [−0.99, −0.02]**|−0.08|−1.38|+0.08|
|*not reported:* **L1 − X**|**−0.84 [−1.68, −0.15]**| | | |

All counts and point values equal score.txt; limits differ by at most .1 (other draws).

## 2. Were the rules kept?
Yes. The row is the right one; it does not hang on the draws (five more seeds: lower limit of L2 − X −0.78 to −0.85). Forecasts are scored rightly, misses included. The raw outcomes were committed before the scores.
**Wording to correct**

|where|says|should say|
|---|---|---|
|LIVE1, What this says, 2|"A second word order without any memory gains as much."|"No difference was shown (+0.24 [−0.86, 1.09])." Point 3 of the same list says so itself.|
|LIVE1, end|"the rival would take the whole lead"|most of it: 1.40 of 1.63|
|LIVE1, What this says, 4|"about a seventh"|about a sixth: 1.97 of 11.47 on the same 3,600 problems. A seventh divides two different samples.|
|LIVE1, What this says, 1|"more of them help more (… an eighth → all)"|add: an eighth is *below* none (P − N −0.48 [−0.99, −0.02], just clear of 0). So of L2 − P = 2.11, about .5 is harm by a thin stock. L2 − L1 (+1.08) is free of that harm, but still mixes amount, nearness and how the proofs were earned.|
|LIVE1, What this says, 2|growth "measured only against less memory"|true, but add: against X the same memory goes from −0.84 after one round to +0.24 after two. That gain is L2 − L1. Nearness grows along with it.|
|LIVE1, Power (stamped text: leave it, add a note to the outcome section)|"a true lead of 1.0 shows in about 85 of 100 runs"|that held for L2 − N (error .32). For the deciding L2 − X the error is .48: about 55 of 100.|
|FORESEE, 2|"There is nothing to win by withholding it"|nothing to win by withholding it *according to nearness*. The next sentence names 1.97 for perfect foresight.|
|HRLR_LOOP_V4.md|still describes LIVE1 as to come|see 7|

*Not declared as seen before the stamp:* nothing found. I cannot check whether anyone looked between the end of the run (07:27 GMT) and the commit of the raw data (10:32 GMT).

## 3. Leaks and fairness (computed)
- **All 119,569 bundles rebuilt with my own code: identical, order included**, P's and D's random draws too. None holds a later or refused fact, all hold 16 different facts, every line sent to the engine matches its bundle. Stocks come only from the other two blocks, so no problem's own proof is in its stock.
- **"Closed" is the same for all arms.** Refused for later facts: N 9.0, X 8.9, L1 8.8, L2 8.7, P 9.1% of kernel-accepted proofs. With every proof removed that uses any theorem of the 42,131 in the table at or after the problem, or any later fact the program lists (names outside the table, such as Lean.Grind.*, could not be placed): L2 − N +1.12 [0.48, 1.71], L2 − X +0.01 [−0.99, 0.80]. One number problem "proves" itself with its own internal theorem, in all five main arms alike.
- **(b) Stage 1 against stage 3: nothing but the bundle matters.** In stage 1 all X tries ran in one lane and all N tries in the other (the script splits odd and even lines). That could have been a flaw. But 1,214 pairs of arms have the *same* bundle in the same order, 999 of them across lanes, 405 across stages: all agree in "closed" and in the facts used. Of 3,722 pairs with the same facts in another order, 1 differs. The limit counts steps, not seconds.
- *Only engine times differ.* On equal facts maps took 28 ms in stage 1 and 39 in stage 3. So milliseconds must not be compared between stages; LIVE1 does not do so.

## 4. Repeat with the engine
90 tries of 45 problems where L2 differs from X or N, one lane, shuffled: **90 of 90 the same** in "closed", facts used and later facts. (Only tries under 3 s were drawn.)

## 5. Other explanations, and addition (a)
- **The lead over N is not carried by** the largest files (+1.57), repeated names (+1.50), solver theorems (+1.66) or restatements (without the 1,484 problems whose bundle holds an earlier fact with the same symbols: +1.30 [0.65, 1.90]). No single file moves it outside 1.54 to 1.73.
- **The draw with X is not one accident, but the fields disagree:** numbers and maps lean to memory, sequences to X (differences between fields: p about .05). One sequence file (427 problems, lists of ranges) alone moves L2 − X from +0.55 to +0.24. Without it the interval still holds 0.
- **Memory is not just re-ranked resemblance.** Of the 642 problems L2 closes and N does not, 237 proofs use a fact beyond place 64 of resemblance; in only 37 did X's bundle hold one of the new facts used.
- **Does memory add on top of X? Exploratory.** Every figure in "Seen afterwards" is right. But a union of tries always grows, and there the pair without memory (B2) was a weak rival. So I ran the missing control small: 1,000 random problems that N *and* X fail, two other orders without memory in every fourth place, each my only choice, each bringing 4 facts N and X did not have (L2 brings 3.5). 2,000 tries, 4 minutes.

|third try, after N and X failed|closes of 1,000|L2 minus it|
|---|---|---|
|L2, own memory|47| |
|Z2, cosine of the statements' symbols, no memory|35|**+1.2 [−0.4, 2.6]**|
|P, an eighth of the stock|20|+2.7 [1.6, 3.8]|
|Z1, the facts stated last before the problem|13|+3.4 [2.2, 4.6]|

  *My forecast, written before the run:* L2 4.5%, Z1 2.5%, Z2 2%, L2 above both .7. Came: 4.7, 1.3, 3.5; L2 above Z2 not shown. Missed on Z2, the arm that matters. *Changed before the run, no outcome seen:* as first built Z1 and Z2 brought only 2.8 and 1.1 new facts, which would have favoured memory; I made both skip facts N or X already had.

  So "*any* third order would do the same" is false (Z1; D closes only 12 of 2,554), but **a sensible third order without memory brings about three quarters of what memory brings, and more is not shown.** The suggestion has some support, not enough for a claim. It concerns a *third try*. Whether X and memory can share one bundle of 16 was never run.
- **T:** L2 − T +2.03 is right. T's stock also holds problems the engine cannot close, so "own proofs are better" may only mean "facts this engine can use are better". LIVE1 marks its reason as untested; fine.
- **What the result excludes:** a lead over X above about 1.1 with this engine, 16 places, a quarter share, two rounds. It does not exclude a smaller lead, a lead with more rounds, or memory beside X.

## 6. FORESEE
- **Right by its rule: no, no, no.** Slopes agree within .1 (ties). The remark that the program's own line says too much is correct: X − N +1.20 [−0.58, 3.17].
- **Nearness is above all a signal of easy problems:** N alone closes 10% in the farthest fifth and 48% in the nearest (slope +46). FORESEE.md should say so.
- *Exploratory:* **within files** nearness does tell memory from X: L2 − X +2.80 [0.76, 4.55], X − N +0.17 [−0.93, 1.57]. Across files the difference drowns. So question 1 depends on the cut.
- **The switch is fair but weak:** it withholds memory from only 8 to 24% of problems, and falls back on N, not on X, which is now the rival. It does beat a random gate of its size (+0.19 [0.09, 0.31], in foresee.txt, not in the text).
- *Exploratory, seven signals tried, against the note's own rule that none is tried further on these data (the brief asked for it):* **how concentrated the votes are** (first fact's share of all votes, known before the try) tells much better where memory beats X: slope +6.25 [4.17, 8.56], in all three fields (+7.0, +7.1, +5.2), within files (+5.9), with the strict filter (+4.9); X − N −0.66 [−1.92, 0.34]. Lower half L2 − X −1.57 [−3.02, −0.46], upper half +2.04 [0.89, 3.08]. The same signal in the other arms' own votes, against X (all files / within files): L1 +2.70 / +2.16, P +3.41 / +2.53 (all four above 0), T −0.09 / +6.28, **re-dealt D +3.38 [0.18, 5.80] / −0.36 [−4.29, 3.07]**. So across files even re-dealt proofs show the slope; only within files does the control stay flat. That makes it a weaker lead than the first figure suggests. **Acting on it is not shown to pay:** a switch between L2 and X with its cut chosen on other files gains +0.68 [0.09, 1.29] over X, but simply taking the better arm per field gains +0.76. This is a hypothesis for fresh data, no result.

## 7. What may be claimed, and what follows
- **LIVE1.** "With this engine and 16 facts per try, facts taken from the learner's own proofs of similar problems close 1.6 more problems per 100 than plain resemblance, and two rounds of proofs give more than one. A second order of resemblance without memory gives 1.4. That memory is worth more than such an order was not shown; a lead above 1.1 is excluded." Not: that they are equal, that discovery gets cheaper, that structure is used.
- **FORESEE.** "Before trying, nearness tells where memory beats plain resemblance. By the fixed rule it was not shown that this is about memory, and withholding memory by it saves nothing."
- **HRLR_LOOP_V4.md.** Not the last row, so stages 1 and 2 do not start and no download is asked for. Stage 0 needs its outcome; the rival everywhere is S′ *with* X; "a thin stock can do worse than none" belongs in it; the line on nearness needs the live figures.

## (c) The next decisive test
*Written before I saw that a draft LIVE2 exists; only the wording of the kill rule was made stricter afterwards.* **None is due by the table.** The row asks for no confirmation; it says no claim, and X joins the rival.
**The same test again on these three fields would be a forking path.** The engine is exact, so the same blocks give the same answer. New blocks use the same problems and files, and the files make the error. Any new arm would be chosen by someone who has seen these outcomes. Version 4 itself says the fields are used up.
**One use of the old fields is legitimate: a test that can only kill.** If the *upper limit* of memory minus a sensible third order without memory falls below a size fixed beforehand (say 1.0), "memory on top of X" is dropped. "Not shown" alone must not drop it: that would kill a true lead of 1.0 about half the time. If memory does beat it, nothing general is claimed; that only earns a stamped test on a library nobody has opened. There: rival = S′ with X and a third order without memory; arm = the same with memory in the third order's places; first contrast = arm minus rival; vote concentration as the one signal, cut fixed beforehand. For a lead of 1.0 with a chance of .8 that needs about 1.8 times the files of LIVE1 (355), for .5 about seven times. That download would be a new decision of the owner, not a consequence of LIVE1.

**`LIVE2.md`** (58d4e34, found after I had written the above; its part A was already running, I looked at no outcome of it). It asks the right question and fits the paragraph above. Splitting seen from unseen problems is a fair way to *choose the rival*. It does not make a confirmation on these fields: both halves share the same files, and the question came from LIVE1's outcomes. Before part B is stamped:
1. **The "unseen" half is not unseen for memory.** L2, L1 and P were run on it. Of its 6,343 problems that N and X fail, L2 closes 270 (4.3%). On the seen half L2 foretells the *count* of the memory try (where X2 failed: L2 271, M2 277 of 6,195; they differ on 142 single problems). So M3's level is about known now; only the rivals are open. Say so.
2. **My engine check touched it too:** Z1 and Z2 on 489 problems of that half (511 of the seen one). Declare it, or leave those problems out.
3. **Add the cosine order (my Z2) as a rival.** It came nearest to memory (35 against 47 of 1,000) and is not among LIVE2's arms. My Z1, much like F3, was weak (13).
4. **Expect too little power.** Where X2 failed, the error of M2 − B2 is .51. With about 6,200 problems a true lead of 1.2 then shows in about 65 of 100 runs, 1.0 in 50. The table needs an "undecided" row with an upper limit, as LIVE1 had. **Part A's stop rule has the same fault:** it closes own memory on a bare count against the best of five rivals, without an interval, and picking the best of five favours the rival by luck.
5. **Fix the reach of a yes in the text:** "on these three fields, as a third try". No claim that discovery gets cheaper, no download by itself.

## What I could not check
- Whether scoring really ran only once, and whether anyone looked at outcomes before the raw commit. Only the two rule texts carry outside time stamps.
- The masked pilot, the machine's load, and FORESEE's trial on invented outcomes (I saw no output of either in results/LOOP3 or its live1 folder, and did not repeat them).
- The Lean program was read and run, not rewritten. The accept list was used, not remade.
- Z1 and Z2 are my choices; another third order could do better or worse. 1,000 problems cannot settle a difference of 1.
- Engine used: 255 s in one lane, 2,090 tries, imports included. LIVE2's own lane was running beside it, which I noticed only afterwards; outcomes count steps, so only times could suffer.
