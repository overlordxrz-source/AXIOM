# X6 count · reading (exploratory; seeds 6600–6609, 140 tables, 3,040 CPU s, both processes exit 0, code hash checked)

Numbers: [score.stdout](score.stdout), from [score.py](score.py) on the raw output committed before scoring.

| forecast | prob. | outcome | hit? |
|---|---|---|---|
| P1 10% typos: unseen ≥ .99 in ≥ 8 | .80 | 8 of 10 | yes |
| P1 20% typos | .60 | 10 of 10 | yes |
| P2 Z2×Z24 map ≥ .70 of unseen in ≥ 8 | .70 | 7 of 10 (6 after peel) | no |
| P3 scope ≥ .95 on Z2×Z24 and region in ≥ 8 each | .75 | 2 and 9 | no |
| P4 scattered: scope within .02 of "always hit" | .95 | +.022 on average; per table it swings from −.14 to +.35 | no, by .002; the real finding is that scope is unstable there |
| P5 law + shift ≥ .95 of unseen on Z2×Z24 in ≥ 8 | .70 | 2 of 10 | no |
| P6 rival completes Z2×Z24, refuses the rest | .95 | as forecast, 140 of 140 | yes |
| P7 leftover one constant in ≥ 8 | .60 | 3 of 10 | no |
| P8 (a) fit alone ranks a wrong map at least as high as the correct one in ≥ 5; (b) law plus leftover ranks the correct map first in 10 | .80 | (a) 5 of 10; (b) 8 strictly, 2 tied at 1.000 (the search found a complete account) | yes |

Brier .339 over nine scored statements; saying 50% every time would have scored .250, so I was overconfident. The amended expectations written before the run (P2 .40, P3 .25, P5 .05, P7 .10) were closer.

**Stop rule.** P2 was met in 7 of 10, not fewer than 5; scope reached .961 on region. So the rule does not stop X6.

**What this shows.**
1. *Where* a borrowed law holds is learnable when the exception is one block (region: scope .96, and 9 of 10 at ≥ .95), not when the law is only slightly wrong everywhere along a seam (Z2×Z24: .82).
2. On Z2×Z24 the cheap search lands on a near-correct map, not the correct one. When the correct map is planted, law plus one shift explains all fit entries; the found accounts explain .89–.93 of them (.84–.86 of unseen entries), except 2 of 10 that are complete. Fit alone does not reliably prefer the correct map: in 5 of 10 tables the best-fitting map found fits more entries than the correct one (in one of those five the search's final account was complete anyway). This corrects what I told the owner from practice ("three of three"): on fresh seeds it is half.
3. **Search failures, not limits of information.** The tool failed on *clean* x+y in 2 of 10 tables (unseen .79, .78), on typo 5% at seed 6607, and on scattered at 6601 and 6603. Seeds 6600 and 6608 fail on both clean and 1% typos, and the information is plainly there, so the search is the problem.
4. Peeling sometimes adds a spurious shift on tables with typos (law + shift .96–.99 where the law alone is 1.000): the description rule here has no price for a shift, so it fits noise.

**Consequence for the design.** Points 2–4 say the step I was approximating needs an explicit account with a price on every part. That is the switch finder ([FORECAST](../switch/FORECAST.md)), written before this reading.
