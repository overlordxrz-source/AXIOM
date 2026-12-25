# Review: how many sets does T1 need under its present rule?
*26 December 2026, independent checker, no part in the sheet or in the two answers. Paper computation in made-up worlds; nothing about HRLR itself was measured. Programs `c1.py` to `c12.py`, outputs and forecasts: session scratchpad `sets/3/` (temporary: copy it, with `sets/1` and `sets/2`, if it is to be cited).*

## Answer
**450 holds only in part, and only with four answers per problem and arm.** One problem per kind, four answers:
- **Stopping a useless relative:** 450 is enough if the near relative helps by 7 to 10 points (needed: 290 to 420). If it helps by only 5, 410 to 550 are needed.
- **Seeing a lead of 7:** 450 is enough only if the control package (both lists, no pairs) is worth nothing (260 to 340). If it keeps 3 points, the case an earlier reviewer warned of, **460 to 630** are needed when each text has its own luck with a single problem (at 450 the pass then comes in 66 to 77%), and **330 to 390** when package and control package share that luck. They contain the same far example, so some of it is shared; how much, nobody knows.
- **Seeing a lead of 5** (control 2): **860 to 1,150** with own luck, 620 to 730 with shared luck. 450 is too few either way. With own luck it passes in 36 to 48% there, and in 5 to 6% it is *stopped* although it helps.

**Replace 450 by: plan with about 630 sets for a lead of 7 (this also covers the stop) and about 1,150 for a lead of 5, four answers each; then let the width of *package minus control package* in the first 60 kinds correct the number, probably downwards.** These are the upper ends of three middling worlds, not safe limits: in the kindest and harshest worlds tried the numbers are 240 to 890 and 440 to 1,670. With **one** answer: 1,070 to 1,280 and 2,010 to 2,400.

## Numbers I would stand behind
Kinds needed for 8 right verdicts in 10. First the range over three worlds (agent 1, agent 2, the older table's split of chance), in brackets kindest to harshest world.

|case|1 per kind, 4 answers|2 per kind, 4 answers|1 per kind, 1 answer|2 per kind, 1 answer|
|---|---|---|---|---|
|A: package 7, control 0|258–341 (137–489)|140–184 (72–291)|593–703 (493–962)|312–365 (249–530)|
|**B: package 7, control 3**|**462–628 (239–887)**|**253–331 (126–525)**|1,071–1,278 (889–1,754)|559–665 (445–955)|
|C: package 5, control 2|858–1,152 (441–1,665)|466–620 (230–976)|2,012–2,399 (1,664–3,234)|1,040–1,236 (829–1,785)|
|D: package 10, control 5|246–331 (131–471)|135–176 (69–280)|569–685 (473–929)|297–357 (240–508)|
|E: useless, near +10|291–389 (150–558)|159–210 (80–336)|684–810 (559–1,105)|356–419 (284–607)|
|F: useless, near +5|409–549 (212–788)|225–295 (112–471)|961–1,138 (791–1,566)|496–590 (402–854)|

*Kindest:* difficulty .8 shared, no text luck, kinds differ by 5 points. *Harshest:* .3, .3, 20 points. The "2 per kind" columns assume that every problem has texts of its own; see point 4. **All B and C numbers here are with own luck, so on the high side.** With wholly shared luck, four answers: B 334–389 and C 624–732 at 1 per kind, B 188–216 and C 349–404 at 2; E and F hardly move. A, D and one answer were not run that way.

## 1. Does the sheet state the rule? Yes, word by word in its logic
Nothing in pass, open pass, stop, "beats" or "below 5" is wrong. Points where the sheet decides something the rule leaves open, or leaves something out:
- **"The best of nothing, random and false".** The sheet takes the one with the highest mean *in this run*. The rule does not say so. It is the natural reading, but it matters greatly: if the relative had to be below 5 against *all three*, E goes from 310 to 687 and F from 439 to 733 (this and the next point: agent 1's world, one problem, four answers). Write it into the rule before registering.
- **Random and false example are worth exactly 0.** If only these two help by 2 points, B rises from 493 to 625. If every text helps by 2 more, B stays about the same (465) and E goes from 310 to 362.
- **`nothing` solves 45 of 100** is an assumption, and close to the worst: a solver at 25 needs 13 to 18% fewer kinds, one at 65 about 6 to 10% fewer.
- **"Kinds differ by 10 points"** is applied to every pair of arms. The older table let the three forms move as one block and all else stand still. With few problems per kind this hardly matters.
- **The first step with 60 kinds is missing** (only the width is read, the final number follows). It costs almost nothing (79 to 80% instead of 80%) but the number read off is loose: for a true 492, between 335 and 680 from one comparison, 415 to 578 if the widths of ten are averaged.
- T1 runs only after a pilot has shown that the near relative helps. That makes F (near +5) the less likely of the two stop cases. The sheet does not say so.
- "Method in one sentence" is left out; it decides nothing. The false relative is in the sheet, but missing from the *list of a set* in SOURCES section 3 (see point 4).

## 2. Where do the two disagree by more than a quarter? In none of the 48 cells
Largest ratio 1.19 (one answer), 1.09 (four answers). My own program, written without theirs, gives agent 1's numbers in agent 1's world and agent 2's in agent 2's (wanted verdict 79 to 81% at their numbers, 3,000 runs, 7 cells for each). The gap is a choice, not an error: agent 1 lets difficulty be shared by .6, agent 2 by .7, and agent 2 also lets whole kinds differ in difficulty. The first makes about four fifths of the gap with one answer, about half with four.
Two **side tables** do differ by more than a quarter, also by choice:
- "Leads move together", 8 per kind, four answers: E and F 46 and 61 against 67 and 91. Agent 1 lets the random and false example move along, agent 2 does not. I get 46 and 61, and 67 and 91.
- "Kindest world", C: 442 against 573. Agent 1 sets text luck to 0, agent 2 to .05. That step alone moves C from 439 to 612 in my program.

**Programs checked:** interval over kinds with K−1, best of three chosen anew in each run, right-or-wrong answers, stated lead equal to the lead that arrives: all right in both. No error found that moves a number. **But their agreement is not proof of the world:** both chose the same kind of model and the same small text luck (.1). The older table had .185, and with four answers this is what moves the number most. My ranges therefore include it. **Both also gave package and control package separate luck, although they share the far example.** That is no error against the sheet, but it makes B and C come out high by up to a quarter in their worlds (over a third in the older one).
**What replaces the guesses:** with one problem per kind, sd² = (how often two arms disagree) − (1 − 1/answers) × (how often the same text asked twice disagrees) − lead². I confirmed agent 2's formula (it leaves out the small last term). Kinds = c × sd², c about 2,350 A, 4,240 B, 7,900 C, 2,700 E, 3,800 F. Two shares from a pilot, or the width after 60 kinds, settle most of the range. For B and C it must be the pair package and control package; a pilot with nothing, random and near cannot show it.

## 3. Where 450 came from
It was a **stop** number, for four answers and a near relative worth 7 points, read from a coarse list (400, then 450). The same program at finer steps crosses 80% between about 400 and 450.
- *Stop:* the new pass rule does not move it at all (416 under both rules, in my rebuilding of the old world).
- *Lead of 7,* old split of chance but every pair spread by 10 points, own luck: 327 under the old rule; 342 under the new one if the control is worth 0; **624** if it is worth 3.
- *Lead of 5:* the old "800" is partly an accident of the draw: the program's package lead arrived as 4.7, not 5. With exactly 5 it gives about 630. Under the new rule with a control worth 2 it is 1,152 (own luck) or 732 (shared).
- *If the far relative alone is as good as the package,* the new rule is easier than the old one (480 instead of 628 at a lead of 5), because it opens a second way to pass.

**For LINKS1:** its upper end is 212. With one problem per kind and four answers B and C stay above that in every world tried (239 at the least), the other cases in all but the kindest. So "closed for the part looked at" does not depend on the correction.

## 4. Is one problem per kind usable?
**By the statistics, yes.** The interval runs over kinds, so one difference per kind is enough; it even needs the fewest problems. **As material it is the wasteful shape,** because kinds are what is scarce, and a set already contains more than one problem:
- A set needs **five** things, not four: problem with a checkable answer, worked far relative, worked near relative, dictionary, *and a false relative*, which both pass and stop use.
- The near relative is itself a worked problem from the same field. **If it also has the same build and a checkable answer, let the two problems serve as each other's near relative.** Then nearly the same material gives two problems per kind. What is added is a second dictionary.

**One near relative for several problems of the same kind costs a pass nothing:** the near relative is not in the pass rule. With 2 problems per kind B stays at 268 and C at 497, with 4 at 156 and 290 (agent 1's world); only F rises, 238 to 256 and 140 to 166. So the number of sets falls from about 490 to about 270 or 160. What costs something is sharing the far and false relative too (case B, four answers, own luck between the arms; half to all of a text's luck common to the problems of its kind):

|problems per kind|kinds, every text its own|kinds, relatives once per kind|pieces to write or find, agent 1's world|
|---|---|---|---|
|1|462–628|the same|about 2,460|
|2|253–331|**278–433**|2,060 to 2,260|
|4|148–186|189–343|2,190 to 2,650|

The third column is higher because a lucky or unlucky text then hits all problems of its kind. Two problems per kind with shared relatives still save 31 to 40% of the kinds and four save 45 to 60%, while the writing stays about the same. For C at 2 per kind: 520 to 808. If package and control also share their luck: B 195 to 246 at 2 per kind, 126 to 177 at 4; C 362 to 465 and 234 to 337.

**One near relative for several kinds** (allowed, since "near" means same field and method, not same build): the number of kinds does **not** fall. The near relative enters only the stop rule, never a pass; even a certain near relative leaves E at 309 instead of 310. Only the writing falls: with 4 kinds per near text the stop chance goes from 79 to 78% at +10, but from 75 to 67% at +7 and from 80 to 69% at +5 (agent 1's world; in the older one 77, 63 and 61%). The interval for "near beats random" must then run over groups of kinds that share a text; that is a change of the rule and must be fixed beforehand. Giving a near relative to only half of the kinds costs more (76, 57 and 54%).

## 5. Text to put in place of the old one (SOURCES section 3, ASSESSMENT section 8)
"~~About 450 sets.~~ With one problem per kind and **four answers per problem and arm**: plan with about 630 sets for a lead of 7 if the control package keeps 3 points, about 1,150 for a lead of 5 (330 to 390 and 620 to 730 if package and control share their luck with single problems, which the first 60 kinds will show); a useless relative is stopped with 290 to 550. Assumed, not measured; kindest and harshest worlds: 240 to 890 and 440 to 1,670. With two problems per kind that serve as each other's near relative: about 280 to 430 kinds for a lead of 7 (195 to 246 with shared luck). Each set also needs a false relative."

## 6. What I did not check
- Whether any of these worlds is like a real solver. Every number rests on assumed leads, spreads and shares of luck.
- The agents' side tables beyond the cells named here; their "other shapes of the world" runs I read but did not repeat. My kindest and harshest columns come from the bell-curve step only; of my other new numbers eleven were run again with right/wrong answers (79 to 81%).
- Two brothers as each other's near relative were modelled only as "relatives once per kind", not as an exchange. Whether brothers with the same build exist in any source is a question of material.
- T3 and T5, which also carry numbers of kinds. The error of a single number is about 3%.
- How much luck package and control really share, and any world in which the *lead* of the two moves together from kind to kind as well (that would lower B and C further where there are many problems per kind).
- *My forecasts:* six of eight right. Wrong: how the gap splits, and the "all three" reading (I said at most 40% more, it is about 120% for E). The shared luck was pointed out to me by an adviser after my first draft.
