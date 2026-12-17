# H2 draft · Measure the ceiling before training another judge (NOT registered, nothing run)

*Superseded by [the registered protocol](H2_ceiling.md).*

**Question.** H2 says a system should decide what to keep by its estimated usefulness for *future* tasks, learned from experience. Across the pilot, the forks, AX14, AX16 and AX17, a learned judge never reliably beat a fixed probe that saw the same evidence. Two explanations remain: our judges were poor, or the evidence leaves nothing more to gain. More training cannot tell them apart. A ceiling can.

**Prior art here.** AX14 derived the best *linear* score; AX16 split prediction from ranking; AX17 tried three training objectives and missed all three forecasts. None computed the best possible decision from the same evidence. The oracles used so far see the truth, so "oracle minus fixed" overstates what any judge could gain.

**Design, AX14's generator unchanged.** For each episode the judge sees eight noisy values z and one noisy second look u. Compute the exact posterior mean gain of deleting each slot, and act only if the best is positive. This Bayes rule is optimal for its assumed law, by definition. Compare four policies on fresh draws:
1. *Fixed probe* (the standing champion) and *no change*.
2. *Bayes, told the law:* upper limit for any judge on that law.
3. *Bayes, told only the pool of training laws:* the limit for what could be learned from those laws, applied to held laws.
4. *Bayes over a broad family of laws, inferring the law from all eight slots:* what transfer could offer at best under that family.

**Decision written before any run.**
* If (2) beats the fixed probe by < .01 on most held laws, no judge can win here. Close this generator for H2 for good.
* If (2) wins clearly but (3) and (4) do not, the limit is knowing the law. Learning across laws is the problem to attack, and more training on two laws is pointless.
* If (4) wins clearly, a target exists that a learned judge can be measured against, as a share of the ceiling.

**First guesses.** (2) beats fixed by ≥ .01 on at least 3 of 4 new laws: .80. (4) does so on at least 3 of 4: .45. (3) does: .30.

**Controls.** With noise near zero all informed policies must match the oracle; with the second look shuffled, Bayes must lose its edge; posterior means must be calibrated (predicted against realized gain) on fresh draws; a planted wrong law must do worse.

**Limits.** A Gaussian toy, not a network. A ceiling here says nothing about pruning real networks; it only decides whether this test bed can answer H2 at all. Cost: seconds of CPU. Run after X5 is closed, with fresh laws and seeds.
