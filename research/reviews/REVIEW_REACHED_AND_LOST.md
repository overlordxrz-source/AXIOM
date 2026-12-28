# Review of [REACHED_AND_LOST](../foundations/DING/REACHED_AND_LOST.md) (independent, 28 December 2026)
**Verdict: established with caveats.** The formulas in 1, 2, 3 and 6 are proved. Several sentences built on them are false as worded, above all 6(b), 6(c) and "only the excess". Scripts: `scratch/review_yardstick/` (not committed).

## Statement by statement
**1. Formulas PASS, closing sentences FAIL.** Conditioning on (p, G) is right; ties are harmless if F is a fixed function of p. But:
- *"Happens in every imperfect machine that changes its mind"*: no. Honest p = (½, ½, 0), draft always answer 3: always changes, never loses.
- *"Only the excess speaks of knowledge the output does not have"*: wrong both ways. (i) Zero excess can hide knowledge: half the questions p = (.5, .4, .1), truth (.3, .6, .1); half p = (.6, .4, 0), truth (.8, .2, 0); draft always answer 2. Excess 0, yet switching in the first half gains .15. (ii) Excess without knowledge: p = (.8, .1, .1), truth (.6, .3, .1), draft = the output's own second choice. Excess +.2, and the draft adds nothing to p.

**2. PASS.** Only for right first choices and rules that see p and G. Simulated: gain foretold .0199, seen .0202.

**3. PASS for the true V_t**, finitely many steps and random truth included. **It fails for V_t estimated from twenty continuations**, the use it is written for. Fair random walk, a = .9: with true V 6.7% are lost (bound 10%); with 20 continuations 17.8%, and "both" 10.2% (bound 5.6%). Estimation noise would look like an excess.

**4. PARTIAL.** The count is right for several changes of mind only if found and lost are counted from step to step; "Words" defines them against the final answer. *"Gains only through a signal that tells the two apart"* needs honesty: if drafts are always right and ends always wrong, stubbornness gains everything without one. *"An honest output leaves none"* holds only for signals made of p and G; an inner state may still hold one.

**5. PARTIAL.** Sound as a definition. The question holds all that the inside holds *about* the answer, not "the answer" (the toy's truth is drawn by lot). "Only forgotten" should be "at most forgotten".

**6. Theorem PASS.** D and the curvature ¼ are used correctly, and the sign does not matter (λ takes the sign of E). It needs D > 0 and p_Y > 0. Second proof: Hoeffding's lemma. Sharp only near ties (p_G ≈ ½).
- **(a) PASS**, for a known λ.
- **(b) PARTIAL.** With ε = 0 it is true by definition, for that draft, that population and log loss. It does not bring back the rest of 1: p = (.5, .4, .1), truth (.2, .4, .4), draft 2 has excess 0, yet lost .4 > found .2. Its list of causes is incomplete:
  - *Learned by heart.* The author's machine trained on 2,000 fixed questions: excess about −.001 on those, **+.125, +.114, +.117** on fresh questions of the same kind; about ten times the "strange" effect.
  - *Too simple a machine*, see (c).
- **(c) FAIL as worded.** Last state h ∈ {−1, 0, 1, 2}, equally likely, P(Y=1) = .05, .60, .35, .95, last layer at its exact optimum, draft = [h > 1.5], a linear read-out: excess **+.070**. Nothing strange, unfinished or forgotten. What vanishes is only the part of the *mark* 1{G = y, G ≠ F} that is linear in h.

## Recomputed and replayed
- Own exact optimum by root finding, 20,000 worlds, 9,168 with negative excess: none breaks 2E²/D, tightest 99.9995%; the false bound 3E²/D breaks in 55%.
- Planted excess +.0171, −.0168, +.0686: found +.0166, −.0166, +.0687 (s.e. .0003).
- `dial_check.py`: 2,727 / 0 / .99924, as stored in the note. `toy_loop.py` (one thread): byte-identical. The table copies it correctly.

## Small machines
- On 2,000,000 fresh ordinary questions the excess is −.0011, −.0020, −.0013 (±.0003): small, but not zero.
- **The strange-question excess is largely overconfidence.** One temperature, fitted on other questions and blind to the draft, takes it from +.0170, +.0063, +.0086 to +.0086, −.0012, −.0001: gone in two machines, halved in one.
- The note shows round 1 only; in machine 1 the excess is gone by round 3 (−.0004).

## Credit
Paper opened; constant right: Theorem B.4, appendix B, lowers the loss by β²/(2λ), λ = ¼ for cross-entropy, so 2β². It is for yes/no labels; the note's case reduces to it exactly (event Y = G). The paper credits the theorem to arXiv 2305.18764, which the note cites for something else: name that first (I did not open it).

## Wording to change
|now|proposed|
|---|---|
|"Only the excess ... speaks of knowledge the output does not have"|"An excess shows the output misjudges the draft's answer; overconfidence alone does this. Zero excess does not show honesty."|
|"loses right answers at the rate of the toll and no faster"|"has, on the questions it was trained on and for this draft, no excess on average"|
|"Loss beyond the toll needs ..."|add "learned by heart, too simple a machine, or another training aim"|
|"was lost in thought and not only badly said"|"was not available to that reader of the last state"|
|DING3 sentence|add "the bound is for true chances, not for estimates from 20 continuations"|

**Before use as a yardstick:** compare with a recalibrated output, never the raw one.
