# The pair-witness note: attack and assessment (22 December 2026)

Material: [note](../external/pair_witnesses_2026-12-20/AXIOM_pair_witnesses.md) and [checker](../external/pair_witnesses_2026-12-20/axiom_pair_check.py) from ChatGPT and the owner, stored unchanged. My [reassessment](2026-12-22_REASSESSMENT.md) was committed and timestamped (20:14 GMT) before either was opened. The first attacks were written from the note's text before the checker was read. **Exploratory. Not independently reviewed. No novelty claimed.**

## In brief
**The note's mathematics holds, with one false sentence in an example. Its transfer bound is correct but almost always too weak to say anything, and I can replace it with something better.** The three questions that matter for AXIOM come out like this:

|question|answer|
|---|---|
|Is the pair formula for F010 right?|**Yes**, proved again and checked on 60,000 random sets. It also holds in a case the note left open: a decoder that inserts at random|
|Is the 2δ transfer bound right?|**Yes, but nearly empty.** In 97% of the note's own checks that have any conflict it could not have failed|
|Can the table be found more cheaply than solving?|**Not as a general shortcut.** It holds the same information as the losses at the ends of the policy, and at two reads has more entries than there are ends|
|Is there anything here for the north stars?|**Yes, one idea I would keep:** carry a policy to a new problem *together with a short proof that it is good*|

## 1. What I attacked and what happened
**The example with three-bit words.** Best depths 2 and 3, and identical masks: correct. **False:** "Every bit has the same label-conditioned counts in both tasks." Among the negative words the third bit is 1 in none for A and in one for B. True instead: each bit separates the same number of pairs, 3 of 6, in both. The conclusion (masks alone are not enough) stands. The checker never tests that sentence. ([P1](../../results/PAIRS/p1.txt))

**The pair formula.** The proof is right. Each world's acceptable slots form an interval, and intervals that meet pairwise share a point. My own code agrees to the last digit on 60,000 random sets with real-valued prices and weights. With unsorted lists it fails in 4.3% of sets, as it should, so the test can fail.

**A decoder that may choose its slot at random.** The note warns that nothing follows for randomised readers. I forecast (.85) that even a randomised *insertion* would break the formula. **I was wrong, and the reason is a small result:** measured along the sum of the position weights, F010's loss is convex, because the slopes a_j − t increase in a sorted list. A random slot is then no better than its average position, which two neighbouring slots can imitate, and for convex losses on a line two worlds always suffice. So **for any fixed question policy the pair formula also holds with randomised insertion** ([P3](../../results/PAIRS/p3.txt), 1,500 sets). For losses that merely fall and then rise it is false: (0,1,1), (1,0,1), (1,1,0) give 2/3 together and 1/2 in pairs. Randomising the *questions* remains open.

**The transfer bound.** Correct, and 2δ cannot be improved in general: two conflicts of equal weight that move apart by δ each reach it. But:
- *It needs no pairs.* The table's heaviest row consistent with a transcript equals the loss at that transcript (2,400 of 2,400). So this is the ordinary fact that a small change of losses changes the best value little. It holds for every problem, also where pairs do not suffice.
- *It is nearly empty here.* In the checker's grid 2δ is at least the worst possible loss in 97% of the cases that have any conflict (5,882 of 6,078) ([P5](../../results/PAIRS/p5.txt)). "6,138 bounds satisfied" therefore says little.

**Prior art.** Tables that record, for every pair with different decisions, what tells them apart are the *discernibility matrices* of rough-set theory (Skowron and Rauszer 1992; [example](https://webpages.charlotte.edu/ras/rough-sets.pdf), search summary). The two-world view is the *diameter of information* in worst-case approximation theory ([overview](https://arxiv.org/pdf/math/9201269), search summary). The note itself cites equivalence-class and decision-region methods. Inside AXIOM, [F015](../foundations/H1/F015.md) rebuilt optimal policies from two-world decisions and already showed that distinctions without the actual answers are not enough. [F017](../foundations/H1/F017.md) has the same kind of margin bound and found it just as weak (.6% certified).

## 2. Three improvements
**A. Only the order matters, not the size.** Let T be best on the source. Its excess on the target is at most the largest *inversion*: the most by which a conflict that was no heavier than another on the source is heavier than it on the target.
*Proof.* Let T′ be best on the target, s the target-heaviest conflict T leaves unresolved, s′ the source-heaviest one T′ leaves. Then W_s(s) ≤ L_s(T) ≤ L_s(T′) = W_s(s′), and the excess is at most W_t(s) − W_t(s′). ∎ (Absent conflicts and one empty conflict count as 0.)
It never exceeds 2δ, and it is zero whenever the two problems rank their conflicts alike, however different the losses and answers are. In 1,200 transfers it was never violated, and its median ratio to 2δ was .46 ([P2](../../results/PAIRS/p2.txt)). That the best choice depends only on the order of the weights is a known property of worst-case ("bottleneck") problems; using it for transfer between problems is a small step.

**B. Carry the policy with its proof.** By bottleneck duality (Edmonds and Fulkerson 1970, from memory), the best worst-case loss always has a proof of the form: *a small set of conflicts of which every policy leaves at least one unresolved*. These sets are tiny: 3 or 4 conflicts for problems with 55 to 630 pairs, and at most 7 over 500 random sources ([P6](../../results/PAIRS/p6.txt)).
On a new problem, evaluate the old policy (an upper bound) and look up the new weights of those few conflicts (a lower bound). **The gap tells how far the old policy can be from the best there, without solving the new problem.** It is never worse than the inversion bound.

|as a share of the worst possible loss, median|same lists, new weights|other lists, new weights|
|---|---|---|
|true excess of the old policy|.225|.235|
|**gap certified by the carried proof**|**.306**|**.350**|
|inversion bound|.657|.723|

*Limits.* The correspondence between the problems is given. The old policy was truly best on only 6% of the new problems, and the proof confirmed that in 19% of those. The policies themselves transfer badly here; what works is *knowing how badly*. Evaluating the old policy needs the new problem's lists.

**C. Any number of actions.** Where pairs do not suffice, a group of at most as many worlds as there are actions does: for each action take one world it does not suit. That bound is reached. So for yes/no decisions pairs are always enough.

## 3. The owner's questions
**Can the representation be compressed?** In size, somewhat; in use, no. With four prices at five levels, 2,485 pairs give 213 distinct conflicts. 189 of them cannot be dropped, while two reads have only 90 possible outcomes. Only 8 decide what the best policies must do, but which 8 is known only after solving.

**Can it be discovered more cheaply than solving?** It can help to *choose among stored policies* when very little of the new problem has been seen. I forecast that it could not (.9), and that missed, so I tested it against stronger rivals on fresh cases ([P4](../../results/PAIRS/p4.txt); mean excess, lower is better, all lists possible):

|lists seen (of 35)|best policy on average, no data|try policies, ties by average|conflict order, ties by average|table of another problem (control)|match the position weights directly|
|---|---|---|---|---|---|
|3|.232|.238|.232|.307|**.125**|
|6|.232|.227|.187|.296|**.125**|
|12|.232|**.086**|.150|.303|.125|

So there is a real but narrow window. Around six lists the table helps, and the control shows that the help comes from the right table. With twelve, simply trying the policies wins. A plain match of parameters, where they can be read off, beats the table at three and six. *The comparison with ties broken by the average was not among my forecasts.*

**Can solution structure be seen before there is a solution?** Here, yes, in an exact sense: the heaviest conflict still unresolved *is* the loss that can still be guaranteed, at every moment and before any answer exists. That is a progress measure that needs no knowledge of the solution. The price is a complete list of possible worlds, which a learned network does not have.

**Does the movement of internal representations predict success before accuracy improves?** The note proposes a test and no result. It agrees with my reassessment (section 5): forecasts on fresh runs, against visible scores and loss. I would add one rival, the *history* of held-out loss and margin, since in the smallest model that history already determines the time of the jump.

**Do complementary failures carry recoverable information?** The note offers no result here either. The exact conditions, revisiting [I-2](../ideas/I2_I3_THEORY.md):

|reconstruction is …|exactly when|
|---|---|
|**possible**|the answer has parts, and for every part some source is right (coverage). For final answers without parts, Proposition 4 stands: no rule that treats answers alike can do it, except by elimination|
|**identifiable**|something breaks the tie between combinations: a check per part; *or* a check of the whole, provided wrong combinations rarely pass it by accident; *or* at least three sources that err independently and beat chance. Otherwise two different truths fit the same evidence (Proposition 5)|
|**learnable**|kinds of part recur, can be recognised, and each source's reliability per kind stays the same, so that one checked success informs later problems|
|**worth it**|the checks cost less than solving afresh: up to k·m checks part by part, up to m^k with a check of the whole only|

The second condition of *identifiable* is easy to overlook. With m^k combinations that end in E different wrong answers, and S equally likely answers, a wrong combination passes with probability about 1 − (1 − 1/S)^E. In my toy that was 69%.

## 4. What it changes
**Vagalinski Conjecture.** It supplies something the reassessment lacked: an exact and nontrivial sufficient condition in a finite world. *Two problems share their best question policies whenever their conflicts correspond and are ranked alike, even if every answer and every loss differs.* So the invariant to look for is **which confusions matter more than which**, not the answers, the path or the sizes. It is sufficient, not necessary. And it leaves the conjecture's hard half untouched: finding the correspondence cheaply. A stronger formulation to test:
> A learner can carry a policy *and its short proof* from earlier problems to a new one, find the correspondence by itself, and certify a useful gap at a cost below solving the new problem.

**Link to my main idea.** I proposed that experience should store ways of testing part of an answer. A carried proof is exactly that: a handful of questions whose answers say whether an old solution still holds.

**Roadmap.** Order unchanged. In "Names and steps", gate 2: (i) use a decision-region method as the general rule for choosing questions; (ii) add the arm *policy with its proof*; (iii) keep the re-dealt table as control. For F010: look for these small sets at general n and k as a uniform proof of the lower bound, on paper first. I do not advise a new training run on the strength of this note.

**The note's own proposals.** *X16 with 48 orientations:* already tried in a first form. Asking where the orientations disagree did not beat random asking, and choosing among them does not find the right one ([I-3 check](../ideas/I2_I3_ASSESSMENT.md)). *Charging alignment, memory and checking:* agreed. *Before the Ding on fresh runs:* agreed.

## 5. Forecasts
Hit: pair formula (.98), unsorted control (.97), equal leaf losses (.98), inversion never violated (.98), median at most half of 2δ (.6), randomised formula after the correction (.97), certified gap valid and never above the inversion bound (.99, .98), at most 10 conflicts in a proof (.6), empty 2δ in over half the checks (.7), parameter match at least as good as the table (.6).
**Missed:** randomised insertion breaks the formula (.85); under 10% of pairs remain (.5) is true of the pairs (189 of 2,485 is 7.6%) but almost no *distinct conflict* could be dropped, so I count it as uninformative; trying policies always at least as good as the table (.9); solving the sample from half the lists on (.8: .0244 against .0165 at 24 lists); trying with ties by average at least as good from six lists (.7) and not at three (.5); trial plus inversion best from six on (.5); a certified zero gap in a third of truly optimal cases (.5: 19%).

*Not done:* no independent review yet; the Edmonds and Fulkerson and Skowron and Rauszer papers were not read; one family of problems, two reads, small grids.
