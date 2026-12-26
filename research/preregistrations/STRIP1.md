# STRIP1: does the bare build, written by the solver itself, lead to partners it does not think of?
*26 December 2026, 07:53. Frozen by the commit that adds this file; nothing has been asked yet. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md).*

**Which part of HRLR this is.** In the owner's meaning HRLR is a second space in which things from different fields lie together because they are built alike, and the system finds such links itself. This tests the smallest version of *finding*, with natural links and an answer key, without training: the solver strips a situation to its build, and only the build serves as the address. **Not tested:** rejecting false links, solving a problem through a link, a learned space, getting better with experience. A pass is one step of the picture. A miss speaks against this step in this form, not against HRLR.
**Why now.** [RECALL1](RECALL1.md): from the situation alone Haiku names 40% of the partners, with *our* rule added 62%. The gain is not explained by words that give the other side away: among the 70 links whose rule holds no such word it is 29 against 46 ([count](../../results/RECALL1/leak.txt)). But those rules were written by agents who knew both sides. Here the solver writes the build itself and knows only one.
**Prior art.** Here: never built (`OWN_RECORD.md`, "whole chain"). Outside: a [2026 system for biomedicine](../assessments/hrlr/LITERATURE.md) strips problems and finds fields, with neither known targets nor a control that asks again. No learning over time is involved; this does not touch the line stopped by a safety filter. If a filter stops this, it is recorded and this ends.

**Arms.** 103 links, both sides, 206 questions, three names each, Claude Haiku, no tools, lists of 12 or 13, the two sides of a link never in one list ([program](../../experiments/known/strip1.py)):
|arm|what the naming call sees|
|---|---|
|D1, D2|the situation, asked twice in separate calls|
|**build**|only a description of at most 30 words that another call wrote *without any word of a field* ("for a catalogue"; the writer is not told what for)|
|reworded|only a description of at most 30 words that another call wrote *in the words of its field*|
|our rule|only the rule from our card (for reading a miss, decides nothing)|
All naming calls are told the field to avoid.
**Number.** Partners named beyond D1, per link (0 to 2 sides). *Build* against *D2* (is it more than asking again?) and against *reworded* (more than two steps and other words?): exact one-sided sign test over the links that differ.
**Verdict.** **Pass:** both p at most .05. **Stop:** build finds no more beyond D1 than D2 does. **Undecided:** all else.
**Reading a miss:** if *our rule* alone beats D2 (p at most .05), bare builds can be an address and Haiku strips badly; if not, bare builds are not shown to be one for this solver.
**Grading.** Four fresh agents. An item is one question with all names of all arms in random order; they never see the arm or the stripped text ([sheet](../../results/STRIP1/GRADE.md)). 40 items carry a wrong target, 24 items are judged by all four, and there all must agree for a yes.
**Controls, else nothing is read:** at most 4 of 40 wrong targets named; "named at all?" answered alike by all four in at least 80% of the 24.
**Beside:** a fresh agent marks every stripped text that holds a word special to some field; the comparison is printed without them, too. If the writer thinks of the partner while stripping, that is no cheating, but then the build *alone* is not the address.
**Can it tell?** 2,000 made-up runs each, chances among the partners D1 misses: all arms 15%: passes .8%. Build 22, others 15: 19%. Build 30: 72%. Build 38: 97%. Reworded as good as build (28, D2 12): 4%.
**Forecast:** pass .28, stop .20, undecided .52. Build beats D2 (p at most .05): .50. Our rule alone beats D2: .65. Controls hold: .88.

## Run (26 December 2026)
*08:03, after the first round, before anything was graded:* 80 of 80 calls answered, none used a tool. Seven had another layout ("1." for "1 |", or the call's own wrapper round the text); the reader now takes these as well, nothing else was changed. All 206 stripped and all 206 reworded texts are there (median 28 and 27 words).
*08:08, before grading:* second round answered, 32 of 32, no tool used. The reader now keeps a field that is written in brackets before a name; it had cut it off for the first name.

## Result (26 December 2026, 08:12; not reviewed yet): STOP
**The bare build, written by the solver itself, leads to no more partners than asking again.** Controls hold: 0 of 40 wrong targets called named; the four graders agree on 23 of 24 shared items. ([score](../../results/STRIP1/score.txt), [beside](../../results/STRIP1/beside.txt))
|what the naming call saw|partners named, of 206|beyond D1|
|---|---|---|
|the situation (D1)|106|–|
|the situation, asked again (D2)|115|23|
|**the bare build**|**95**|**20**|
|its own field's words, 30 of them|113|29|
|our rule from the card|111|38|

Per link: build against D2 more in 7, less in 9 (p = .77); against reworded 9 to 17 (p = .96). Without the 86 stripped texts that hold a field word: 10 beyond D1 against 14, the same verdict.
**[Reviewed](../reviews/REVIEW_STRIP1.md) (08:17): established with caveats. "Stop" holds; the reading of our rule does not.**
- *A fault of my reader:* three calls wrote one line per name, and only the last line was kept. 78 names in 36 questions never reached a grader. The verdict does not depend on it (repaired count below).
- *Withdrawn:* "a bare build can be an address, and Haiku's own are bad ones". 35 of the 103 rules hold a formula or a word of a field; without them our rule against D2 is 12 to 7, p = .18. In total our rule names no more than asking again (111 against 115); it names *other* partners, and "beyond D1" favours every text that differs from D1.
- *The build prompt never asked for the law,* only for what acts on what and how, while the naming call asks for "the same mathematical form". So the test speaks about this wording.
- *What it can exclude:* a large gain. A small one stays possible.

~~**Reading, by the sentence fixed beforehand:** *our rule* alone beats asking again (21 links to 9, p = .021). So a bare build can be an address for this solver, and Haiku's own are bad ones. **Its limit:** our rules were written by agents who knew *both* sides; they may simply say what the two have in common, and that is not to be had from one side. Which of the two it is, better stripping or knowing the partner, this test does not tell.~~
**Looked at afterwards, exploratory:** a description in the field's *own* words did ~~at least as well as any other way (113)~~ *about as well as asking again (113 and 115)* and better than the bare build (17 links to 9). Taking the field's words away cost partners here, it did not uncover any *(or the missing law did it, see above)*. Only ~~4~~ 3 partners were found by the bare build and by no other way of asking, ~~14~~ 9 by reworded alone *(our rule counted, too)*. 37 of 206 were named in no way at all.
**What it means for HRLR.** The simplest form of "strip it, then look up what is built alike", inside one small model with ordinary words as the address, does **not** help it find links. That counts against this form of the step. It says nothing about a learned space, a larger model or the use of links.
**Do not compare with RECALL1's 40%:** other graders, both sides, field in brackets.
**Forecasts:** pass (.28) no; stop (.20) yes; build beats asking again (.50) no; our rule does (.65) yes; controls (.88) yes. *I had thought stop the least likely of the three.*

### Repaired count (08:19, a fresh grader for the 78 lost names, blind to the arm): still STOP
|what the naming call saw|named, of 206|beyond D1|
|---|---|---|
|the situation (D1)|~~106~~ 113|–|
|asked again (D2)|115|~~23~~ 19|
|**the bare build**|~~95~~ **99**|~~20~~ **17**|
|its own field's words|~~113~~ 119|~~29~~ 27|
|our rule|111|~~38~~ 33|

Per link: build against D2 8 to 9 (p = .69), against reworded 8 to 17 (p = .98); our rule against D2 21 to 9 (p = .02), against reworded 17 to 13 (p = .29). Marks of names that had been graded before stay; the fresh grader agrees with them on 436 of 447. With this grader's marks for all names of the 36 questions: the same verdict. Found by one way only: bare build 4, reworded 9, our rule 17; by no way 35. ([output](../../results/STRIP1/repaired.txt), `experiments/known/strip1_repaired.py`)
**What stands after review and repair:** *asked to describe a situation by what acts on what, without its field's words, Claude Haiku writes texts that lead a fresh Haiku to no more true partners than asking again. A large gain is excluded, a small one is not.* Everything about why our rules reach other partners is open.
