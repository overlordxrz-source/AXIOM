# Review packet: TABLES1
**Claim under review:** the verdict lines P1 to P5 in `test_main.log` and `test_fields.log`, read against [the registration](../../research/preregistrations/TABLES1.md), and nothing beyond them.
**Order of events to check in git (branch `claude/tables`):** registration and all programs first, then the fresh slice. Were extraction, scoring or verdict programs changed after the registration commit?

| step | command (from `experiments/TABLES1`, write only to scratch) | expected |
|---|---|---|
| tables | `python3 -B extract.py test 0 2 S/test0.pkl`, the same with `1`, then `pool.py S/fresh 2 S/test0.pkl S/test1.pkl` | the counts in `test_tables.log` |
| scores | `python3 -B score_columns.py S/fresh0.pkl 0 1 S/freshc0.pkl 2 12`, the same with `1` | the counts in `test_tables.log` |
| verdict | `python3 -B verdict.py S/freshc0.pkl,S/freshc1.pkl main` and `fields` | the two logs |
| controls | `python3 -B controls.py` | `controls.log` |

Slice B (added after counting, before any verdict; see the end of the registration): `extract.py wide 0 2 S/wide0.pkl dev0.pkl,dev1.pkl,test0.pkl,test1.pkl` and so on; logs `wide_tables.log`, `wide_main.log`, `wide_fields.log`. The pickles I used are in `/private/tmp/claude-501/s/723110316957/scratchpad/tables/` (dev0/1, test0/1, fresh0/1, freshc0/1, wide0/1, wideb0/1, widec0/1), read only. The clock times written inside the registration run one to two minutes ahead; the commit times are right.

**Where I would attack**
1. Leak: does any way, build measure or trial run see a hidden cell, or the choosers a table of the field they are judged on (the same paper, the same table printed twice under another field)?
2. Is the look a fair rival? Same learner, same tuning, but is its material poor? Try to make a better look without comparing cells (field name, nearest tables by words, trees).
3. Is `build` just a cheap trial run under another name? How much is left when the three "follows another column" measures and "like its nearest row" are taken out?
4. Weights and intervals: the bootstrap draws tables inside fields and keeps the fields fixed. What happens if fields are drawn too, or if every table counts the same?
5. Does the saving live in a few odd tables (percentages adding to 100, a column that is another column in other units, a running number)? Drop columns that another column gives almost exactly and look again.
6. Wording: does the reading claim more than the menu of eleven supplied ways allows?
