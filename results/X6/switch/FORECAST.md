# X6 switch · Given only "add" and "undo", can the switch be found? Written before any run (exploratory, no network)

**Explanation language.** One position per symbol on the wheel of 48. Two hidden row groups, two hidden column groups. Each of the four blocks uses x+y with *undo* on neither, x, y or both, plus one constant shift. The system is told the language, not the groups, which block does what, or that a switch exists. This is a hand-written hypothesis space: finding a setting in it is search, not invention.

**Choice rule.** Shortest account: misses × log2(48) bits, plus bits for every group label, *undo* and shift that is actually used.

**Tables** (40% given, a third of that held for validation, fresh relabelling per seed): clean; D24 (needs the switch); Z2×Z24 (needs a shift); *Dic12* (needs switch and shift together; never used in this project); *random switch* (x+y or x−y by a random half of the rows; not a group); D24 with 10% wrong given entries; region; scattered; isotope; random.
Not expressible as far as I know, kept as floors: isotope, random.

**Procedure.** Develop on seeds 6690–6692 only. Then count once on 6700–6709.

**Forecasts for the count** ("solved": ≥ .99 of unseen entries right)
* S1 (.70) D24 solved in ≥ 8 of 10. S2 (.70) Z2×Z24 ≥ 8. S3 (.60) Dic12 ≥ 8. S4 (.60) random switch ≥ 8. S5 (.45) D24 with 10% wrong entries ≥ 8.
* S6 (.90) clean solved in ≥ 9 and described with no group, undo or shift.
* S7 (.95) isotope and random: validation < .10 in all 20.
* S8 (.80) the correct account is the shortest found wherever the table is solved (its true length, computed separately, is never beaten by a wrong account).

**Stop.** S1 and S4 both solved in < 5 of 10: switch discovery is not shown even with an exact tool, and no network version is built.

**Note before the count.** The code ran once on practice seeds 6690–6692 and was not changed afterwards. Practice: clean, D24, Dic12, random switch and D24 with 10% wrong entries solved 3 of 3 (Dic12 once at .986, under the .99 bar); Z2×Z24 2 of 3; isotope and random at floor. Forecasts stay as written. `rows_match` is descriptive only: the same table can have an equivalent account with the switch on the columns.
