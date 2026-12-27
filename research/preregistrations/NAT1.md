# NAT1: does a partner that nobody wrote for it fill in a missing rule? (registered 27 December 2026, 18:37, before any rule was cut out; forecasts #515 to #517; pilot)
**Fundamental question:** HRLR. On the list as *never done: a note not written from the answer fills in a missing rule.* RATE1 found that two freely written notes from different fields sometimes tell the same rule. Is that only an opinion of two judges, or can a solver *do* something with it?
**Nearest tried:** [HOLE1](HOLE1.md) (22 of 41 with a fitting far note, alone 11), different now: there the far notes were written *from* the missing rules; here nobody knew of any pair. [RATE1](RATE1.md) only counted. BLIND1: free notes against 38 given rules, 0 of 40.
**Why before a better finder** (RATE1 registered "first the finder" for THIN): if the *true* partner, handed over, does not help, no finder is worth building. No shelf and no finder take part here, so that decision is prepared, not overruled.
**Competing explanations:** the solver knows such rules anyway (own ideas); any other note loosens its thinking (note by lot); a note with the same words does as well (nearest by shared words).

## Run ([program](../../experiments/rate1/nat1.py) with all prompts)
1. **Material:** the 25 notes of RATE1's 17 confirmed pairs, 11 rules. One Opus call takes the shared rule out of each note; it sees the rule in general words, not the partner. I read the cuts *before* the solver is asked; a note whose rest still tells the rule is struck and named here.
2. **Solver alone first:** Haiku 5.5 names three rules for each hole, twice, in 8 calls; notes of one rule never share a call.
3. **Two judges** (Sonnet, Opus), blind to the arm, say which of the three states the rule. *Found* = both say one does.
4. **NO ROOM**, and the end: fewer than 8 notes or fewer than 5 rules in which neither draw found it. Otherwise **ROOM**: those notes, at most two for each rule by lot, go on.
5. **Four arms, twice each, same calls and grouping rule:** *again* (nothing), *partner* (one partner, by lot if there are several), *words* (nearest by shared words among notes that no judge called SAME or PART and that belong to none of the 11 rules), *lot* (one such note by lot). The solver is told that the other note may or may not help. Judged as in 3, all arms mixed.

**Changed after the cuts were read and before the solver was asked** (the cuts hold details of the field that no partner can know: four feet, butter smell, a coloured band): the judges now see the rule *and its deciding part in general words*, as the RATE1 reader had put it, and give two answers: which proposal contains the deciding part (**this decides**, *found*), and which states the whole rule with its details (beside). This makes *found* easier for all arms, own ideas included, so ROOM less likely.
**Cuts read** ([file](../../results/NAT1/cut.json)): no rest tells its rule, none struck. Several rests ask about the very thing on which the rule turns (124: signs that cannot be read; 221: gaps in the papers; 168: a needle overlooked); that helps every arm alike.

## Reading (share found, the *rule* is the cluster, t with rules less one)
**PARTNER FILLS IT:** partner less again at least .25 and partner less lot at least .15, both lower ends above 0. **NO:** upper end of partner less again below .25. Else **NOT SETTLED.** Beside, no label: words against again; the first place alone; either judge.
On made-up solvers with 7 rules the label FILLS comes in 0% if the partner does nothing, 30% if it lifts .1 to .4, 86% to .6; NO in 76% if it does nothing.

|outcome|what changes|
|---|---|
|NO ROOM|free notes about known trades hold nothing this solver would not think of. No larger shelf of such notes; the material must hold rules the solver cannot know|
|PARTNER FILLS IT|the link is worth something once found. Next: a shelf of a thousand notes or more with finders side by side: a large model that reads everything, step 29, step 0, shared words, lot, with every token charged|
|NO|the likeness that judges see is no help to this solver; no finder is built for it|

**Limits known now:** only 4 of the 11 rules join really far fields, so nothing general can be said about far links; the partner is handed over, finding it costs nothing here; pairs were chosen because judges called them the same, so a yes says that the solver *takes up* an unmarked relative, not that relatives are common; the solver is a small model of the family that wrote and judged; one note in view, not six.
**Void:** a call without a usable answer or with a stray tool is asked once more. **Cost:** 1 + 8 + 2 calls, then 16 + 2.

# Result (27 December 2026, 18:41; written 18:42; pilot, NOT reviewed): **NO ROOM.** The note arms were not run, as registered.
**The solver alone names the deciding part in 38 of 50 lists of three (both judges), in 33 of 50 at the first place.** Left over: 4 notes, 3 rules (needed: 8 and 5). The judges agree on found or not in 42 of 50. [Output](../../results/NAT1/room.txt). Forecast NO ROOM 50%: came true.
**What it means.** ~~The likeness the judges saw is real enough, but for this solver it is worth nothing: it already knows how kelp is cut, how a stage manager calls a cue and how salt is weighed. A partner from another field can only help where the solver lacks the rule.~~ **Withdrawn 18:50, pointed out by Astra and the owner.** Shown is only that the solver often names the deciding part by itself. Whether a partner note would have helped was *not* tested: the arms were not run. And a partner can also help a solver that knows every piece, by showing how pieces belong together ([directive](../directives/2026-12-27_KNOWN_PIECES_UNKNOWN_LINK.md)); this test could not see that, because each hole needed one rule, not a composition. LOOP1 said the same of twelve described problems (156 of 160 alone).
**What it does not mean.** Not that natural partners are useless: that was not tested. Whether the solver knew each rule from its own field or carried it over by itself cannot be told apart here.
**The outcome hangs on the judges' question.** I had changed it before the solver was asked. Counted by the *whole* rule with its details (butter smell, coloured band) only 8 of 50 are found; by that measure there would have been room, but room for details that no partner from another field can supply.
**Slip:** the eight solver calls ran at once instead of four at a time (project limit). The program now runs four at a time.
**What changes (as registered):** no larger shelf of free notes about known trades. The material has to hold rules the solver cannot know: things found out in private work and written down for another purpose. Nothing of that kind is chosen yet.
