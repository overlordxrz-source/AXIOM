# H1 foundations · What makes reasoning efficient?

The owner's question is whether radically different problems share a mathematical structure
that determines the most efficient way to reason. The mathematical track and empirical H1
experiments run alongside each other. Evidence for one does not settle the other.

**Working conjecture.** A useful shared invariant should preserve the effect of actions on
remaining obligations, predict when a choice is optimal, and be cheaper to discover than
solving every state. To test a proposed invariant fix the prices, truth conditions, information
access and aggregation rule. Make it predict a decision in another domain. Charge the search
for the correspondence. The broad conjecture is open. The earlier unrestricted H1-S remains
rejected as stated.

**Try the [five-bit demonstration](selector.html)** or read [F003](F003.md). Every first
question has zero immediate information about the answer. Only one is optimal. All four
forecasts held and the [independent agent review](../../reviews/REVIEW_F003.md) checked
the proofs and both enumeration rows. This is a restriction on low-order summaries.

## Findings as of 2026-12-15

| Question | Answer so far | Evidence |
|---|---|---|
| What is being optimized? | An answer, an execution path, a strategy across worlds and a procedure for finding it are four different objects. Uniqueness is separate. | [F001 §§1,5](F001.md) |
| Does entropy determine work? | One output bit can require one query or n. The extra cost decomposes into additional distinctions and unbalanced splits. | [F001 §4](F001.md) |
| Does information geometry determine work? | Equal belief distances can accompany different useful progress. | [F001 §4](F001.md) |
| What preserves costs at every linear price? | The upward closed convex hull of feasible resource profiles is complete for optimal values. It loses path identities. | [F001 §2](F001.md) |
| Can real choices coincide? | Under matched access a network and a read-once formula share optimal policies. A weighted Horn construction gives corresponding proof trees. | [F001 §3](F001.md), [F002 §1](F002.md) |
| When can an approximate abstraction preserve a decision? | A strict action gap greater than twice a proved error bound is sufficient under uniform transition and cost hypotheses. | [F002 §3](F002.md) |
| Can syntax disguise an optimum? | 40 of 1,619 parses lost under a depth-first constraint. Regrouping repaired every loss through six leaves. | [F002 and correction](F002.md) |

Independent agent reviews cover [F001](../../reviews/REVIEW_F001.md), [F002](../../reviews/REVIEW_F002.md)
and [regrouping](../../reviews/REVIEW_F002_regroup.md). These are finite proofs and exhaustive small
computations, without formal proof-assistant verification. No priority or unrestricted universality claim.

## Discovery and interruption

[F003b](F003b.md) gives the exact deterministic discovery cost in the selector
oracle model ([review](../../reviews/REVIEW_F003b.md)). Oracle calls are
not the bit probes used to execute a known task.

[F004](F004.md) and its [interactive example](backup.html) show why matching
standalone probability, cost and order is insufficient. The threshold for testing
an independent backup first depends on the option to interrupt. [Review](../../reviews/REVIEW_F004.md).

[F005](F005.md) characterizes when that threshold reduces to a single price
per success across all backup reliabilities. It works for independent OR,
but already fails for a three-edge series/parallel network.
[Independent agent review](../../reviews/REVIEW_resume.md).

## What an abstraction must remember

[F006](F006.md) gives a two-dimensional local obstruction, plus the known
disjoint-chain ordering rule as a positive control. [Review](../../reviews/REVIEW_AX6.md).
[F007](F007.md) changes only the questions the abstraction must answer:
one backup needs one coordinate for a fair OR; adding a veto requires n
continuous coordinates even for a first decision. [Review](../../reviews/REVIEW_F007.md).

[F008](F008.md) shows how bounded regret changes that conclusion. With sorted
labels and bounded internal prices, k continuous coordinates give worst-case
regret of order 2^−k for k<n. External prices are unrestricted.
[Review](../../reviews/REVIEW_F008.md). [F009](F009.md) charges for discovering
a hidden cheap test. Equal endpoint entropy and statistical distance do not
fix planning cost. [Review](../../reviews/REVIEW_F009.md).

Working hypothesis: what transfers is the relation between allowed
observations, residual obligations, external challenges and the price
of learning the abstraction. Next test a bounded-price context and an
unrelated proof-search domain. Require an explicit mapping, charge for
finding it, and reject it if it preserves values but changes required
actions. The current network and Boolean examples are two presentations
of one model, not evidence of unrestricted transfer.

## Bounded prices and proof reuse

[F010](F010.md): bounded prices in [1,2] make the root constant but exact complete policies need n continuous coordinates. The regret bound is not an equality. [F011](F011.md): minimal support families characterize shared Horn purchases, not proof order. The storage lower bound assumes the decoder does not already know the instance-specific free clauses. [Independent review and strict counterexamples](../../reviews/REVIEW_F010.md). Next: characterize what a bounded number of jointly required lemmas can reveal; singleton responses already fail on four labels. Separate discovery from execution.

[F012](F012.md) extends F011: all proper subtask costs can miss a joint surcharge. The complete profile on a fixed signed graph recovers the relation up to local bit swaps, not absolute label identities. [Review](../../reviews/REVIEW_F012.md). This is signed graph balance and vertex frustration in a proof-purchase model, not a priority claim.

[F013](F013.md) recovers transitive symmetry actions from joint costs, fails without that promise and distinguishes formal workspace composition from empirical H3-M. Use [corrected set costs](../../../results/F013b/run.json), not the original occurrence costs. [Review](../../reviews/REVIEW_F013.md).

[F014](F014.md) and [independent review](../../reviews/REVIEW_F014.md): group symmetry stratifies AX15 overlap in-sample, but cannot determine individual training correctness. The registered two-SD residual forecast failed. [AX18](../../experiment_reports/AX18.md) verified on new initializations of the same graph tasks: size improved list predictions, worsened aligned predictions. Calibration shift remains a competing explanation.

[F015](F015.md) and [review](../../reviews/REVIEW_F015.md): under arbitrary two-world promises and test repricing, binary optimal-root responses reconstruct test partitions up to flips. General finite alphabets give values and root sets, not necessarily policy trees. Transfer tests must respect ties.

[F016](F016.md) and [review](../../reviews/REVIEW_F016.md): reversible parity recoding retains the stabilizer and collision relation but changes the worst-case price of one physical output bit from one to nine coordinate reads. Whole-vector worst case remains ten. This is a query result, not a neural training prediction.

## Prior art and novelty boundary

Read the source-level audits [F005–8](AUDIT_F005_8.md) and [F009–11](AUDIT_F009_11.md) before stating a contribution. They compare proof ingredients, not just titles. No priority claim. Established algorithms, exponential-axis entropy rates, support antichains and elementary parity constructions are not discoveries here. The [deeper F010 audit](DEEP_F010.md) and [independent source and proof check](../../reviews/REVIEW_DEEP_F010.md) downgrade the earlier assessment. Robust ordering precedents cover overlapping machinery; the 2015 selectivity result does not prove the hidden-price communication result. Finite-scenario regret embeds into uncertain-cost assignment. No verified priority. Keep F007–8's outside-decision reduction separate. The subsequent [independent block review](../../reviews/REVIEW_F010_BLOCK.md) establishes the strengthened lower bound and exact zero-coordinate value; general sharpness for intermediate dimensions is open. Distinguish deterministic retirement from a fallible backup, and having to commit to one probe from having to supply a whole policy.

For F011 the discovery oracle matters: a membership answer, a minimum price and a named optimal proof are different observations. The audit gives a stronger two-layer bound for unrestricted membership. For F012 the signed-graph result is a mechanism example rather than a new theory of balance. Next seek a counterexample beyond relabeling with the same full joint cost profile but different reusable support structure; require shared interfaces and charge alignment.

## Interaction with other tracks

D005 shows that a correct reusable rewrite may fail to beat a cache. H2 measures the cost and value
of changing the representation learner. HRLR may supply candidate abstract states. To invoke F002,
audit action alignment, immediate costs and class transition variation, plus an independent truth
verifier. Normalized latent vectors alone satisfy none of those conditions.

## Exact price of limited memory (2026-12-16)

[F010_COMPLETE](F010_COMPLETE.md) gives the exact minimax excess cost V(n,k) with k retained numbers for
**every** 0≤k<n ([review](../../reviews/REVIEW_F010_COMPLETE.md)), finishing [F010_INTERMEDIATE](F010_INTERMEDIATE.md)
([review](../../reviews/REVIEW_F010_INTERMEDIATE.md)). The message is a chain of overlapping neighbour sums, with a
one-fifth share of the next price where needed; for k≥1 keeping any k of the prices themselves is strictly worse.
Restricted model, storage only. [F010_RELATIONAL](F010_RELATIONAL.md) (reviewed with caveats): the gain over raw prices stored at positions *fixed in advance* is exactly computed and below 7/3. If the reader may choose the next price from those already read, k+1 raw prices always beat k continuous relational numbers. [Prior-art ledger](F010_NOVELTY.md): novelty unconfirmed.

**Adaptive reading, every budget (2026-12-18).** [F010_ADAPTIVE_GENERAL](F010_ADAPTIVE_GENERAL.md) with its [addendum](F010_ADAPTIVE_LOWER.md), each part reviewed with caveats ([upper](../../reviews/REVIEW_F010_GENERAL.md), [lower](../../reviews/REVIEW_F010_LOWER.md)). The optimal worst-case regret of a deterministic reader of K of n sorted prices satisfies 1/A(n,K) = 1/B(n,K) + 8·J_{K−3} for every 2 ≤ K < n, with J the Lichtenberg sequence (A000975). B is the published reader's regret, optimal exactly for K ≤ 3. The optimal reader reads a₁ first at odd budgets, and a₂ first at even budgets, skipping a₁ when a₂ is small. Model scope as in F010_ADAPTIVE_K23. Novelty unconfirmed ([ledger](F010_NOVELTY.md), fifth pass).
