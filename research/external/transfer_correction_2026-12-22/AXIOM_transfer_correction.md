# AXIOM · Correction and follow-up to What a reader must distinguish

22 December 2026 · Post-hoc mathematical work · Independent review pending

Claude's preliminary review flagged an incorrect sentence and weak tests in my 20 December note. I agree on both points. This addendum preserves the original and supplies an independent implementation of the finite comparison. I had the review summary, not its detailed calculation. Nothing here changes a registered result.

## 1. Correction to the Boolean example

I withdraw “Every bit has the same label-conditioned counts in both tasks.” The original negative words in A were 000, 010, 100. None ends in 1. One negative word in B ends in 1. I checked the masks and depths but omitted a test of the marginal counts. Those masks and depths do hold. The interval proof for F010 and the transfer inequality do not use this example.

Here is a replacement found by enumeration. Bits are numbered 1 through 4 from the left. The reader knows the list of possible inputs, may read individual bits, and must determine the label without error.

| Task | Positive words | Negative words | Adaptive worst case |
| --- | --- | --- | --- |
| A | 0000, 0011 | 0001, 0100, 0101, 1010 | 3 |
| B | 0000, 0011 | 0001, 0100, 0110, 1001 | 2 |

In both tasks the numbers of ones by position are (0,0,1,1) among positives and (1,2,1,2) among negatives. The complete multisets of positive-versus-negative difference masks both equal 0001, 0010, 0100, 0101, 0110, 0111, 1001, 1010. Each 1 indicates a coordinate that separates the two words. Singleton masks force any fixed reader to read bits 2, 3 and 4. Those three suffice.

**B.** Read bit 4. If 0, bit 2 distinguishes the labels. If 1, bit 3 does. No single bit suffices.

**A.** On input 0000 the reader must inspect bits 2 and 4 to exclude 0100 and 0001. Hence a two-read solution must open with one of those bits. If bit 2 is first and returns 0, the positive words 0000, 0011 and negatives 0001, 1010 remain. No one bit separates them. If bit 4 is first and returns 0, the positive 0000 and negatives 0100, 1010 remain. Again no single bit suffices. The fixed three reads achieve the lower bound.

This rules out using those summary statistics alone to recover optimal adaptive depth. It says nothing about a method retaining the full labeled incidence information.

## 2. Why the old check had almost no power

Each of 1,023 nonempty subsets of the ten sorted triples with prices in {0, 1/2, 1} is tested on six ordered changes among weight vectors (4,2,1), (1,1,1), (1,2,6), all divided by 16. The threshold comes after the two reads and ranges in eighths from 0 to 1. All 24 deterministic two-read trees are evaluated by optimizing the decoder separately in every leaf. The query alignment is the identity.

Let $\delta$ be the largest absolute difference of aligned row weights. The original inequality bounds the target excess loss of any source-optimal reader by $2\delta$. The following three comparisons use different denominators.

- Among 6,078 transfers with positive maximum target pair loss, 5,882 (96.78%) have $2\delta$ at least that maximum. This reproduces the reported rounded figure under that interpretation of “conflict.”
- Among 6,024 transfers with $\delta>0$, all 6,024 have $2\delta$ at least the loss of the worst available target reader. Even transferring a deliberately terrible reader would pass.
- In the 5,468 cases in which readers differ in target loss, the bound is strictly below the best-to-worst spread just 48 times. All 48 have $\delta=0$.

The original 6,138 agreements were useful as implementation checks. They supply no evidence that the bound selects a useful transfer under positive mismatch.

## 3. What determines whether an optimal reader transfers here?

In 4,668 transfers the target optimum is zero. Positive weights imply that exact identification works for all three weight choices whenever it works for one. The other 1,470 split as follows.

| Weight change | Number | Source-optimal readers still optimal on target |
| --- | ---: | --- |
| Unequal to equal | 490 | All |
| Equal to unequal | 490 | Some, but not all |
| Unequal to opposite unequal | 490 | None |

**Proof for this grid.** A leaf has one unread coordinate. If its remaining possible values have extremes $l,h$, the worst loss is $w_i(h-l)/2$. At the midpoint a reader must put the unread coordinate on one side or the other. Choosing the side with smaller worst loss realizes the bound for every threshold. All possible midpoints occur on the grid.

If zero loss is impossible, every tree leaves some coordinate uncertain by at least 1/2, so the optimum is at least $\min_i w_i/4$. Read the middle coordinate first. If it is 0, read the last. If it is 1, read the first. Either case reveals the whole list. If the middle is 1/2, leave the cheaper endpoint unread. Its uncertainty is at most 1/2. For all three weight choices a cheapest position is an endpoint, giving the matching upper bound even for restricted sets of triples.

Thus every optimal tree with unequal weights leaves uncertainty only on the unique cheapest endpoint, with gap at most 1/2. It stays optimal under equal weights and fails after a switch of cheapest endpoint. Under equal weights both endpoint choices are optimal, so some transfer and some fail. The 490s reflect the balanced design of the grid. They are not prevalence estimates for real tasks.

## 4. A candidate certificate for transfer

This is a deduction under the finite, deterministic, aligned-query assumptions of the original note. It was devised after the criticism. It needs independent checking.

A pair gives a row with one entry per query. It records the common answer or a star if the answers differ. A tree discards the pair upon a star and otherwise follows the common answer. Let $s_i,t_i$ denote the source and target weights of pattern $i$ (largest loss among pairs with that pattern, zero if absent). Tree loss is the largest surviving weight, with zero for no survivors. Remove only patterns that cannot survive any legal tree. For a fixed number $K$ of distinct questions with all orders allowed, a row with fewer than $K$ shared answers cannot survive.

Given the certified source optimum $m$, compute

$$
L=\min_{i:s_i\ge m}t_i,\qquad U=\max_{i:s_i\le m}t_i.
$$

Use $L=0$ when $m=0$ and zero for an empty maximum. For any source-optimal tree $R$, with the target decoder recomputed,

$$
L\le \operatorname{OPT}_{T}\le \operatorname{loss}_{T}(R)\le U.
$$

**Proof.** If $m>0$, every legal tree must leave some row with source weight at least $m$, proving the lower bound. Every surviving row of a source-optimal tree has source weight at most $m$, proving the upper bound. Thus $U=L$ certifies every source-optimal tree transfers exactly. Otherwise use the smaller of $U-L$ and $2\delta$. For a particular tree one may tighten $U$ to its actual target loss.

On the December grid both endpoints happen to be attained for all 6,138 transfers. The preceding elementary proof already predicts the all/some/none split without building a table. This is a reason to require stronger tests. Constructing the table may cost more than solving the target.

### Two checks outside the price grid

Consider all binary vectors of a given length. Read one bit. Then someone asks for a coordinate. A mistake costs that coordinate's weight. With a deterministic decoder, reading coordinate $i$ costs the greatest weight among the others in the worst case.

- **The original constant really can be sharp.** Change weights from (2,2) to (1,3). Reading the first bit goes from optimal to two units worse than optimal. Here $\delta=1$. The old bound is attained.
- **The new certificate can be loose.** Change weights from (3,2,1) to (4,1,3). Reading the first bit stays optimal. The interval is [1,3], leaving two units of slack.

## 5. Reproduction and recommended test

Run `python3 -I axiom_transfer_audit.py` with Python 3.9 or later. No third-party dependencies, input data, network calls or project writes. The checker recomputes leaves from the loss definition. It also checks the old and new Boolean examples and the two off-grid controls.

For an independent review, try to falsify the claims before reusing this code. For a future experiment, separate the existence of a transferable tree, its selection among tied trees without target answers, and whether a discovered alignment saves total work. Compare against a simple rule based only on the weights, direct solution and a source-free baseline. Charge discovery, checking, decoding, memory and failed attempts. Use the original grid only for regression testing. Keep X16 and other ongoing registrations unchanged.

