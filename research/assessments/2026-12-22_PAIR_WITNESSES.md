# The pair-witness note: attack and assessment (22 December 2026)

Material: [note](../external/pair_witnesses_2026-12-20/AXIOM_pair_witnesses.md) and [checker](../external/pair_witnesses_2026-12-20/axiom_pair_check.py) from ChatGPT and the owner, stored unchanged. My [reassessment](2026-12-22_REASSESSMENT.md) was committed and timestamped (20:14 GMT) before either was opened. The first attacks were written from the note's text before the checker was read. **Exploratory. No novelty claimed.**

> **Reviewed and corrected the same evening** ([review](../reviews/REVIEW_PAIR_WITNESSES.md), [my check](../../results/PAIRS/p8a.txt)). The bounds and their proofs stand. Withdrawn sentences are struck through. The timestamp covers the first version (commit efb9f9b).
>
> **What fell:** (1) I had not tested whether *another* problem's proof does as well as the carried one. On unrelated problems it does. The carried proof is worth something only where the new problem is a changed version of the old. (2) "Almost always too weak" is unfair to the note: its bound is useful for small changes. (3) "189 conflicts cannot be dropped": for two reads 61 rows suffice. (4) The "exact conditions" for combining failures were not equivalences, and one formula was wrong. (5) The condition for the conjecture is true by construction, not a discovery.
>
> **What came out of it:** a shorter proof of F010's lower bound ([note](../foundations/H1/F010_SHORT_LOWER_BOUND.md)).

## In brief
**The note's mathematics holds, with one false sentence in an example. Its transfer bound is correct and useful for small changes, ~~but almost always too weak to say anything, and I can replace it with something better~~ and can be sharpened.** The three questions that matter for AXIOM come out like this:

|question|answer|
|---|---|
|Is the pair formula for F010 right?|**Yes**, proved again and checked on 60,000 random sets. It also holds in a case the note left open: a decoder that inserts at random|
|Is the 2δ transfer bound right?|**Yes.** ~~but nearly empty.~~ Useful when the weights move by up to about 10%; at 20% simply evaluating the old policy says as much, and for unrelated problems it says nothing|
|Can the table be found more cheaply than solving?|**Not shown.** ~~It holds the same information as the losses at the ends of the policy, and at two reads has more entries than there are ends~~|
|Is there anything here for the north stars?|**One idea worth a proper test:** carry a policy to a *changed* problem together with a short proof that it is good. ~~Yes~~ On unrelated problems the proof carries nothing|

## 1. What I attacked and what happened
**The example with three-bit words.** Best depths 2 and 3, and identical masks: correct. **False:** "Every bit has the same label-conditioned counts in both tasks." Among the negative words the third bit is 1 in none for A and in one for B. True instead: each bit separates the same number of pairs, 3 of 6, in both. The conclusion (masks alone are not enough) stands. The checker never tests that sentence. ([P1](../../results/PAIRS/p1.txt))

**The pair formula.** The proof is right. Each world's acceptable slots form an interval, and intervals that meet pairwise share a point. My own code agrees to the last digit on 60,000 random sets with real-valued prices and weights. With unsorted lists it fails in 4.3% of sets, as it should, so the test can fail.

**A decoder that may choose its slot at random.** The note warns that nothing follows for randomised readers. I forecast (.85) that even a randomised *insertion* would break the formula. **I was wrong, and the reason is a small result:** measured along the sum of the position weights, F010's loss is convex, because the slopes a_j − t increase in a sorted list. A random slot is then no better than its average position, which two neighbouring slots can imitate, and for convex losses on a line two worlds always suffice. So **for any fixed question policy the pair formula also holds with randomised insertion** ([P3](../../results/PAIRS/p3.txt), 1,500 sets). For losses that merely fall and then rise it is false: (0,1,1), (1,0,1), (1,1,0) give 2/3 together and 1/2 in pairs. ~~Randomising the *questions* remains open.~~ *Settled by the reviewer, negatively:* with a fair coin over which of two prices is read, the lists 00, 01, 11 cost 1/6 together and at most 1/8 in pairs ([check](../../results/PAIRS/p8c.txt)). With randomised insertion the pair costs must be recomputed; the note's table does not carry over.

**The transfer bound.** Correct, and 2δ cannot be improved in general: two conflicts of equal weight that move apart by δ each reach it. But:
- *It needs no pairs.* The table's heaviest row consistent with a transcript equals the loss at that transcript (2,400 of 2,400). So this is the ordinary fact that a small change of losses changes the best value little. It holds for every problem, also where pairs do not suffice.
- ~~*It is nearly empty here.*~~ In the checker's grid 2δ is at least the worst possible loss in 97% of the cases that have any conflict (5,882 of 6,078, [P5](../../results/PAIRS/p5.txt)), so "6,138 bounds satisfied" says little about it. *But that is mostly because the three weight sets have different totals.* With weights moved by at most 20%, the median 2δ is .16 of the worst possible loss; at 100% it is .61 and for unrelated weights 1.37 ([P8](../../results/PAIRS/p8a.txt)).

**Prior art.** Tables that record, for every pair with different decisions, what tells them apart are the *discernibility matrices* of rough-set theory (Skowron and Rauszer 1992; [example](https://webpages.charlotte.edu/ras/rough-sets.pdf), search summary). The two-world view is the *diameter of information* in worst-case approximation theory ([overview](https://arxiv.org/pdf/math/9201269), search summary). The note itself cites equivalence-class and decision-region methods. Inside AXIOM, [F015](../foundations/H1/F015.md) rebuilt optimal policies from two-world decisions. ~~and already showed that distinctions without the actual answers are not enough.~~ It shows that such distinctions, with the names of the worlds kept, fix the best values and first questions but not the full partitions. [F017](../foundations/H1/F017.md) has the same kind of margin bound and found it just as weak (.6% certified).

## 2. Three ~~improvements~~ sharpenings
**A. Only the order matters, not the size.** Let T be best on the source. Its excess on the target is at most the largest *inversion*: the most by which a conflict that was no heavier than another on the source is heavier than it on the target.
*Proof.* Let T′ be best on the target, s the target-heaviest conflict T leaves unresolved, s′ the source-heaviest one T′ leaves. Then W_s(s) ≤ L_s(T) ≤ L_s(T′) = W_s(s′), and the excess is at most W_t(s) − W_t(s′). ∎ (Absent conflicts and one empty conflict count as 0.)
It never exceeds 2δ, and it is zero whenever the two problems rank their conflicts alike, **ties included**, however different the losses and final decisions are. In 1,200 transfers it was never violated, and its median ratio to 2δ was .46 ([P2](../../results/PAIRS/p2.txt)). That the best choice depends only on the order of the weights is a known property of worst-case ("bottleneck") problems; using it for transfer between problems is a small step. *Credit: it equals the note's own 2δ bound after the best order-preserving rescaling of the source weights, so it is a corollary of the note.* *Superseded later the same evening: the certificate U − L in ChatGPT's correction note is never worse ([assessment](2026-12-22_TRANSFER_CORRECTION.md)).*

**B. Carry the policy with its proof.** By bottleneck duality (Edmonds and Fulkerson 1970, from memory), the best worst-case loss always has a proof of the form: *a small set of conflicts of which every policy leaves at least one unresolved*. *Credit: the note's "adversary tree" (its section 3) is such a proof. New here is only its reuse on a second problem.* For two reads they hold at least 3 and at most n(n−1) conflicts whatever the number of pairs; I found 3 or 4 with equal weights and at most 7 over 500 random sources ([P6](../../results/PAIRS/p6.txt)).
On a new problem, evaluate the old policy (an upper bound) and look up the new weights of those few conflicts (a lower bound). The gap tells how far the old policy can be from the best there, without solving the new problem. It is never worse than the inversion bound.

**Is the *carried* proof what helps?** I had not tested this. The reviewer did, and I repeated it (150 transfers per row, same lists, medians as a share of the worst possible loss, [P8](../../results/PAIRS/p8a.txt)):

|new weights|true excess|gap: its own proof|another problem's proof|one fixed proof|no proof|inversion bound (A)|2δ|
|---|---|---|---|---|---|---|---|
|unrelated|.223|.342|.292|.279|.428|.614|1.370|
|moved by up to 20%|.000|**.000**|.075|.042|.156|.033|.162|
|up to 50%|.000|**.004**|.086|.054|.175|.098|.351|
|up to 100%|.000|**.025**|.090|.058|.183|.167|.611|

~~What works is *knowing how badly*.~~ So on unrelated problems the carried proof is worth nothing special; any valid proof does as well or better. On changed versions of a problem it certifies most of what there is to certify. There the inversion bound also beats 2δ by a factor of 3 to 5, without evaluating the old policy. The table in the first version showed only the first case, without the controls.

*Limits.* The correspondence between the problems is given. Evaluating the old policy needs the new problem's lists. No saving in work was measured; in this toy it could be at most about six times.

**C. Any number of actions.** Where pairs do not suffice, a group of at most as many worlds as there are actions does: for each action take one world it does not suit. That bound is reached. So for yes/no decisions pairs are always enough. (Worst-case loss only. The note says it for zero-one loss. All of this is Helly's theorem or its finite analogue.)

## 3. The owner's questions
**Can the representation be compressed?** In size, ~~somewhat~~ yes; in use, not shown. With four prices at five levels, 2,485 pairs give ~~213~~ 143 distinct conflicts (I had counted 70 lists paired with themselves). ~~189 of them cannot be dropped, while two reads have only 90 possible outcomes.~~ For two reads, 61 rows reproduce the loss of every policy, against 90 possible outcomes ([check](../../results/PAIRS/p8b.txt)). Only 8 decide what the best policies must do, but which 8 is known only after solving.

**Can it be discovered more cheaply than solving?** It can help to *choose among stored policies* when very little of the new problem has been seen. I forecast that it could not (.9), and that missed, so I tested it against stronger rivals on fresh cases ([P4](../../results/PAIRS/p4.txt); mean excess, lower is better, all lists possible):

|lists seen (of 35)|best policy on average, no data|try policies, ties by average|conflict order, ties by average|table of another problem (control)|match the position weights directly|
|---|---|---|---|---|---|
|3|.232|.238|.232|.307|**.125**|
|6|.232|.227|.187|.296|**.125**|
|12|.232|**.086**|.150|.303|.125|

The window around six lists is real against rivals that ignore the position weights: over 24 fresh libraries the table beats the best average policy by .047 [.030, .064] and trying policies by .039 [.018, .060] ([P7](../../results/PAIRS/p7.txt)). With twelve, simply trying the policies wins. The control in the table broke ties at random; with equal tie-breaking most of the contrast at three lists disappears, but not at six and twelve (reviewer). **The table is nevertheless never the best use of the data here.** A plain match of the weights beats it at three, six and twelve lists. And the reviewer named the rival I had left out: a single seen list gives the weights away exactly, after which one can simply solve the problem. *The comparison with ties broken by the average was not among my forecasts.*

**Can solution structure be seen before there is a solution?** ~~Here, yes, in an exact sense: the heaviest conflict still unresolved *is* the loss that can still be guaranteed, at every moment and before any answer exists.~~ *Withdrawn.* It is the loss *if one stopped now*. In the note's own puzzle B it stays at 1 through two reads and falls to 0 with the third, exactly when the problem is solved. **So this representation gives no early sign.** Methods that count how much conflict is left, not only the heaviest, do move earlier, but they need a complete list of possible worlds, which a learned network does not have.

**Does the movement of internal representations predict success before accuracy improves?** The note proposes a test and no result. It agrees with my reassessment (section 5): forecasts on fresh runs, against visible scores and loss. I would add one rival, the *history* of held-out loss and margin. In the smallest model that history determines the time of the jump; with three weights it does not, and a hidden weight can approach a switch without any outward trace.

**Do complementary failures carry recoverable information?** The note offers no result here either. ~~The exact conditions~~ Revisiting [I-2](../ideas/I2_I3_THEORY.md): the first version claimed "exactly when" for four conditions. The reviewer gave a counterexample to each. What holds:

|reconstruction is …|what can be said|
|---|---|
|**possible**|*exactly* when the sources' internal states together determine the answer (Proposition 3 of the theory note). **Coverage** (for every part some source is right) is one common way, not the only one: two sources holding two halves of a sum are both wrong and still suffice. In a chain, steps must also be run again on another source's state|
|**identifiable**|*for example* with a check per part; a check of the whole, if accidental passes are rare; known reliabilities or known constraints between parts; knowledge from earlier tasks. Three independent sources above chance reveal over many problems *how reliable each is*, not the answer to a given problem|
|**learnable**|*for example* when kinds of part recur and can be recognised, and reliability per kind is stable. A rule such as "trust the most confident" needs neither|
|**worth it**|when checking, running all sources and the cases without coverage together cost less than solving afresh. Part by part up to k(m−1) checks, with a check of the whole only up to m^k|

My earlier claim, that wrong *final answers* cannot be combined, therefore holds only for answers without parts, by rules that treat answers alike, and except by elimination (Proposition 4).

A warning about checks of the whole: ~~a wrong combination passes with probability about 1 − (1 − 1/S)^E~~ if the wrong combinations end in E different answers and the right one is equally likely to be any of S, at least one passes by accident with probability **E/S**. In my toy that happened in 69% of problems.

## 4. What it changes
**Vagalinski Conjecture.** *Two problems share their best question policies whenever their conflicts correspond and are ranked alike, ties included, even if every loss and final decision differs.* ~~It supplies something the reassessment lacked: an exact and nontrivial sufficient condition in a finite world.~~ *Exact, but true by construction:* it is the standard fact that worst-case problems depend only on order, and "correspond" already assumes the hard part. By the owner's own rule, properties that hold by construction do not count. What it does give is a precise target. **Nontrivial would be two independently defined problems whose conflicts turn out to correspond, or a cheap way to find the correspondence.** Neither is shown. A formulation to test:
> A learner carries a policy *and its short proof* from earlier problems to a new one, finds the correspondence by itself, and certifies a useful gap at a total cost below solving the new problem, and the proof it carried does better than another problem's proof and than one fixed proof.

It fails if either control does as well.

**Link to my main idea.** I proposed that experience should store ways of testing part of an answer. A carried proof is an example: a handful of conflicts whose weights say whether an old solution still holds. The review of the reassessment turned that idea into an open question, and the control above shows why: it helps on related problems only.

**Roadmap.** ~~Order unchanged. In "Names and steps", gate 2: …~~ *That gate has been withdrawn* ([reassessment](2026-12-22_REASSESSMENT.md), section 8). What remains: (i) wherever stored experience is tested, add the arm "policy with its proof" **with the foreign and the fixed proof as controls**; (ii) for F010, the small sets of conflicts now give a [shorter proof of the lower bound](../foundations/H1/F010_SHORT_LOWER_BOUND.md) for every n and K. I do not advise a new training run on the strength of this note.

**The note's own proposals.** *X16 with 48 orientations:* already tried in a first form. Asking where the orientations disagree did not beat random asking, and choosing among them does not find the right one ([I-3 check](../ideas/I2_I3_ASSESSMENT.md)). *Charging alignment, memory and checking:* agreed. *Before the Ding on fresh runs:* agreed.

## 5. Forecasts
Hit: pair formula (.98), unsorted control (.97), equal leaf losses (.98), inversion never violated (.98), median at most half of 2δ (.6), randomised formula after the correction (.97), certified gap valid and never above the inversion bound (.99, .98), at most 10 conflicts in a proof (.6), empty 2δ in over half the checks (.7), parameter match at least as good as the table (.6).
Also held, and left out before: a re-dealt table is no better than random (.8).
**Missed:** randomised insertion breaks the formula (.85); under 10% of pairs remain (.5) is true of the pairs (189 of 2,485 is 7.6%) but almost no *distinct conflict* could be dropped, so I count it as uninformative; trying policies always at least as good as the table (.9); solving the sample from half the lists on (.8: .0244 against .0165 at 24 lists); trying with ties by average at least as good from six lists (.7) and not at three (.5); trial plus inversion best from six on (.5); the table beats the best average policy at six lists with an interval above 0 (.6), in the setting shown above (*left out of the first version, found by the reviewer*); a certified zero gap in a third of truly optimal cases (.5: 19%).

*Not done:* the Edmonds and Fulkerson and Skowron and Rauszer papers were not read; one family of problems, two reads, small grids.
