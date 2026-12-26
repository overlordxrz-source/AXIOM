# RECALL1: how many of our links does the solver name by itself?
*26 December 2026, 07:44. Frozen by the commit that adds this file; nothing has been asked yet. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md). Prior art here: two side calls in [HARD1](HARD1.md) on one link (both named it); nothing wider was found.*

**Why.** The [coarse look](../assessments/hrlr/COARSE_LOOK.md) would hand a solver a problem from a far field. If it already knows that the two fields share their form, the far problem only *reminds* it. HRLR in the owner's meaning is about finding such links; a solver that has them in memory cannot show that. All [103 links](KNOWN1.md) were named by Claude agents from memory, so the worry is serious.
**This is about the material and one solver. It tests neither HRLR nor VC.**
**Questions.** Each of the 103 links: one of its two sides, drawn by lot, is shown with its quantities; "name up to three situations from other fields with exactly the same mathematical form". Twice, in separate calls: *situation* (decides; nearest to what a solver sees in a problem) and *rule* (the rule is added; some rules hint at the other side, so this is the upper reading). Beside them 6 famous links. Claude Haiku, no tools, 16 calls of 13 or 14 situations. [Program](../../experiments/known/recall1.py), [questions](../../results/RECALL1/questions.json).
**Grading.** Two fresh agents mark whether the other side was named (2 same kind of thing, 1 only its field, 0 neither; [sheet](../../results/RECALL1/GRADE.md)). *Named* = 2 anywhere among the three; where both graders judged, both must say so. Mixed in, unmarked: 40 items with the target of another link.
**Controls, else nothing is read:** at most 4 of the 40 swapped targets named; at least 3 of 6 famous ones named (*situation*); the graders agree on at least 80% of 40 shared items.
**Reading (*situation*):**
- **mostly known:** at least half are named. Then the coarse look with these links and this solver would test reminding, and is not run as a test of HRLR.
- **enough unnamed:** the unnamed ones times 22/24 reach 75.
- **too few unnamed:** all else. The rest can be a part of the material, not all of it.
**What it cannot say.** Not named is not the same as not known: only three answers are asked for, and it may name another true relative. So the unnamed are an *upper* limit for the unknown. A larger model knows more. The first 14 lines are read in one call; one situation could hint at another.
**Forecast:** mostly known .42; enough unnamed .06; too few unnamed .52. More named with the rule than without: .88. Controls hold: .88.

## Result (26 December 2026, 07:49; not reviewed): too few unnamed
All controls hold: 0 of 40 swapped targets called named, 6 of 6 famous links named, the graders agree on 37 of 40 shared items ([score](../../results/RECALL1/score.txt)). No call used a tool.
|shown|named among three|in first place|only the field|
|---|---|---|---|
|**situation (decides)**|**41 of 103, 40%** (30 to 49%)|24|6|
|situation and rule|64 of 103, 62%|39|7|

**By the rule: too few unnamed.** 62 links are not named; times 22/24 that is 57, 75 are asked for. The other limit, half named, is not reached either.
**Beside, looked at afterwards:** 67 links are named in at least one of the two ways, 36 in neither. Stating the rule brings 26 more to mind and loses 3: *often the solver has the link and does not come upon it from the situation alone.* That gap, 40 against 62, is a first number for "knows it, but does not see it". Part of it is a hint: some rules use words of the other side. *Checked 07:53 ([count](../../results/RECALL1/leak.txt)): 7 of the 26 gains have such a word, 14 of the 36 never named have one, too; without these links it is 29 against 46 of 70. The hint does not explain the gap. But all rules were written by agents who knew both sides.*
**What follows.** (1) A coarse look with 75 links that are new to the solver cannot be built from ~~known links~~ *these 103 links with this solver* (more collecting or a weaker solver could change it): at most about 57, likely fewer, since unnamed is not unknown and only one side was shown; a larger model knows more. (2) With known links the look would ask "does a reminder help?", which is a fair question of its own and not HRLR. ~~(3) For *finding* a link one needs links that nobody has written down.~~ *(3, corrected: too strong. Coming upon a link that lies in memory unseen is a part of finding, and can be tested with these links. Only for links wholly new to the solver does one need unwritten ones.)*
**Departure:** grader 1 asked an adviser, though the sheet said to start no other agent, and then changed three marks. 41 is far from both limits (22 and 52).
**Forecasts:** half named (.42) no; enough unnamed (.06) no; more with the rule (.88) yes; controls (.88) yes.
