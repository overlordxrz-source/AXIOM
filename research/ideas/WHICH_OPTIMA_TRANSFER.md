# When several strategies are equally good now: which will be good later? (22 December 2026)

**Written before opening ChatGPT's second package (zip in Downloads, name and size only seen).** The owner's message had told me that it contains a corrected example, a "sharper conditional transfer certificate" and a three-way split (every optimal strategy transfers, some, none). So the topic is not independent, but the derivations are. Not reviewed. Prior art: [pair-witness assessment](../assessments/2026-12-22_PAIR_WITNESSES.md), section 2.

## 1. The three-way split, exactly
Policies T; each leaves a set S(T) of conflicts unresolved; loss L(T) = heaviest of them; best value V; O = set of best policies. Source s, target t, same policies, same S(T). Call H_s the conflicts heavier than V_s on the source, H_t those heavier than V_t on the target. Then T is best on s exactly when S(T) avoids H_s, and the same for t.

|case|exact condition|short proof of it|
|---|---|---|
|**some** (at least one) transfers|one policy avoids H_s ∪ H_t|that policy|
|**none** transfers|every policy leaves a member of H_s ∪ H_t|a small set B ⊆ H_s ∪ H_t that every policy hits (the carried proof, now with conflicts from both problems)|
|**every** one transfers|every policy that hits H_t also hits H_s|for each h in H_t: no policy leaves h and avoids H_s|

**The split is not an invariant.** It is the only way two sets can relate, one inside the other, overlapping, or apart, so it occurs in any pair of problems whatever. It depends on the direction (s to t or t to s), on the budget, on which policies are allowed, and it changes under arbitrarily small changes wherever there are ties. The informative numbers are graded: the least and the greatest excess on the target over the source's best policies, m and M. "Every" is M = 0, "none" is m > 0.

**Reconciling "useful for small changes" with "uninformative on the old grid".** Both can be true: 2δ is informative only if 2δ is below the loss of the old policy itself. On a grid whose weight sets have different totals, δ is at least that difference of totals, so 2δ is large even if the *proportions* hardly differ. Prediction: on that grid the positive-mismatch cases have no small δ at all, so the grid could not show the regime where the bound works. After one common factor per pair the bound becomes informative in some of them.

## 2. Can future usefulness differ predictably among equal strategies?
**Not in general.** If the future problems are distributed symmetrically, so that some symmetry of the world maps any best policy to any other and leaves that distribution unchanged, all best policies have the same expected future loss, and no rule beats a random pick. *(Immediate: relabel.)* So any predictability needs an asymmetry, and there are two sources of it:
1. **Slack, visible in the present problem.** Two policies with the same heaviest unresolved conflict can differ in what else they leave. If the future is a change of the present, a policy that leaves few and light other conflicts has more room. Rule: among the best, choose the one whose *second*, third, … conflicts are lightest.
2. **Track record, visible only with experience.** If future problems come from a stable world, how a policy did on earlier problems predicts how it will do later, even when the present problem cannot tell them apart.

The first needs no memory. **So memory earns its place only by what the track record adds to slack.** That is the test for "learn what is worth keeping", and slack is the control that a careless experiment would leave out.

**Keeping several.** With room for m strategies the best set is not the m best ones but m that cover for each other. Known (algorithm portfolios; greedy choice for coverage has a guarantee).

## 3. Check planned (toy, seconds; F010-like problems, four prices, four levels, two reads)
Among the source's best policies (exact ties), choose one by: random; slack; average loss on the source; track record over e earlier problems; track record with ties by slack; the best possible choice. Futures: (a) source weights moved by up to 50%; (b) fresh problems from a *skewed* world (its position weights have a stable tendency); (c) fresh problems from a world symmetric under what can be made symmetric; (d) the world's tendency reverses after the experience.
**Forecasts.** Slack beats random in (a) by at least a quarter of the gap to the best possible choice (.75). In (b) track record beats slack from e = 10 on (.7). In (c), with the track record taken from *shuffled* policies, no gain (.9). In (d) track record is worse than slack (.75). With room for 3 policies, a covering set beats the 3 individually best on new problems (.8). Stop: if slack does as well as track record in (b), this world gives no reason to keep a memory, and I will say so.

---
## Added after the tests (22 December, evening; the stamped bytes are the file in commit 1f3d269)
Conditions hold in 6,138 of 6,138 cases; the split flips under changes of one part in a million and is not symmetric in direction. All five retention forecasts hit. What I had not foreseen, as corrected after review on 23 December: for fresh problems from a stable world the best record across problems beats the present winners from about three earlier problems on, and it is simply the strategy fitted to the world's average weights; for variants of the present problem it is about equal to the winner with most slack. Results, limits and scoring: [assessment](../assessments/2026-12-22_TRANSFER_CORRECTION.md).
