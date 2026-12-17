# X3b · Try several mechanisms briefly, keep the best: does that work, and where does the variation come from?

Follows [X3](../experiment_reports/X3.md): looking inside a body failed; post hoc, a short trial predicted well. This is the "propose, test, reject" step of the [X4 draft](X4_draft.md) in its simplest form. Transformer only. Early stopping and successive halving are standard (Jamieson and Talwalkar 2016); no novelty claim.

**Design, fully crossed.** Ten fresh Z_48 bodies (seeds 3401–3410, X3 recipe, one thread; valid if ≥99% held; at least 6 valid or the run is void). Eight targets: four relabelings with their own 30% split for each of Z48 and Z4×Z12 (target seeds 3501–3504). Every body is aligned to every target with X3's procedure, embedding initialisation depending on the target only. 80 fits.

**Selection rule.** For each target, train all valid bodies for 500 steps, keep the one with the highest validation accuracy so far (ties: lowest seed), finish only that one. No held data is used. Cost in steps: 500·B + 1,500 at most, against 2,000 for one body.

**Forecasts.**
* V1 (.75) Spearman ρ between validation at 500 steps and final held accuracy is ≥ .7 on each table, over all valid body–target pairs.
* V2 (.65) the selected body's mean held accuracy over the 8 targets is ≥ .90.
* V3 (.70) it is within .05 of the best body chosen with hindsight, on average.
* V4 (.85) it beats the average body by at least 10 points.
* V5 (.55) stable differences between bodies explain less than a third of the variance of held accuracy (two-way random-effects estimate, body component over the total, both tables pooled after removing table means).

If V4 misses, trying several mechanisms is not worth its cost here. If V5 hits, no readout of the body alone, however clever, could predict much; the fit depends on body and target together. Costs of training ten bodies are reported, not hidden: this tests *choosing*, not the total saving.

Code at registration (sha256): x3b_run.py 75f977304173671b477986e993da4f3534e4c2a2da4a84680d1827e33a78f19b; x3_run.py 5745bee119eb1e16c171c45898874f121adec950f91b556ae01348efd27f8d17; x2b_run.py 16579b62f2abf12e747a1bea56f14a95e70318a7152f50dd2ffc5fd9463f46c1; x2_run.py 752e1d20eb1618a7c7b863ed69ebbe67632a57ce271d1537a8220b81dc49f629; x2_groups.py e89d681fb3b52beabaea3c7ceb7f1bf952d8d3449132a77537a1c591aa9c837f
