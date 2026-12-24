# Learning what to ask: three abilities, and whether they can carry HRLR
*24 December 2026. Asked for by the owner ([message](../directives/2026-12-24_LEARNING_WHAT_TO_ASK.md)). Definitions, elementary arguments and one proposed count. Nothing registered or built.*

> **Corrected after an [independent review](../reviews/REVIEW_WHAT_TO_ASK.md), the same day, before any count. The count in section 4 is withdrawn and was never run.**
> 1. *The count contained no question.* It measured how surprising a written pattern is. That compares orders of trying (capability 2), not the three abilities. Bits of the text are no floor for questions either: 10 bits can need over 500 questions, and 8.6 bits can need fewer than 5.
> 2. *Point 5 was wrong,* and it emptied section 4: every arm there was given the pattern language, so "nothing fits" could not occur.
> 3. *"A measure, not a mechanism" was too pessimistic.* In Angluin's method a new question creates a new state. **Now: questions can build a representation inside a supplied class. Open is whether a system can form the rule or the class itself, and whether that pays in the next domain, calculation charged.**
> 4. *Ability 3 was not separated from a better prior carried over.* With the right model, perfect planning and free calculation nothing beats rival 4. A win can come only from charged calculation or from a class of models that lacks the relation. The design must say which.
> 5. The definitions are repaired in section 1.

**Not new here.** The idea is the owner's parked [C001](../candidates/C001_question_discovery.md) (16 December). A near copy of ability 3, "Names and steps, gate 2", was [withdrawn](../assessments/2026-12-22_REASSESSMENT.md) on 22 December: a general rule for choosing questions was within 1% of the best possible. Its [reviewer's](../reviews/REVIEW_REASSESSMENT_2026-12-22.md) conditions hold here: domains share a *relation*, not only counts; an arm with counts only; an arm that asks optimally; a gap of at least 40% between those two *before* anything is trained; calculation charged.
**In print** (search summaries only): reusing separating questions from earlier systems is known in automata learning ([product lines](https://arxiv.org/abs/2207.04823)), as is a trained network that chooses questions (Huang and others, ICLR 2022). No novelty is claimed for ability 1, nor for 2 within one domain.

## 1. Definitions
A **question** is a cheap test on the object at hand; it has a price and an answer. A **builder** is a rule that makes questions out of smaller parts.
If questions are "any input one could type", all of them are available from the start and ability 2 is empty. So *available* must mean *within the budget*.

|ability|holds only if|taking away|bears on capability|
|---|---|---|---|
|**1. Select**|the useful question is in the store, or one word-edit from it|the store|2|
|**2. Construct**|(a) ~~not in the store, nor one word-edit away~~ the editor of stored questions, any number of edits, pays more in total; (b) ~~the frozen blind generator would hardly draw it~~ so does the blind generator, for *any equally useful* question; (c) its answer does not follow from the answers so far *under the named model*, or it saves calculation; (d) without ~~it~~ the whole group of equally good questions the success is gone|the ~~question~~ rule that made it|3, **only if the system formed the builder itself** *and the result lies outside the starting language up to a stated size* ([definition, (c)](CONSTRUCTING_KINDS.md); condition added after the toy result). Otherwise 2: a better order inside the given language|
|**3. Learn to construct**|store wiped, only the builder kept: in a new domain it beats a fresh start and every rival below, ~~and the bill falls with the number of domains seen~~ *and one stored number (a count, a size) does not do as well*. "Increasingly informative" is measured by itself: bits learned per question|the builder's experience|4|

## 2. What this has to do with representations
**Definition.** A set of questions sorts objects: two objects are alike if all answers agree. That sorting *is* a representation, and a new question can only split its groups further. It is good enough for acting if every group has an action that is best for all its members (as in [F015](../foundations/H1/F015.md)).
1. *A new question matters for acting only if it splits a group that has no common best action* (all answers together, asking free of charge; with prices a cheaper question matters too, and looking one step ahead can mislead). So "more informative" must be measured by decisions, not by bits.
2. *If its answer follows from earlier answers, it brings no information,* only a lower price or less calculation. This is (c).
3. *A yes/no answer brings at most one bit.* Whoever must tell apart objects with an entropy of H bits needs at least H questions on average.
4. **The strongest rival makes ability 2 look easy.** Give a system a model of which objects are likely and let it pick, among *all* questions, the one that splits them best. It asks questions nobody stored: they follow from the model by calculation (which can be dear, and must be charged). Automata learning (Angluin) even does so without experience, by a rule its author supplied. **So "it asked a new question" is no evidence for a new representation.**
5. ~~*Where that rival stops:* when the answers fit *no* object its model can describe. Then no choice among questions helps; the model itself must grow. **That is the point where a new representation is needed, and where 2 and 3 would have to show themselves.**~~ Withdrawn. The rival can fail although its model is right, because finding the question costs too much: in the reviewer's example 40,837 multiplications against 25 by a rule. And a model that gives everything some chance never stops, it just fails silently.

**Answer to the owner's question, as far as paper goes.** *(Replaced by point 3 in the box above.)* ~~Questions give a usable *measure* of representations: what is told apart, at what price, for which decisions. They do not by themselves give the *mechanism*. Ability 2 alone is no foundation, because known methods have it with a supplied rule. Ability 3 could be one, if a builder learned in some domains still pays in others where the old model does not fit. That is an open, testable claim.~~

## 3. Rivals, all with the same questions, the same blind generator and the same total bill (practice, questions, calculation)
1. blind generator; 2. constructor without memory (~~Angluin's kind~~ his method needs counterexamples, which "wrong" does not give); 3. stored questions with one-word edits; **4. the same experience as a model of objects, questions chosen by expected gain (expected to be the strongest);** 5. told the questions (limit). Control: domains whose words are re-dealt at equal frequency.

## 4. A real world for it: text patterns of programming languages
**Object:** a hidden text pattern (say, "how numbers are written in this language"). **Question:** any string; answer yes or no. **Domain:** one of 676 language files that come with the editor Vim on this Mac, about 20,600 patterns, written by many people. No download.
*Supplied to every arm:* the characters, the operators of patterns, one example that fits. *Success:* a proposed pattern equal to the hidden one on all strings; a wrong proposal costs one question and brings only "wrong".
*Known trouble:* files copy from each other (so: remove duplicates by what is matched, unit = language file, files that share a maintainer or include each other count as one). Number patterns of C, Python and Fortran have been seen: they are development data.

~~**First count, no learner: is there room?**~~ **Withdrawn, never run.** The text stays as it was: By point 3 above, bits are a floor for questions. Each held-out pattern is written out as words and its length in bits measured under models that saw only *other* languages:
|model|stands for|
|---|---|
|every word equally likely|no experience|
|frequencies of words|experience as counts only|
|stored patterns, whole or with one word changed|ability 1|
|the mixture of the last two|the strongest supplied rival|
|that mixture plus "which word follows which kind of word"|a relation: the simplest learned builder|

**Proposed stop rule** (each part can fail or pass): the world is dropped if (A) at least 60% of the held-out patterns are stored or one word-edit away: selecting is enough; or (B) the best model still needs more than 60 bits for the median remaining pattern: nobody can ask that many; or (C) the relation saves less than 10% of the bits beyond the rival mixture: nothing for a builder to learn. Two ways of splitting patterns into words; each part must hold in both.
*What a pass would not show:* any of the three abilities. It would only say that this world is worth a learner.

## 5. What replaces the count (same day, after the review)
> **[Reviewed](../reviews/REVIEW_KEYS.md) and corrected the same day.** Figures reproduced; the struck sentences were too strong.
**The three abilities are three levels of what is kept.** 1: questions. 2: a rule that turns what a domain shows into questions. 3: a way of finding such rules. Test for each level: wipe everything below it.

**Ability 2, small exact world: [reading](../../results/ASK/READING.md).** A system that is given only a small language forms the rule itself from its own successes and asks questions nobody stored: 4,140 questions in total against 11,925 for the best arm that ignores the names, and 5,650 to 5,800 for an arm that compares stored cases by equal differences and learns its own trust (4,780 to 4,900 with a setting picked in hindsight, which loses badly in the other worlds). Calculation is priced separately and is not in these totals. Nothing gained when the keys are re-dealt. Once a language is supplied, ability 2 is affordable search in that language. The strongest rival with the same language *is* the same arm.

**Ability 3, on paper.** The rules are wiped, a new family of domains has a new rule.
- *Ceiling for questions (proved for this world).* One solved domain says at most log2 961 = 9.9 bits about the rule. A line has 19.7 bits, so at least two dear domains are needed, whatever was learned before about the *form* of rules. ~~Told "it is a line", the reviewer's arm pays about 3,120.~~ (That is one arm's bill, not a floor.) Told the form, ~~the best possible is~~ one good strategy needs 2,933 (line) and about 2,860 (square). *(Withdrawn as "best possible" on 24 December: 2,935.05 is reached with the all-zero object counted properly, the optimum is unknown, and for lines nobody without stored rules gets below 2,470.6, [check](../assessments/2026-12-24_CHATGPT_PROOF_CHECK.md).)* A fresh rule-former pays 3,783 to 4,140 (line) and 5,339 (square, up to 7 words). ~~So earlier families can save at most about 18 to 25% of the *questions* for lines, about 40% for squares, more for longer rules. In *calculation* they can save a factor of hundreds to thousands.~~ So if only the *form* carries over, ~~it can save at most~~ that strategy saves 22 to 29% of the questions for lines and about 47% for squares. *(The proved ceiling for lines is looser: at most 35 to 40%. For squares none is proved.)* If numbers carry over too, more. In calculation, trying only the 961 lines instead of everything the language can write saves a factor of 28 (5 words) or 296 (7 words) when equal functions are merged.
- *Learned builder against an editor of stored rules: not run, on purpose.* Each is a set of chances over the next rule. Whoever gives the true rule more chance wins, and which one that is depends on how I draw the families. If each rule is one edit from an earlier one, the editor wins; if all are put together afresh from the same favourite parts, the builder wins. I could produce either result. [MAPS1](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md) had the same comparison in another currency: experience paid, and the word-level editor beat the learner in all five cells. That stands.
- ~~So ability 3 can be decided only on families of rules **not drawn by us**.~~ Two questions must be kept apart. *Is it true of nature?* needs families not drawn by us: a natural collection of *rules for asking*. *Can a system do it at all?* can be tested in a made world, if a mixture of builder and editor is an arm and the share of one-edit rules at which the lead changes is reported.

- *"Increasingly informative" has not been measured.* In this world the usefulness of questions jumps once, when the rule is found. Growth step by step needs a world with stairs.

**What this means for HRLR.** The owner's HRLR should strip a problem of its domain's language, propose a correspondence, *test it*, drop misleading ones and strengthen what works ([message](../directives/2026-12-14_to_18_OWNER_MESSAGES.md)). Questions give some of these words a meaning that can be measured (not covered: stripping a domain's language, reasoning mechanisms other than questions, composition, relations between relations, analogies that hold only in part):
|word|meaning in questions|
|---|---|
|a relation between domains|~~a rule that builds questions that teach more than any stored question~~ (circular) a correspondence **written down first**, from which the bill in a new domain is predicted, and then compared with fresh start, store and editor|
|testing a correspondence|asking what it builds; the answers confirm or refute it|
|a misleading analogy|its questions teach less than a fresh start's|
|strengthening|its chance rises with what its questions taught|
|representation|which cases the questions tell apart, at what price|

- ~~**Ability 2 fits as the working part of HRLR:** propose, test, reject and reuse can all be done and scored this way.~~ **Ability 2 gives HRLR a way to *score* proposing, testing and rejecting. Whether it can carry HRLR is open** until a rule from one kind of domain pays in another kind, with the roles not given and a misleading rule present. Shown so far only in a toy, with a supplied language and names whose role is given (which name belongs to which half of the key). Finding the roles in a truly foreign domain is not covered.
- **Ability 3 would be the part that improves itself.** Untested. It needs a natural collection of rules, and it must beat an editor of stored rules.
- **What questions do not give:** the language in which rules are written, and the sign that it is too small. In the toy a system that searches too short expressions notices that nothing fits, but not why. *(Corrected: I had written "too small a language". With +, x and all constants modulo 31 every function can be written, so the toy has no inexpressible rules.)* *This is where representation discovery proper starts.* A cheap first question for later: can a system tell "my language is too small" from "there is no rule here"?

**The world of text patterns is parked, not dropped:** nothing was counted there, and the reviewer's better count is a sketch.

## 6. The next step, checked before building: a second *kind* of domain (24 December, later the same morning)
*Announced: a made world with two kinds of domain, roles not given, one misleading rule. **Not built: short arithmetic settles it.** Earlier work read first: [what foresight is worth](../ideas/WILL_MEMORY_HELP.md), [X1](../experiment_reports/X1.md) and [X1c](../experiment_reports/X1c.md) (false analogies), [X5](../experiment_reports/X5.md) (roles supplied), [X17 gate A](../../results/X17/gateA/READING.md).*

> **[Reviewed](../reviews/REVIEW_SECOND_KIND.md) and corrected the same day.** Both decisions stand (not built; parked). The lesson I drew in a) was wrong and is replaced: a *long* list of links is affordable too. In b) the number of lineages was too low.

**a) The made world is decided on paper.** A link to an old kind of domain = one stored rule × one way of matching roles × one way of re-coding the names. Every wrong link is a wrong key. With exact answers it is dropped after the first solved domain (~~it survives with chance 1 in 961~~ 1 in 961 for an unrelated link; 1 in 31 for the right rule with the two names swapped; a long list leaves several survivors, which the second domain removes). ~~So only the first domain of the new kind matters~~ That holds for the *harm*, not for the gain. First domain ([count](../../results/ASK/two_kinds.txt), [code](../../experiments/ask/two_kinds.py), 2 × 3,000 lives; half the chances always stay with a fresh start):
|links to try|one of them holds|all mislead|fresh start|
|---|---|---|---|
|2 (one rule, two ways to match two names)|17|1,450|1,440|
|4 (a second, misleading rule)|26|1,490|1,460|
|16 (8 rules)|62|1,510|1,460|
|124|288|1,690|1,470|
|496|770|1,590|1,420|
|3,968|1,270|1,420|1,400|

- *Unknown roles and a misleading rule cost little* as long as the list of links is much shorter than the list of keys (961). ~~The harm is at most 16% in this table, and never more than about twice~~ In "all mislead" some links are right by luck (98% of lives in the last row). If truly none is right, the first domain costs 2, 6, 29, 47 and 59% more for 4 to 3,968 links. On average never more than about twice; in single lives up to 3.9 times. Over 12 domains it is about 0 to 1% (at most 6% against a system that forms its own rule).
- **Whole lives of 12 domains** ([own check](../../results/ASK/two_kinds_life.txt), 800 lives, 95% about ±100; reviewer's run agrees):

|links to try, one of them holds|questions, 12 domains|links evaluated|
|---|---|---|
|4|157|15|
|496|971|507|
|3,968|1,504|3,983|
|14,880 (8 rules, every re-coding c·u+t)|1,580|14,900|
|119,040 (64 rules, same)|1,900|119,200|
|*no old rules, told only "it is a line"* (added later)|*2,938*|*1,860*|
|*no old rules, forms its own*|*about 4,200*||
|*fresh start*|*about 17,500 (14,616 if played better, corrected 24 December)*||

- **Correction, same day ([derivation](DERIVATION_119040.md)):** ~~more than half~~ about half of the gain over 4,200 is the *form* of the rule, not the stored numbers *(corrected again after [review](../reviews/REVIEW_LANGUAGE_DESIGN.md): form 1,200 to 1,340, or 845 against the 7-word system; numbers about 1,090)*. Told only "it is a line", a system needs 2,938. The numbers bring it to about 1,870 with 64 old rules, and to only 2,500 with 465. ~~The calculation is about 110 link evaluations per question saved against that rival, not 50.~~ *The calculation is small: solving for the re-coding directly takes about 260 steps instead of 119,040.* A stored rule says only which of 930 kinds it is, so stored rules help only while they are few among the 930.
- **So old rules pay even when nobody says which rule fits or how the names correspond,** as long as the right link is somewhere on a list that can be computed. The price is calculation: about 50 link evaluations per question saved in the longest list. Two assumptions carry this: we put the right link on the list, and one re-coding serves both halves of the key. With a separate re-coding for each half an old rule would say no more than "it is a line".
- *Links that are half right* (one half of the key follows an old rule): with whole links only nothing is gained; with half links on the list the first three domains cost 513, 82 and 58 questions instead of about 1,450 each (reviewer's run, not rechecked). So links must be proposed in parts.
- *What the old rule is worth is what we build in.* A run would confirm the arithmetic and nothing else. *(The nearest open variant, by the reviewer: the link must be written by the system from old rules and small steps, and the full list exceeds the calculation budget. Open is then the calculation bill.)* This holds for exact answers, one supplied language, and answers that can be checked. X1c shows where it changes: when a wrong answer is not noticed, false links become expensive.
- **For HRLR:** proposing, testing and dropping a link is *cheap* in questions once links can be listed. ~~The hard part is what makes the list: stripping two domains down so far that a short list of links contains the right one.~~ The hard parts are a language in which the right link can be written at all, and the calculation for a long list.

**b) Is nature like that? One natural collection found, too small here.** macOS ships the rules by which the program `file` recognises file types: 19,348 questions of the form "look at this place, compare with that", in 329 files, collected by many people. ~~**1,905 of them (10%) look at a place that is computed from an earlier answer, in 92 files.**~~ **About 1,460 to 1,550 (8%), in 80 files, look at a place that truly depends on an earlier answer** (the other 350 to 450 of my 1,905 come to a constant place; 3,888 of the 19,348 lines are no real tests). So questions built from answers are common in at least one collection we did not write.
- *Test before anything else: are there real files to ask?* Without them one would again measure the text of rules, the fault of section 4 and close to X17 gate A. Of the 42 families with pointer-like places ("read a number here, go there"), such a place changes the answer on real files of this Mac in **13**, with three or more samples in 10. By origin (ZIP; Windows programs; TIFF with JPEG; fonts; colour profiles; translation tables; old Macintosh files) that is ~~about **seven independent lineages**~~ **8 to 10 lineages** (my test missed universal binaries and compound documents), or 14 to 16 if places relative to the last match count too. Our own floor for showing that a cost *halves* is 20 to 31 ([design](CONSTRUCTING_KINDS.md)); lineages to learn from come on top.
- **Stop: parked, because it is too small to show a halving** (not "too small for any claim": 9 lineages could show a saving of about three times). **The rules were not read,** only counted, so the collection stays usable. The threshold comes from the earlier note and was not registered for this count.
- *Limits:* up to 6 samples per file ending and folder; more files could add a few families. Grouping by origin was done by me from names alone. Even with files for all 42 families I would expect only 25 to 30 lineages (a guess).
- *Recorded fault:* my first two versions reported 0 hits for every family. This Mac's `file` silently ignores the options `-m` and `-M`; a control on a Windows program showed it. Only the variable `MAGIC` works.

**What follows.** ~~Ability 3 can be neither confirmed nor refuted with what is on this Mac: in made worlds we build the answer in, and the one natural collection has too few lineages with files.~~ *Is ability 3 true of nature?* Undecided: the one natural collection counted so far is too small to show a halving. *Can a system do it at all?* Testable in a made world, with a mixture of builder and editor as an arm (section 5). ~~What is open and does not depend on how *we* draw rules~~ What is open and comes first is the step before: **can a system notice that its language is too small, and enlarge it, calculation charged?** That is representation discovery proper (requirements 8 to 14 apply; [GATES1](../../results/GATES/READING.md) is the nearest earlier work). *This too depends on which rules we put outside the language, and how far.* Noticing is short arithmetic (one name that returns with the same key shows a rule), and enlarging by size has a known price: 26,496 combinations for 5 words, 284,652 for 7. So the test is whether anything enlarges a language more cheaply than going up by size: against exactly that rival, in two languages, calculation charged.
