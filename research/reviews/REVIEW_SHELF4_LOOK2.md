# Independent review of SHELF4 (A), LOOK2 (B) and HOLE1's finder figure (C) (27 December 2026)
Reviewer: a fresh agent that produced none of this. Packet: [PACKET_SHELF4_LOOK2](PACKET_SHELF4_LOOK2.md). My programs and all outputs: `results/SHELF4_LOOK2_review/` (`own_*.py`, `own_*.txt`, `replay/`). The model was not run again: the kept inner states were taken as they are.

**Words used.** *Inner step 29*: the numbers inside the local model after its 29th layer. *Centring*: taking away the average of a group of texts before comparing. *Own notes*: notes written from the possible rules of that story's kind. *Place*: 1 + how many of the 4,000 strangers' passages lie nearer to the story. *Factor .06*: own notes stand at .06 of the place of the others (geometric mean). *Dealt anew*: stories are given to kinds by lot, to see what chance alone does.

## Verdicts in one table
|claim|verdict|
|---|---|
|**A. SHELF4**|**Established with caveats:** (1), (2), (3) and the registered label. **Not established:** (4) "a weak hint", and (5) "there the note is the cheaper way"|
|**B. LOOK2**|**Established with caveats:** label and B1. **Established:** B2 and B3 (both proved; one step of B3's proof was missing and is given below). **Wrong:** "the label would have been BUILD HELPS"|
|**C. finder of HOLE1**|**Established with caveats**|

## 1. Replay
|step|verdict|evidence|
|---|---|---|
|A ranks|PASS|`rank.txt` identical, every line|
|A controls|PASS|made-up states, seeds 1 and 2: STYLE OR NOTHING twice (factors 1.08 [.83, 1.40], 1.19 [.81, 1.74])|
|A counts|PASS|`pays.txt`, `pays2.txt` identical|
|B|PASS|`cheapest6.txt`, `cheapest7.txt`: all result lines identical. Only the shell's timing line, a warning of numpy and the copied source line under it differ|
|B afterwards|PASS|`cheapest_more.txt`, `power2.txt`, `cheapest_check.txt` identical|
|C|PASS|`finder_far.txt` and `far_orders.json` identical (the old order file was removed first)|

The first try of A and C on my copy failed because `match1.py` also needs `results/STRIP1/questions2.json`; the packet does not name it. No fault of the results.

## 2. Key figures with my own code
- **A:** own middle place 84, others 2,528, middle kind 116, factor .061 [.015, .254]: the same (`own_a.txt`).
- **B:** costs and scoring written anew, nothing imported (`own_f.txt`). Same networks: .453, .560, .622, .755, .828, .854 (n = 6) and .494, .616, .665, .727, .821, .849 (n = 7), all as printed. **Fresh networks** (other seeds): build .571 and .621, number of settings .750 and .739, look and number .834 and .794, with build .864 and .807. The label comes out again.
- **C:** 23 of 38 = .61, shared words 10 of 38 = .26: the same (`own_c.txt`). *My own slip, on record:* a first run read step 36 instead of 29 and gave 22 of 38; kept as `own_c_WRONG_STEP36_for_C.txt`.

## 3. The eight points
### Point 1, A1: is "own ahead of other kinds" made by the centring? **PASS, with one wrong premise**
- Leaving the story itself out of the average changes nothing, and cannot: it gives 12/11 times the same vector. That test is empty.
- Average from only 6 other stories, 40 draws: factor .066 (.053 to .086). From 3 others: .078 (.041 to .119).
- Stories dealt anew to kinds: average factor 1.01, 95% from .32 to 2.48; none of 20,000 deals is as good as .061. So the centring does not make the lead.
- Notes also freed from what all notes share: factor .032 [.007, .152]. The lead is not manner.
- Range: own ahead in 12 of 12 kinds; turning signs of kinds, exact, 1 in 4,096; kinds drawn anew .017 to .194; without the best kind .090 [.026, .313]. The t-range is fair.
- Average from the stories of SHELF1: NOT RUN, those states are no longer there.
- **The place itself does hang on the centring.** Middle kind: 116 as registered; 68 to 180 with 6 other stories, 48 to 252 with 3, 30 to 435 with 1.
- **Wrong premise:** *"centred and scaled as in SHELF1 and HOLE1"*. SHELF1 took away **one** average of all texts (`experiments/shelf/shelf1.py`, line 62). Centring the two sides apart comes from INNER5 and HOLE1's finder. With SHELF1's way the registered rule prints **FINDS** (middle kind at place 1, `label_with_shelf1_centre.txt`). That FINDS would be false, since notes of other kinds stand at 1 too. So the label is the label *of the centred-apart finder*.

### Point 2, A5: is the note cheaper on the shelf of 4,000? **FAIL as stated**
The price (reading a fifth of writing) agrees with HOLE1. The sentence *"there the note is the cheaper way"* is still too strong:
1. It needs a second reader that picks the right note out of 100 without error. Nobody tested one. If it hands over the right one half of the time, all 77 cases come to .49 at the price of 1.4 askings; 1.4 askings alone give .47 to .51 (`own_c.txt`).
2. The .54 holds for 41 cases chosen *because* the note was in view. One pays for reading in all 77, and only 39 have the note among the first 100. Over all 77, with a perfect reader: .56 against .47 to .51.
3. HOLE1's own question on all 77 cases is NOT SETTLED (+.14 [-.04, +.32]). A calculation on top of it cannot be firmer.
4. More than one further asking was never made; the text says so.

What holds: in the 41 cases the note beats 1.4 askings by about .2 (kinds drawn anew: .05 to .43), *if* the reader is perfect. "Not decided" for the whole shelf is right.

### Point 3, A4: eight passages from three stories. **FAIL: no hint is left**
With stories as units (all 1,320 ways of giving three stories to the passages): a geometric mean of 760 or better in **.295**; two or more among the first 100 in **.25**; the three stories weighted alike **.21**. "4.5 of 100" took the eight as separate. Without centring apart the passages stand better (geometric mean 235, two at 15 and 22 that otherwise stand at 4,000 and 3,919), but that is not special to their stories either (.43).

### Point 4, B: honest forecasts, number of groups, label. **PARTIAL**
- *Label:* PASS. By the registered rule it is right, on fresh networks too. With networks as units, count less build is .17 to .22 (n = 6) and .06 to .17 (n = 7); what the rule's build adds is .019 to .032 and .015 to .040, below .05.
- *The first label could not be won:* BUILD DECIDES asked for .80, but no property of the rule alone can pass .69 (n = 6) or .74 (n = 7). Its absence teaches nothing.
- *Out of sample:* the same rules stand in both halves. For rules **never seen** (20 splits, rule and mirror image kept together): most frequent .45 / .50, rule's build .55 / .61, look .55 / .60, number of settings .74 / .72, look and number .74 / .72, with build .75 / .74. So the .83 and .85 of the table are partly memory of the rules. The order build below count stays.
- *Correction 2 is not right:* the same count put into **three** groups, chosen on the learned half, foretells .755 and .727, exactly as much as with 50 and 91 groups. Ten groups cut at powers of two give .70 and .70. The count lost in the author's test because ten *equal* groups cut in the wrong places, not because they were fewer.
- ***"With this reading of build the label would have been BUILD HELPS"*: FAIL.** The rule asks for .05 at both sizes. The build of the case adds .0713 at n = 6 but **.0475** at n = 7 (halves exchanged: .0459). The label would have been **MIXED**.

### Point 5, the two proofs. **PASS, one step missing**
- **B2.** *If:* a way of asking that tells 2^D equally likely settings apart needs at least D questions *on average*; the list needs D. *Only if:* with fewer than 2^D settings some string of answers never occurs; take its longest beginning that does occur; there the next answer is forced and that question can be left out, so free choice is strictly cheaper. Correct. In the text, "the last place" should be "a place", and "halves at best" needs "on average".
- **B3.** The text says without reason that a function which respects majority hangs on at most one thing. True, and short: if turning thing *i* changes *f* at a setting *a*, take any *b*. The majority of *a*, *a with i turned* and *b* is *a* with its *i* set as in *b*. The first two values differ, so *f(b)* equals *f* there, and *f* depends on *i* alone. "Equalities and opposites" must also name **things that are fixed**.
- **Own program, every set, no networks** (`own_b.txt`): n = 3 (255 sets) and n = 4 (65,535 sets): B2 broken 0 times; B3 broken 0 times on 165 and 4,169 sets kept by majority. Functions of 2, 3, 4 things that respect majority: exactly 6, 8, 10, none hanging on more than one.

### Point 6: is it known? **Very likely, from memory, nothing looked up**
B2 is the elementary fact that an average number of yes/no questions meets the information bound only when every question splits evenly. B3's missing step (what goes with majority depends on one thing) is standard in the theory of Boolean operations, and sets kept by majority are the solution sets of conditions on pairs. I know of no place that states B3 in this form. It should be called an easy consequence of known facts, not a discovery.

### Point 7, C: right note, count, chance, range. **PASS with caveats**
- 38 notes, one for each rule; 23 against 10 among the first six; blind 6/38 = .158; stories dealt anew .158, and none of 20,000 deals reaches .61.
- Difference +.34. Kinds drawn anew **+.18 to +.53**; kinds with equal weight +.35 [+.14, +.57]; rules as units +.16 to +.53. Only step 29: 15 rules, only words: 2.
- Words centred in the same way do not catch up (.24; also scaled .29).
- *Caveats:* the story does not say which of its rules is missing, so the finder brings notes of the **kind**, not of the right rule as against its sisters. Without centring apart step 29 has .45. For the 19 rules that were really missed it is 11 against 5. The notes were written from the rules.

### Point 8: see section 4. **PARTIAL**

## 4. Sentences that must be changed
**SHELF4.md**
|sentence|why|instead|
|---|---|---|
|"centred and scaled as in SHELF1 and HOLE1"|SHELF1 used one centre|"as in HOLE1's finder; SHELF1 used one common centre, with which every note stands in front"|
|correction 1: "all 38 notes, own and others, stand before all 4,000"|true for .67 of the pairs; the worst place is 39|"nearly all; none behind place 39"|
|correction 1: "Manner is the strongest thing"|the notes differ from manual pages in subject and length too|"what separates told texts from manual pages (manner, subject, length)"|
|correction 1: "step 29 then leads words by .10 [.03, .38]"|words centred this way are a broken measure: own notes at 2,746, *worse than blind*. Against words gathered in 200 joint directions the factor is 1.70 [.29, 10.0]|"not shown to lead words, whatever the treatment, except where the treatment spoils them"|
|point 4: "a weak hint, too far back to use"|.21 to .30 by lot with stories as units|"no sign"|
|correction 3: "there the note is the cheaper way"|point 2 above|"by calculation cheaper in the 41 cases with the note in view, if a second reader picks it from 100 without error; over all cases not shown"|
|"a good *first sieve*"|loses 9 of 19 rules (10 rules from 9 kinds; .5 by lot). Plain words in 50, 100, 200, 400 joint directions keep 11, 8, 10, 7, without any model|"a coarse sieve, no better on this count than a words method"|
|correction 4: "asking again hardly helped and the note did in three rules"|4 to 5 cases each, picked after seeing; HOLE1's review says the news and walk notes tell the rule nearly in its words|add both|

**LOOK2.md**
|sentence|why|instead|
|---|---|---|
|"the label would have been BUILD HELPS"|.0475 at n = 7|"MIXED"|
|"The count won partly by being finer … level with the build of the case"|three groups do as well as 50|"cut into ten equal groups it loses; cut in the right places three are enough"|
|"in every one of the three sizes"|the log holds two sizes|two; my run at n = 5 agrees (`replay/more5.txt`), and it is proved|
|the proof in correction 5|a step and the fixed things are missing|as in point 5|
|".83", ".85", "15 of 100 cases are still foretold wrongly"|holds for rules seen while learning|add: for new rules .74 and .75 (n = 6), .72 and .74 (n = 7)|
|"666 of 666 cases"|n = 5 only|say so; at n = 6 and 7 the log has 1.00 as well|
|"a theorem says that a hidden property decides whether *any* efficient method exists"|under the usual assumption that P is not NP, and for *finding a solution*, not for *finding out which one was picked*|add both|
|"the build of the *rule* … does not decide the cheapest way"|no property of the rule alone could|add that|

## 5. Overall
**A. Established with caveats.** The lead of own notes over other notes is real, large, and not made by the centring. The place 116, and so the label, belongs to this one way of centring, which needs a handful of other stories. The notes were written from the rules. No sign that it works on passages nobody wrote for the purpose. The saving is not shown.
**B. Established with caveats.** Figures and label hold, on fresh networks too; B2 and B3 are proved. The counterfactual label and the reading of correction 2 are wrong. The .83 to .85 are for known rules only. One small puzzle world.
**C. Established with caveats.** .61 against .26 holds, with a range well above zero. It is about notes of the same kind, written from the rules, on a shelf of 38.

**Not checked:** the reading of the texts by the model, HOLE1's outcomes, the wording of the 38 notes, the choice of the 8 passages.

## 6. For a layperson
- **A:** "Among 4,000 pages from computer manuals, a small language model's inner workings put notes that we had written to fit a story much nearer to it than notes written for other stories, but usually not near enough to be found without a second look, and we saw no sign that it finds fitting pages that nobody wrote for the purpose."
- **B:** "In one small family of yes/no puzzles, the type of rule told us less about the cheapest way of asking questions than the number of answers still possible did, though for some puzzles their hidden structure settles exactly whether a fixed list of questions is good enough."
- **C:** "With 38 notes to choose from, the model's inner workings put a note made for the story among the first six in 23 of 38 cases, counting shared words did so in 10, and pure chance would in about 6."
