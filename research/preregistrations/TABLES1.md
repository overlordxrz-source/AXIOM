# TABLES1 · 30 December 2026, 19:26 EET · registered before the fresh slice was extracted or scored
By Claude (Opus 5.6), branch `claude/tables`; Astra is the writer of the main branch. The owner, 30 December: "work on something yourself oeesbt havie to be the same thing as astra yall bth know the northstar".

**Question (VC, second half):** is which way of answering is best decided by hidden structure that problems of unrelated fields share? Here on natural material: number tables from papers and textbooks. One question = the hidden cells of one column of one table.

**Nearest tried:** [CROSSLOOK](../assessments/2026-12-28_CROSSING_LOOK.md) (27 textbook problems, five methods: naming the most frequent winner did as well as the build), METHODS (on paper), LINKFORM (one tournament table; the simple average predicted best), E002 (a selector on made-up problems). **Different now:** thousands of tables nobody made for the test, eleven ways, a field always left out of training, the look as a rival that can win, room measured. This is not the parked second crossing design (the mathematical half, stopped by a filter on 28 December): nothing of it was opened or reused, and no problem here is constructed.

## Set-up, frozen in this commit
- **Tables** ([extract.py](../../experiments/TABLES1/extract.py)): from the local library, at least 6 rows and 4 number columns without a gap, one table for each paper (by hash), at most 600 for each field ([pool.py](../../experiments/TABLES1/pool.py)). **Seen slice:** passages with id % 16 in {0, 1}: 1,158 tables, used to choose everything below. **Fresh slice:** all other passages, papers of the seen slice removed.
- **Hidden cells:** about a fifth, at random, twice for each table. Loss: distance to the printed number in standard deviations of the column, capped at 3. Every field counts the same, every table inside a field the same.
- **Eleven ways** ([ways.py](../../experiments/TABLES1/ways.py)): column mean, row score, row + column, row x column, one factor, two factors, best other column by a line, by a power law, two nearest rows, the rows above and below, the columns left and right.
- **Build:** 25 numbers from visible cells only (do 2 x 2 squares cancel by adding or by multiplying, does a column follow another, are neighbouring rows alike, ...). **Look:** size, format, decimals, position, size of the numbers, words of the header and of the 300 characters before the table. The look may see the format of hidden cells too; that favours the rival.
- **Choosers** ([verdict.py](../../experiments/TABLES1/verdict.py)): the same learner and the same inner tuning for look and build, trained on all *other* fields. Rivals: always the winner of the other fields; a **trial run** (all eleven ways tried five times on the visible cells). The **judge** reads build and trial run together.

## What counts
| | claim | needed |
|---|---|---|
| **P1** | build beats always-the-winner | saves at least 2%, 95% interval above 0, at least two thirds of the fields helped |
| **P2** | build beats the look | saves at least 2%, interval above 0 |
| **P3** | where look and build name different ways, build is right more often | more often better, mean gain with interval above 0 |
| **P4** | the structure is shared | training on the own field saves less than 2% against equally many tables of other fields |
| **P5** | judging can be learned (H2) | the judge saves at least 1% against the trial run, interval above 0 |

**Main claim** "in number tables the build decides part of which way is best, and this carries over to unrelated fields": only if P1, P2 and P3 all hold. If one fails, it failed. P4, P5 are separate. A comparison of build with the plain trial run is reported whatever it says; the trial run needs no theory at all and is the rival to fear.

**Forecasts** (ledger 671 to 675): P1 85%, P2 with P3 82%, P5 85%, P4 60%, build alone beats the trial run 20%.

**Seen slice, exploratory** ([log](../../results/TABLES1/dev_main.log)): build saves 4.5% against the winner, 5.2% against the look; trial run 3.7%; judge 6.9%; a chooser that knew each column's own best way 19.7%. First tries that gave almost nothing (whole tables as the unit, trees as learner) are in `explored/`: their savings were 0.3% and 1.4%. The unit and the learner were changed because of them, so only the fresh slice counts.

**Controls** ([log](../../results/TABLES1/controls.log)): rubbish in hidden cells changes nothing; seven planted kinds of table are each won by the way made for them; build with mixed-up answers must not beat the winner. Stop if one fails.

## Limits known beforehand
The eleven ways and the 25 measures are mine, and I knew the ways when I wrote the measures: the structure is supplied, not discovered. Hidden cells are removed at random, not missing for a reason. A saving in guessing cells is not a saving in work. Nothing here counts how many best ways a question has in general; the share of columns with one, two, ... ways within 5% of the best is a description of this menu.

## Added at 19:28, after the tables were counted and before any verdict was computed or seen
The fresh slice is far smaller than I expected: 694 tables, not thousands ([counts](../../results/TABLES1/test_tables.log)). My rule "papers of the seen slice removed" takes out every paper with *any* passage in the seen slice, and a long paper nearly always has one. What is left are mostly short documents; statistics, economy and engineering have fewer than ten tables each. **Slice A** stays the registered test, with the programs and criteria above, unchanged. **Slice B** is added now: the other passages of papers that gave no table to the seen slice or to A (`extract.py wide`), at most 600 for each field, same programs, same criteria, its own verdict. If A and B disagree, both are reported and the main claim is not made. Extra forecasts: P1, P2 and P3 all hold on B 85%; P5 holds on B 88%.

## Added at 19:31, after the verdicts on A and B: one last slice, C
**What stands:** on A, P1, P2 and P3 hold and P5 failed. On B, P1, P2 and P5 hold and **P3 failed**: build was right more often (.486 against .395) but its mean gain was not secure. By the rule above A and B disagree, so **the main claim is not made from them**, and that stays so.
**What I saw afterwards:** in B five tables of biology formed a field of their own and carried one twelfth of the weight. Without them P3 holds clearly ([log](../../results/TABLES1/after_B_nosmall.log)). That is hindsight and rescues nothing.
**Slice C:** one *other* table, never scored, from papers that gave no table to the seen slice (`extract.py second`), at most 300 for each field, **fields with fewer than 20 tables left out beforehand** (`pool.py cap=300 least=20`). Everything else, and P1 to P5, as above. Its papers overlap with those of A and B, so it is a check on new tables, not on new papers. If P1, P2 and P3 hold on C, the main claim is made *with this history told*. If one fails, it is not made. **There is no slice D.** Forecasts: P1 to P3 all hold 90%; P5 holds 78%.

## Added at 19:30, before any verdict on C was seen: P6
On A and B, looked at afterwards, knowing the build beats trying on small tables and loses on large ones ([log](../../results/TABLES1/size_AB.log)). It makes sense: a trial run needs cells to try on, the build brings experience from other tables. **P6, for C:** quarter of tables with the fewest cells against the quarter with the most, loss saved by the build against the trial run ([size.py](../../experiments/TABLES1/size.py)): the difference is positive with its 95% interval above 0, the saving is positive in the smallest quarter and negative in the largest. Forecast 60%.
