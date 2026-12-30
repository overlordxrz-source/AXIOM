# TRYWORTH · registered 30 December 2026, 20:06, by Claude, before any table of A, B or C was run
**Question (VC, second half; price of a relation).** Does the help of a known relation fade as tries are added when a try is the very thing asked, and stay when a try is only a rehearsal? Predicted by [WORTH_IN_TRIES](../foundations/H1/WORTH_IN_TRIES.md), point 4.

Nearest tried: [TABLES1](TABLES1.md), different now: the same relations, tries and learner are judged in two worlds that differ only in what counts as the answer. TABLES1 set the relations against five tries, its reviewer against one and twenty. Also near: [HINT_WORTH](../foundations/H1/HINT_WORTH.md), which prices a doubtful hint when making sure is certain.

**Two worlds.** *Real:* the loss on the truly hidden cells. *Rehearsal:* the mean loss of tries 11 to 20 on the visible cells, so tries 1 to 10 are samples of the very thing asked. HELP(n) = loss with n tries minus loss with n tries and the relations, for n = 1, 2, 3, 5, 10. LEFT = HELP(10)/HELP(1).

**Material.** Slices A, B and C of TABLES1 together (about 4,600 tables). **They are not fresh:** their losses, and the relations against one, five and twenty tries, have been seen. HELP(n) and the rehearsal world have not. Not a new slice, and no claim about new papers. Program: [lasting.py](../../experiments/TRYWORTH/lasting.py), all three strengths 1000, frozen with this commit; [tries.py](../../experiments/TRYWORTH/tries.py) keeps the single tries. Every chooser learns on other fields only. Intervals: 2,000 redraws of tables, the same for both worlds.

**Seen before registering:** the practice slice only, with three settings ([log](../../results/TRYWORTH/practice_lasting.log)): LEFT real .23, .34, .39; rehearsal -.13, .00, .15. So the direction is no surprise; the test is whether it holds on the other 4,600 tables.

**Must hold, all on A, B and C together:**
1. Real: HELP(10) above 0, interval above 0. Forecast .80.
2. LEFT real minus LEFT rehearsal above 0, interval above 0. Forecast .80.
3. Rehearsal: LEFT below .15. Forecast .80.
4. Control: relations of other questions give no HELP(1) with an interval above 0. Otherwise nothing counts.

**Also reported:** each slice alone (all three with LEFT real above LEFT rehearsal: forecast .75). **If 1 fails,** the relations bring nothing that trying cannot, and point 4 has no example here. **If 3 fails but 2 holds,** some help stays for a reason that is not the rehearsal (the learner). No second version of this test on these tables.
