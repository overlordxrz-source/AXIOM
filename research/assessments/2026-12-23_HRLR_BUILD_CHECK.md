# Was the HRLR of the founding brief ever built? An independent check
*23 December 2026. Asked for in [today's directive](../directives/2026-12-23_ACCOUNT_MIGRATION_AND_REPRESENTATION_DISCOVERY.md), phase 5. Method: I read [the brief](../directives/2026-12-14_FOUNDING_BRIEF.md) (sections 8, 9, 10, 14), then the code itself: all 25 classes of neural networks in the repository (four are archived copies), every script that uses `axiom/hrlr`, and its history. The earlier [reassessment](2026-12-22_REASSESSMENT.md) I read as well, so I am not blind to its answer. Not reviewed.*

**Answer: the earlier conclusion holds. HRLR as the brief describes it was never built, and no experiment ran its nine-step loop.** What carries the name is [163 lines](../../axiom/hrlr/models.py): an encoder, ten slots, and one transformer block that is applied once per operation, *where the operations are handed to it as symbols*. The class was last changed on 14 December, its variant with fixed length on 15 December, and it was last trained in AX25 (16 December).

## The seven modules
|module in the brief|in the HRLR code|nearest thing elsewhere in AXIOM|
|---|---|---|
|1. Input encoder|yes|–|
|2. Concept workspace with *several candidate representations at once*|ten slots, one representation. No candidates, no choice between them|D001, D002 keep every relabelling that still fits the examples until one is left; X3b and X4b try nine mechanisms briefly and keep the best (none is HRLR)|
|3. Relations between relations, between whole structures|nothing. Attention between slots is the only relation|none|
|4. Structural mapper that also rejects false analogies|nothing|a supplied procedure for matching three attributes (X12, X14); re-aiming a frozen network by new symbols (X2 to X4b); gate C (failed)|
|5. Transformation predictor with planning, branching, going back|one step per *given* operation; an optional loss that predicts the next state, which did harm (H3-E1b)|none that chooses its own operations|
|6. Decoding and independent checking|decoding yes, checking no|exact checks around solvers (X1, X6, X8, LIVE1)|
|7. Meta-optimisation (pruning, growth, reuse)|nothing|separate small networks (H2-E1, H2-E2), no positive|

## The owner's list of 22 December, against the nearest system so far
[LIVE1](../../experiments/loop3/LIVE1.md) is not HRLR and does not claim to be, but it is the first AXIOM system in which one learner collects its own experience and uses it for real, checked solutions.

|part|LIVE1|
|---|---|
|experience, persistent memory, execution, checking, later reuse|**yes** (own proofs, kept over two rounds, a real engine, the Lean kernel)|
|structural representation|no: a statement is a bag of symbols|
|discovering correspondences|no: neighbours by shared symbols|
|synthesis from several sources|no|
|correction of what is remembered|no|
|**changing the representation of the problem**|**no**|

## Where I differ from, or add to, the earlier account
1. **The staging was the brief's own.** Section 14 asks not to combine every speculative part before each is measured, and section 8 wants the self-improving module only after the static parts have been evaluated. So "never built" is a fact about where the programme stands, not proof of neglect. What did go wrong is that the parts measured in between were mostly *not the parts of the brief*: no relations of relations and no mapper with rejection ever got its own test, and the one small test of finding a representation (the D-series) was not continued.
2. **The part that would make HRLR more than known pieces is missing everywhere, not only in the HRLR code:** a system that *makes* a new description of the problem in front of it. AXIOM has mostly supplied such descriptions (E001b, X1, X17) and measured what they are worth. ~~It has never had a system find one.~~ **Withdrawn the same day, false:** in [D001](../experiment_reports/D001.md) and [D002](../experiment_reports/D002.md) (15 December) a search did find one. From 16 examples of a relabelled operation it found, in 12 of 12 cases, new coordinates in which xy + x + y became plain multiplication, inside a supplied grammar and by trying 5,040 relabellings. [D003](../experiment_reports/D003.md) then charged the finding: at least 45,360 table reads against 3,178 for checking two laws directly, so it did not pay there, and the line was stopped. What none of them had is memory: every table was met as the first. **So what is missing is a system that makes a new description *and gets better at making them*.** (I missed this because the reassessment and the roadmap do not mention the D-series at all.)
3. **The negative results on HRLR concern the 163 lines, not the idea.** "Ten slots did not beat one vector" (H3-E1b) and "the prediction loss did harm" are results about this encoder on small group tasks. By charter rule 5a they are implementation-level negatives.
4. **The name has been used for more than the brief.** AX12 to AX25 say "HRLR" for this small network, the notes of December 18 use it for composing tools, the loop designs for a learner with memory. Reports should say which one they mean.

## What "enormous latent dimensionality" can mean without a huge vector (proposal, not a result)
The owner describes the dimension as an intuition about *freedom of representation*. Freedom does not need many coordinates that are all present. It needs many descriptions that *could* be formed, each short to write down, with only a few formed at any time. A set of parts with rules for combining them has that property: from n parts, 2ⁿ combinations can be named, and a combination costs only the parts it uses. Three known structures have it, and each comes with an exact notion of "which information is kept":
|structure|how it grows|exact notion of what is kept|check|
|---|---|---|---|
|programs over a growing library|a solved problem adds a word|equality of results|run it|
|abstractions of a process (its states grouped into classes)|products and refinements of groupings|a grouping is good if the moves respect it|finite walk|
|rewriting a statement by laws|classes of equal expressions|equality under the laws|kernel or solver|
The second is the one in my [notes for the next experiment](../ideas/2026-12-23_NEXT_EXPERIMENT_NOTES.md): it is small, exact, and "transformation between whole relational structures" has a precise meaning there (a map that respects every move). Whether vectors are needed at all is open; in H3-E1b a learned operator on a vector composed very well, so they are not ruled out either.
