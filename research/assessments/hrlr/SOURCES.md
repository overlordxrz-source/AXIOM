# Where could the material for the HRLR tests come from, besides OEIS? A search by reading only
*25 December 2026, section 1 written at 22:03, before the search. Web pages, papers and size tables only: no download, no data viewer, no sample rows, no account. Queries carry no name and nothing of this project.*

**Prior art here:** [LITERATURE](LITERATURE.md), section 5, lists nine data sets; [MATERIAL](MATERIAL.md) counted this Mac. Both asked for *pairs or structures*. New here: the count is of **kinds with enough solvable problems**, and five families are searched that were not searched before. OEIS (paused), Mathlib (kept unopened) and the nine known data sets are not searched again, except TheoremQA for the one number that was missing (theorems that serve several fields).

## 1. Fixed before the search
**A kind counts on paper** if all four are documented:
1. at least **8 problems** whose answer a machine can check;
2. from at least **2 fields** outside the reserved ones (time, games, geometry, records, text, symmetry, clocks, linear algebra);
3. the likeness is recorded by **someone else** (makers, authors, a proof), not by us;
4. the record marks **how the problem is built** (same relations between its parts after renaming). A label for the *tool*, the *method*, the *theorem used* or the *topic* does not pass by itself. Our own count is the reason: same tool was same build in 0 of 9 pairs.

**Asked for:** T1 needs 120 kinds; T3 needs 200 kinds in 8 fields. A source with 20 or more kinds is worth a closer look, no more.
**Also written down for each source:** were the fields *there by nature*, or did a person or a language model dress one template in several costumes? The second is rival 6 of the assessment (we would test costumes, not fields) and is reported apart. Licence, size of a download, what of it is reserved.
**Pooling:** each source is counted alone. A pooled number may be given only for sources whose record passes point 4, with doubles merged, and it decides nothing.
**Evidence:** every number with its address and the sentence it stands in. "Not stated" is an answer. Odds are marked as odds.
**Families:** (A) optimisation problems told in words, with a recorded model; (B) collections of equation models from several sciences; (C) catalogues of reductions and of algorithm problems; (D) teaching: problem pairs built alike on purpose; (E) science questions labelled by theorem or formula; (F) studies of analogy in which people solve problems.
**What it can end in:** a source to ask the owner about (a download needs a yes), or "none found by this search". Not found is not the same as not there.

**Forecasts** (ledger): some single source passes with 120 kinds .06 · some single source has 20 kinds that pass all four points .30 · the best source by numbers is dressed-up templates, not natural fields .65.

## 2. Answer (25 December, 22:31)
**No source was found that documents even one kind meeting all four points.** Two readers searched the six families ([A to C](sources/ABC.md), [D to F](sources/DEF.md)); a third agent opened the five strongest sources again and tried to knock them down ([check](sources/CHECK.md)). One of the five, OptiBench (Wang et al.), stayed closed to programs; by the numbers in a search summary it has 16 classes, so it could overturn "not one kind" but could not serve T1 or T3.

**Why they fail, always in one of four ways:**
|way|examples|what is missing|
|---|---|---|
|many kinds with a true record of the build, but the "fields" are stories written around one template|NLCO (43 kinds, a language model writes the stories), OptMATH (about 50), CLadder (graph and question recorded, stories by people)|real fields; also no record of the field. This is rival 6: we would test costumes|
|real fields, but the label marks a tool or topic|TheoremQA (354 theorems, each filed once), MIPLIB-NL|same build. In MIPLIB-NL's largest class, "assignment", a resting state of a gene network stands beside choosing depots|
|very many kinds by a recorded equation or solution program, but no trustworthy field|MathQA (37,259 problems, each with a program; the checker gives .45 that 120 kinds pass by the letter, .05 in earnest), Math23K (2,187 equation templates), Dolphin18K (5,871)|the field: MathQA's categories come from word counts and agree with people in 74.5% of 100 cases, the others name none. A program is nearer to a method than to a build; many near-copies; geometry is inside|
|built alike on purpose, but inside one field, or not to be solved|physics problem banks (26 banks, 10 to 48 problems each), sorting studies with 5 causal forms in 5 fields|a second field, or an answer to check|

**So nobody seems to have made what HRLR needs:** problems with answers, from fields that are really different, linked by how they are built. That is a gap worth naming, and it is only "not found": one evening, web pages only, some pages closed. *The readers screened for 8 problems per kind first, so sources with very many kinds and few problems each were not searched for on purpose (see section 3).*

**Forecasts scored:** 120 kinds (.06): no. 20 kinds (.30): no. Best source by number is dressed-up templates (.65): yes.

## 3. My own rule was tighter than the test needs
*Found after the search, so it changes nothing in section 2.* I had asked for 8 problems per kind because T1 was sized that way. The size reviewer's model, run for other shapes ([shape.txt](../../../results/HRLR_MATERIAL/rules_v4/shape.txt), four answers per problem, spread between kinds *assumed* at 10 points, not reviewed):
|problems per kind|kinds needed to see a lead of 5 points in 8 of 10 cases|a lead of 7|to stop a useless relative|
|---|---|---|---|
|8|120|60 to 80|100|
|4|200|100|140|
|2|320 to 360|180|220 to 240|
|1|600 to 800|320 to 340|450|

~~One problem with one far relative is already usable. What T1 needs at least is about 450 different linked pairs.~~ *Wrong as first written (commit 2d6955c, its title included):* T1 compares with a **near relative**, too, and with one problem per kind there is no brother problem to serve as one. So each kind needs a **set**: a problem with a checkable answer, a worked far relative, a worked near relative, and a dictionary by somebody who has not seen the solution. ~~**About 450 such sets** stop a useless relative and show a lead of 7 points; a lead of 5 needs 600 to 800.~~ The table also uses T1's older, easier pass rule. T3 has not been recomputed.

**Recounted under the present rule (26 December, 00:07):** two fresh agents computed it separately and agree within 9% (four answers) and 19% (one answer); a third [checked both](../../reviews/REVIEW_T1_SETS.md) ([sheet](../../../results/HRLR_MATERIAL/sets/SHEET.md), programs beside it). Everything rests on assumed leads, spreads and luck; no solver was measured. One problem per kind, **four answers per problem and arm**:
|what is to be seen in 8 of 10 cases|sets|
|---|---|
|a lead of 7, the control package keeps 3 points|460 to 630; 330 to 390 if package and control share their luck with single problems|
|a lead of 5, the control keeps 2|860 to 1,150; 620 to 730 with shared luck|
|a useless relative is stopped|290 to 420 (near relative +7 to +10), 410 to 550 (+5)|

So plan with **about 630** for a lead of 7 and **about 1,150** for a lead of 5; the first 60 kinds then correct the number. With *two* problems per kind that serve as each other's near relative, 280 to 430 kinds for a lead of 7. **A set needs five things, not four:** the false relative was missing from my list.
A source should therefore be judged first by how many different builds it links. *Whether this rescues a source of section 2 is not settled:* the sets with one to five problems per kind (Logical Isomer Sets, IsoSci) are written by language models, the statistics test has one field, and the equation collections name no field; but nobody searched with this looser shape in mind.

## 4. What follows
1. **OEIS stays the open lead.** Its links are written by many outside people. It is paused, without a verdict, and section 3 may not be used to read its result more kindly ([OEIS1](../../preregistrations/OEIS1.md), deviation 8).
2. **CLadder** (6.5 MB, MIT licence) could serve as a small trial of the *instruments* with costumes. Not proposed now: it cannot answer the question, and an easier substitute is what the owner has warned against.
3. **If OEIS fails too:** first a second search, for many kinds with few problems each; then people who know two fields and write down sets as described in section 3, ~~about 450~~ about 630 of them for a lead of 7 (section 6 for a first, coarser look). That is real work for others, not a download.

## 5. A seventh family: links that authors state themselves (25 December, ~~23:10~~ 23:06)
"Formally identical to", "can be mapped onto": there the fields are real and the link is somebody else's. Rule, odds and result: [LINKS1](../../preregistrations/LINKS1.md).
**Result (23:25):** closed for the part looked at. Six of 98 passages, about 67 papers (14 to 227) against 450; two of the four papers that could be read bear the claim out. Three quarters of the passages were removed unseen by the reserved words, so the whole source is *undecided*, not empty. It gives two real links with an outside author and a solvable question: voting power = threshold logic, and best split of a network = spin system (for the second, the result that answers the question comes from other papers). One agent read the papers; nobody reviewed that reading.

**What this means for the search.** LINKS1 was the first attempt at the "second search" of section 4, run early because OEIS waits; the search is not used up. But the list of reserved words was made for short OEIS entries. In ordinary scientific prose it removed 76% unseen. A second source in prose would probably end "undecided" for the same reason, so none is started with this list. A narrower filter, fixed beforehand and only for a *new* source, is the owner's decision; the 310 removed passages stay unread either way.

## 6. How many sets if the gain is large? (26 December, 00:07; own computation with the checker's program, not reviewed)
All numbers above are for *small* gains, 5 to 7 points. In my reading the owner's picture (a problem seen in the form in which it is easiest) would show as a *large* gain; the owner has named no size. So, with T1's pass rule **unchanged**, one problem per kind, four answers, the control package keeping .4 of the lead ([program](../../../results/HRLR_MATERIAL/sets/large/large.py), [output](../../../results/HRLR_MATERIAL/sets/large/large.txt)):
|true lead of the package|sets, if the solver alone solves 45 of 100|sets, if it alone solves 10 of 100|
|---|---|---|
|7|450 to 620|250 to 320|
|10|230 to 300|135 to 170|
|15|100 to 135|75 to 90|
|**20**|**60 to 76**|**50 to 60**|
|30|31 to 38|30 to 36|

*Assumed besides:* every text has its own luck with single problems; near relative = lead + 5; leads differ between kinds by 10 points (45 of 100), by 5 (10 of 100, leads of 7 and 10), or by half the lead if that is more.

**What a first look with about 75 sets could say** stands in a draft of its own, with a rule that can also say no: [COARSE_LOOK](COARSE_LOOK.md). ~~If it does not pass, that is undecided.~~ *(Corrected 00:10: with "the upper end lies below 15" as a separate verdict, a useless relative is recognised in 96 to 99%.)* ~~Near examples gave 7 to 16 points over random ones.~~ *(Corrected: 15.7 and 8.1; the 6.7 was over a plain embedding.)*
**No old verdict moves.** [LINKS1](../../preregistrations/LINKS1.md) stays closed under its frozen limit of 450. Measured against 75 sets its range (1 to 212) would be *undecided*; that is for a new rule, not for that one. The limits of OEIS1 stay frozen, too.
