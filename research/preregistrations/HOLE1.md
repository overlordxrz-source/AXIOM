# HOLE1: does a relative from quite another field fill in a rule the solver does not think of? (registered 27 December 2026, before any branch was asked; forecasts #467 to #471 in the ledger)
**Fundamental question:** HRLR. Finds the loop *hidden space brings far things → solver carries an idea over → machine rejects what does not fit* a rule that the solver alone misses?
Nearest tried: [SHELF2](SHELF2.md) (finished number, same process retold), [WAY1](WAY1.md) (a way), [CHAIN1](CHAIN1.md) and BOXES (blind machines, notes in the same words), [INNER5](INNER5.md) (finding only, use not tested), X1, different now: a described thing with one hole; notes from quite other fields that share *only the idea* of the rule (milk ducts, blackjack, knitting ...); found without the rule being told; used; and tested by a program.
**Competing explanations:** asking once more does as well; any far notes do as well (variety, not structure); shared words find them as well; the solver's own links do as well.

## Material (all made before registering; steps and corrections in the [draft](../ideas/2026-12-27_HOLE1_draft.md))
- Twelve stories with one unknown rule; 38 true versions; numbers checked by two programs that share no code; texts checked by two simulators ([stories](../../results/HOLE1/stories.json)).
- [Far shelf](../../results/HOLE1/far.json): 38 notes, one a version, by four Sonnet writers who saw pattern, place and rule and had to tell only the idea in another field. [Near shelf](../../results/HOLE1/notes.json): 38 notes of the same kind of process, other trade, one other rule changed.
- **Coder and machine** (`loop.py`): worded rules become programs by a coder (Sonnet, no project text) who sees neither arm nor version nor observed number. Controls inside the final coding of the first lists: 62 of 62 exact sentences give our numbers within 1.5%, 24 of 24 vague ones refused. The same controls lie hidden in the coding of the branches; if fewer than 9 in 10 of either sort hold there, nothing is read.
- **Settling:** a rule fits if its program gives the observed number within 1.5%; the closest answers with its number at the later setting; *solved* = within 5% of the true one. Rules that leave a figure open are rejected.
- **Seen already:** 36 first lists of six own rules (6 draws, 12 stories), 228 questions: solved 148, wrong 3, **nothing fits 77** ([log](../../results/HOLE1/first1.txt)); 19 of the 38 versions occur among them. **The finder, step 29 (fixed in SHELF1), brings a given far relative among the first six of 38 in 61%, shared words 26%, blind 16%** ([log](../../results/HOLE1/finder_far.txt)); on the near shelf 100% against 89%.

## Run
**Only the 77 cases (draw, story, true version) in which no rule of the first list fits; all arms the same.** 156 calls, prompts in [calls.json](../../results/HOLE1/calls.json). Every arm sees the story, the observed number, the six failed rules with what they gave, and names six new ones (Haiku 5.5, medium effort, agent type Explore, two to four stories of different kinds a call, same grouping in all arms). It is told that results need not be worked out. **Two stories share a call only if neither one's own note is among the notes of the other** (before this was put right, stories in one call saw each other's notes: own note somewhere in the call in 51, 42 and 40 of 77 instead of 41, 13 and 21, and in 10 of 36 where it had been taken out; no answer had been asked).
|arm|what is added|draws|
|---|---|---|
|*again*|nothing|0 to 5|
|*own links*|first name three things from quite different fields built alike at this place, and what is done there|0 to 5|
|***far, inner step***|six far notes, first six by step 29, shuffled|0 to 5|
|*far, by lot*|six far notes by lot out of the 38|0 to 5|
|*far, by words*|first six by shared words|0 to 5|
|*near*|first six of the near shelf by step 29 (upper end)|0 to 2|
|*near, true one taken out*|the same without the note that has the true rule: nothing on the shelf is right|0 to 2|
The own far note (same rule idea) is in view in **41 of 77** cases with step 29, 15 by lot, 21 by words; the own near note in 36 of 36; taken out: 0 of 36.

## What each outcome means (share solved; the kind is the cluster, t with kinds less one)
Labels, for a set of cases. *Gain* = *far, inner step* less *again*. **YES:** gain at least .15 and at least .10 over *far, by lot*, both lower ends above 0. **ANY FAR NOTES HELP:** gain as before, not enough over *lot*, and *lot* itself at least .15 over *again*, lower end above 0. **HELPS, CAUSE NOT SEPARATED:** gain as before, neither of the two. **NO:** upper end of the gain below .15. Else **NOT SETTLED**.
1. **Question 1, decides: a far relative is in view (the 41 cases): does it supply the rule?** Beside it the same gain in the 36 cases where it is not in view: if the relative supplies the rule, the gain sits in the 41; if it is variety, in both.
2. **Question 2: the loop as a whole, finder included (all 77).**
3. *Far, inner step* less *far, by words*; *own links* less *again*: difference and range, no verdict.
4. **Harm** (draws 0 to 2), *near, true one taken out* against *again*: **MISLEADS** if at least .10 more wrong answers, lower end above 0 (hardly reachable: 3 of 228 were wrong so far). **CROWDS OUT** if at least .10 fewer solved, upper end below 0.
5. Price: written tokens for naming and coding, a fifth of what the namer reads, programs tried; for each case solved.

**How often the labels come on made-up solvers** ([power.py](../../experiments/hole/power.py), [log](../../results/HOLE1/power.txt)): question 1 says YES in 0% if nothing helps, 48% if the note is used every other time, 88% if 3 times in 4; question 2 in 0%, 16%, 35%: **the loop as a whole can hardly be shown with this finder and number of stories.**
**Decision:** *yes* to 1 → the loop is built further, with a shelf not written for these stories. *Any far notes* → the space has no job here, variety has. *No* → this solver does not take such ideas from such notes; it says nothing about other solvers or about whether it needs them.
**Limits known now:** the far notes were written from the very rules (made to fit; a natural shelf would hold few that fit); one solver; *queue, comes back* needs a figure (100 minutes) that no far note gives, so its 6 cases will hardly be solved in any far arm; the solver may know those fields anyway; six of the twelve kinds got their holes from an agent who knew the purpose; one observation.
**Void:** a call with another tool, project text or no answer is asked once more, kept, and counted as lost if it fails again.

## Result (27 December 2026, 14:13; read once as registered, [log](../../results/HOLE1/read.txt); **not reviewed yet**)
Controls hidden in the coding: exact sentences 106 of 107, vague ones refused 54 of 54. All 156 calls usable (two asked once more because of a stray tool call).
|set|alone again|own links|**far, inner step**|far, by lot|far, by words|
|---|---|---|---|---|---|
|all 77 cases|.43|.51|**.57**|.49|.53|
|41 with a far relative in view|.27|.39|**.54**|.34|.39|
|36 without|.61|.64|.61|.67|.69|

1. **Question 1 (a far relative is in view): YES.** Gain over *again* +.27 [+.04, +.50], over *lot* +.20 [+.01, +.38]. Where none is in view the gain is .00 [-.37, +.37].
2. **Question 2 (the whole loop, finder included): NOT SETTLED**, +.14 [-.04, +.32]; over *lot* +.08 [-.07, +.23], over *shared words* +.04 [-.12, +.20].
3. *Own links* less *again*: +.08 [-.05, +.21].
4. **Harm** (36 cases): without the true near note not more wrong answers (-.08 [-.26, +.09]: harmless by the registered rule) and not fewer solved (+.11 [-.06, +.28]). Near notes with the true one: .69 against .42.
5. **Price** for each solved case: *inner* 8,197, *words* 8,503, *lot* 9,318, *own links* 9,767, *again* 11,572 tokens; coding is the larger part everywhere.

**Read with care** (looked at afterwards, [log](../../results/HOLE1/look1.txt), nothing of it decides):
- **Both lower ends lie just above 0.** The gain comes from few rules: news (4 of 5 against 1), walk (3 of 5 against 0), order (3 of 4 against 1), and one case each in fund, land and offers. Leaving out news, order or walk moves the lower end over *again* to -.01. Turning the signs of whole kinds at random gives as much in 1.6 of 100 cases.
- Compared within the same case over the three far shelves, an own note in view brings +.16 +- .19: same direction, not shown.
- Four rules are never helped or never need help: *cut again* and *comes back* (0 of 10 in every arm; the second needs a figure no note gives), *next longest* (all solved by everybody).
- One solving rule says "fill-or-kill", the words of the note about exchange orders: there the idea was visibly carried over.
- The one exact control that failed is *walk, to the last turn*, a kind that carries the gain.
- The own note was written *from* the rule. So this shows that this solver can take the idea out of a far note and put it to work, **not** that a natural shelf holds such notes.
**Changed after registering, before any value was seen:** the reader of answers accepts two more forms of headings; programs are timed by their own computing time and stopped once they clearly do not fit (checked on 130 programs: one at the very edge settled otherwise).
