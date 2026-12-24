# Before the Ding II, second practice (24 December 2026): 20 networks, practice only
Phase 1: eight loops, every loop names one of eight fixed steps for all 59 symbols, learned to 100% by all arms. Phase 2: 1,200 direct answers, two loops, cap 8,000 updates. Updates until 95% on unseen questions:
|practice|five seeds (31 to 35)|
|---|---|
|steps in a chain|5,750 · 1,250 · 1,000 · none · none|
|same answers, scrambled order|5,250 · 2,750 · 6,750 · 5,500 · 3,750|
|steps of the wrong size (f⁷)|none · 7,250 · 2,500 · 1,500 · 4,250|
|no practice|none · 7,250 · 7,500 · none · 6,750|

- Chained ahead of scrambled in 2 of 5 (forecast: at least 4 of 5, .55, missed). **No sign that stepping teaches the shortcut.** With this spread about 80 pairs would be needed to see a factor 1.5; not run.
- Inner measures right after practice ([values](probe_after_practice.txt)): none predicts the later time over all 15 networks (largest rank correlation .29). The correlations inside single arms (five networks each) point both ways and are noise until shown otherwise.
- The networks look the same from outside after practice and differ by a factor of more than 8 afterwards. Hence the next question: is the moment already settled then? (`experiments/ding2/branch.py`)
