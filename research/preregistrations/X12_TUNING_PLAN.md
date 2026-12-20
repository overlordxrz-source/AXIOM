# X12 tuning round (development, not counted). Written 2026-12-19 before any of these runs

**Why.** After 4,000 steps, seed 90, the network trained with correspondences reads new instances of kinds it *knows* at only 59.3% (untrained 55.6, told 62.8, best conventional 69.4; 160 surfaces). It is undertrained. A failure on unfamiliar kinds would then say little.

**What is already known on spent hidden kinds** (seed 90, 160 surfaces, accuracy / matching percentile): pairing 56.8 / 65.5, no pairing 56.6 / 63.6, untrained 55.3 / 61.1, told 59.7 / 68.9, met the kinds 60.7 / 72.5, best conventional (ICA) 67.3 / 76.9.

**Fixed plan.** Three variants of the correspondence system, 4,000 steps, seed 90, twelve spent kinds:
- A: pair weight 1 instead of 0.3
- B: as A, 24 item sets of 24 items instead of 12 of 48
- C: as A, the reference surface in half of the pairs instead of a quarter

**Rule.** Judged ONLY on new instances of four kinds it was trained on (the same 160 surfaces). The best variant is taken if it beats 59.3 by at least 1 point; otherwise the present setting stays. The four hidden kinds are not scored for these variants, so transfer is not tuned.
The chosen setting applies to every system alike. Then 16,000 steps, all systems, and no further tuning. One 16,000-step check (seed 91, pairing and no pairing) sets the forecast only.
