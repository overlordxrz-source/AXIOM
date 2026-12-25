# Check of ABC.md and DEF.md by a third reader
25 December 2026. Papers, READMEs, instance pages, file-size listings. No data opened. (t) = I read the paper's text. "Mine" = my arithmetic or judgement.

**Result: none of the four sources I could read documents a single kind that meets all four points. The fifth, OptiBench, stays unread.** The readers missed three sources or families; none fills T1 or T3.

## The five
|source|numbers|label marks the build?|fields|kinds meeting all four: documented / my guess if someone marks fields|download to count|
|---|---|---|---|---|---|
|[NLCO](https://arxiv.org/pdf/2602.02188) (t)|right: 43 tasks, 6,450|yes|language-model stories, 50 per task; field not recorded|0 / 20-35, all costumes|story files about 25 MB (mine); repository 323 MB|
|[OptMATH](https://arxiv.org/pdf/2502.11102) (t)|class table: 45 names, 56 generators; text says 53|partly|random scenario|0 / 15-30, all costumes|1.77 GB; unknown whether it records the class|
|[TheoremQA](https://arxiv.org/pdf/2305.12524) (t)|right: 800, 354|no: theorem|natural|0 / 0|repository 2 MB, columns unknown. The 4.9 MB Hugging Face file lists no theorem or field column|
|[MIPLIB-NL](https://arxiv.org/pdf/2602.10450) (t)|223 right; the type table names about 94|no, refuted|mixed; no type-by-field table|0 / 0-2|69 MB|
|OptiBench (Wang)|not checked, page closed|unknown|unknown|unknown; ceiling 16|unknown|

ABC missed that [MIPLIB-NL's repository](https://github.com/optsuite/MIPLIB-NL) is public (CC BY-SA 4.0 by its README). Its current type table adds six classes to the nine.

## Printed examples worked through
- **MIPLIB-NL, "Assignment"** (13 names, the only class with 8): [bnatt400](https://miplib.zib.de/instance_details_bnatt400.html) seeks a resting state of a Boolean network in biology, [rmatr100-p10](https://miplib.zib.de/instance_details_rmatr100-p10.html) is p-median, [f2gap40400](https://miplib.zib.de/instance_details_f2gap40400.html) is generalised assignment. Not the same after renaming. "Set multi-cover" holds [beasleyC3](https://miplib.zib.de/instance_details_beasleyC3.html), a network-flow problem. Six names stand in two classes. ABC's "at most 1" becomes 0.
- **NLCO, routing:** parcel vans from a centre, school buses from a depot. Rename parcel to pupil: the same problem. The label holds, but both are transport. Hitting set is set covering with its sides swapped, so builds are fewer than 43. Seven tasks touch time (reserved).
- **OptMATH:** medical stations covering districts is a true set multi-cover. But "Supply Chain Optimization" is a topic, and "Diet" has three generators.
- **TheoremQA:** I found no two printed problems with one theorem, so no comparison. DEF's unread figure shows geometry 27 and group theory 11: reserved content is certain.

## OptiBench
Perhaps an early form of [Bench4Opt](https://arxiv.org/pdf/2510.27610) (t): 16 classes, an equivalence test, first author Wang. Against: 816 problems there, 394 here, and those are [197 told twice](https://arxiv.org/pdf/2607.29431). Not settled. With 16 classes it cannot serve T1 or T3 or reach 20 kinds. It could still overturn "not one kind".

## Missed
1. **[CLadder](https://arxiv.org/pdf/2312.04350) (t), causal questions: the best label.** 10,112 yes/no questions with computed answers; graph, query type and story are recorded. Graph plus query is the build. The paper's rules give 38 to 68 pairs (mine). Against: two to five stories per graph; the three printed for "confounding" are all medical; no field recorded; only about a third (mine, from the stated balance) are sensible stories, the rest odd or nonsense. Textbook costumes made by people. Documented 0; my guess 10-35. [6.5 MB, MIT](https://github.com/causalNLP/cladder).
2. **[MathQA](https://arxiv.org/pdf/1905.13319) (t).** 37,259 problems with solution program, category and answer. Programs are not counted. Against: categories come from word counts and match people in 74.5% of 100 cases, so error alone can put a program in "two fields"; a program is nearer to method than build; many near-copies; 27% of formulas miss the answer (Miao, quoted in [MATH](https://arxiv.org/pdf/2103.03874)). Geometry is inside. [7 MB](https://www.tensorflow.org/datasets/catalog/math_qa). Odds of 120 kinds (mine): by the letter .45, in earnest .05.
3. **Word problems with equation templates** ([survey](https://arxiv.org/pdf/1808.07290), t). Math23K: 23,161 problems, 2,187 templates. Dolphin18K: 18,460 and 5,871. ALG514: 514 and 28. DEF searched these but gave no counts. Many kinds, a fair build label, but the survey mentions no field. Documented 0.

## Bottom line
No source for T1 or T3. Only CLadder is worth a question to the owner: a small pilot with costumes, not a test of fields.
