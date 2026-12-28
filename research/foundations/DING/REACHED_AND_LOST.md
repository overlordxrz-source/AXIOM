# When is a right answer really lost? (Before the Ding, one attempt; draft of 28 December 2026, not reviewed)
**Question (owner, [28 December](../../directives/2026-12-28_BEFORE_THE_DING_REACHED_AND_LOST.md)):** can a model reach the right answer inside, lose it, and write something wrong in the same attempt, and does a look inside tell more than the output's own probabilities?
**Known, not ours:** right early, wrong late ("overthinking") is seen in image networks, by the authors' count in up to half of the errors ([Kaya and others 2019](https://arxiv.org/abs/1810.07052)), and in language models shown wrong examples ([Halawi and others](https://arxiv.org/abs/2307.09476)). Training by a proper loss makes outputs honest in a wide sense ([Błasiok and others 2023](https://arxiv.org/abs/2305.18764)). What follows is elementary, and **statement 6 is a published one in other words**: in [Błasiok and others 2023, "Loss minimization yields multicalibration"](https://arxiv.org/abs/2304.09424), appendix B (read in summary only), a bias β against any auditor lets the log loss be lowered by at least 2β²; here the auditor is "the draft's answer, where the machine changes its mind", and the division by D is a small sharpening. The use as a yardstick for "lost" was not found in a short search; nothing is claimed as new.

**Words.** Truth Y, one of n answers. *Output* p: the probabilities at the end; F its first choice. *Draft* G: the answer the machine would give at an earlier moment, read off by a rule fixed beforehand. **Lost:** G = Y, F ≠ Y. **Found:** F = Y, G ≠ Y. *Lead* = p_F − p_G ≥ 0.

**1. The toll: some right answers must be lost, and the output foretells how many.** If the output stays honest after a look at the draft (P(Y = y | p, G) = p_y), then
P(lost) = E[p_G ; G ≠ F], P(found) = E[p_F ; G ≠ F] ≥ P(lost), and no rule that sees p and G beats writing F.
*Proof.* Given (p, G) with G ≠ F the draft is right with chance p_G and F with p_F; F has the largest chance. ∎
So "it had the right answer and threw it away" happens in every imperfect machine that ever changes its mind, also in a perfect judge. **Seeing it shows nothing. Only the excess, P(lost) − E[p_G ; G ≠ F], speaks of knowledge the output does not have.**

**2. What a look inside is worth.** Let e_G = P(Y = G | p, G) − p_G and e_F the same for F. The best rule that may switch from F to G gains exactly E[(e_G − e_F − lead)⁺ ; G ≠ F]. So a draft can know something the output does not (e_G > 0) and still be worth nothing, as long as it nowhere makes up the lead.

**3. Dice do not count.** If words are drawn by lot, let V_t be the chance, after word t, that the attempt still ends right. V_t is a fair game (its next value is on average the present one). So of the attempts that ever stand at chance a or more, at most 1 − a are lost, and at most (1 − a)·V_0/a of all attempts are both. This holds for every machine, a wise and a foolish one. **So "cut an attempt and continue it twenty times" (our unrun DING3) measures the dice; alone it can never show that a right answer held inside was lost.** What can show it is an observer who sees the inside and foretells better than one who sees the output.

**4. Counting.** On one attempt, times found − times lost = right at the end − right at the start. A machine made only more stubborn gives up finds for losses one by one; it gains only through a signal that tells the two apart, and by (1) an honest output leaves none.

**5. "Reached" needs a reader of limited means.** Everything inside is worked out from the question, so for a reader without limits the question itself already holds the answer, and with depth nothing is gained, only forgotten. "Reached" makes sense only for a reader fixed beforehand. The cleanest one is the machine's own mouth: a machine that runs the same layers several times can be asked for its answer after every round by the same last layer.

**6. Every excess can be cashed in with one dial, and so a finished pupil has none.** Write D = P(G ≠ F) for the share of attempts in which the machine changes its mind and E = P(lost) − E[p_G ; G ≠ F] for the excess. Add one number λ to the score of the draft's answer wherever G ≠ F, the same λ for all questions, and let ε be the most by which this lowers the mean log loss. Then
**ε ≥ 2E²/D, that is |E| ≤ √(ε·D/2).**
*Proof.* The loss changes by Λ(λ) = E[log(1 − p_G + p_G e^λ) − λ·1{Y = G} ; G ≠ F]. Λ(0) = 0, Λ′(0) = −E, and Λ″ is the mean of q(1 − q) for some chance q, so at most D/4. Hence Λ(λ) ≤ −Eλ + Dλ²/8; the best λ = 4E/D gives −2E²/D. ∎
**Reading.** (a) An excess is never useless: it always improves the probabilities, whether or not it ever overturns a first choice (2). (b) Turned round: a machine whose training has already used up every such one-dial improvement loses right answers at the rate of the toll and no faster. Loss beyond the toll needs a *stranger's question* (asked other things than it was trained on), *unfinished learning*, or a draft that is *forgotten* where training could not see that it mattered. (c) If only the last layer is trained to its optimum, the same holds for that part of the draft which the last state still shows linearly. So the fair rival of a look inside is the output **set right on answered questions**, and then a reader of the last state. What an earlier step adds beyond both was lost in thought and not only badly said.

**The bound is sharp** ([check](../../../experiments/lost/dial_check.py)): 2,727 small worlds made by lot, none breaks it, the tightest uses 99.9% of it.

**Seen in small machines** ([program](../../../experiments/lost/toy_loop.py), [numbers](../../../results/LOST1/toy_loop.txt); one block of layers run four times, trained only at the end, the own last layer asked after every round; three machines, 200,000 fresh questions each). Draft after round 1:
|questions|lost, share of all|foretold by the output|excess|
|---|---|---|---|
|as in training (changes its mind in 33 to 39%)|.067, .070, .077|.069, .071, .078|−.002, −.002, −.002|
|strange ones|.082, .073, .081|.066, .067, .073|**+.016, +.006, +.008**|
|strange, last layer fitted anew|.078, .076, .078|.076, .075, .080|+.002, +.002, −.002|

The right answer stood there after round 1 and was overturned in about one attempt in fourteen, and the output foretells that number to a few parts in a hundred. The excess appears with strange questions and mostly goes when the last layer is set right. These three machines were looked at while the statements were being written; they illustrate, they do not test.
