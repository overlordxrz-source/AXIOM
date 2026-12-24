# Before the Ding II, first practice (24 December 2026): not usable as a comparison
14 small networks (pilot.py, width 64/256, 1,200 direct answers, phase 1 of 1,000 updates).
- *step*: every step right in seeds 12, 13, 14, 81% on the last step in seed 11. So stepping **was** learned. ~~"Under-trained"~~ (written in the ledger note of #89 and told to the owner) was wrong; it was inferred from the loss alone.
- *scram*: loops 2 and 4 right in 0% of cases, loop 1 in about half. These loops concern only k = 7 to 8, 8, and 4 to 8, and the loss weighted loops by their number of cases. **The control was the faulty part**, so step against scram says nothing here.
- *power* (steps with f^7) was fast in both seeds (750, 2,250). If that repeats, practice gives the circle, not the rule.
