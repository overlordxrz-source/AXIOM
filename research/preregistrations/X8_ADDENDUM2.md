# X8 addendum 2: library controls that remove only the links; H3 status; AutoKT (2026-12-19)

This addendum is written after the held-out freeze ([HELDOUT_FREEZE.md](../../experiments/x8/HELDOUT_FREEZE.md), stamped 04:43:23 GMT) and **before any held-out family has been run through the DSL, the engine or any library arm**. It adds arms and changes nothing already registered in [X8_DESIGN.md](X8_DESIGN.md) or [X8_ADDENDUM.md](X8_ADDENDUM.md). The owner relayed the request for these controls from another agent (Astra).

## 1. Two new controls for L-rel

L-flat and L-rand (addendum 1) both differ from L-rel in more than one respect. L-flat also loses fragment composition. L-rand keeps the links but rewires them. Neither isolates the question "do the learned links themselves help?". Two arms are therefore added.

- **L-norel.** Identical to L-rel in:
  - the fragment set: the same fragments, extracted by the same `engine.schemas_of` at the same checkpoints;
  - composition freedom and the reachable program set at every size;
  - eval budgets, tolerance and verifier.

  The only change: no relation ordering. Within each size level, candidates are enumerated in the engine's plain size order (`order=None`). By construction, L-rel and L-norel reach the same programs at the same size. They can differ only in how many evaluations come before the first verified program.
- **L-cooc.** As L-norel, but within each size level the fragments are ranked by a simple co-occurrence count: how often each fragment appeared in any verified program so far. This uses no slot, no derived-from link and no pairwise relation. If L-rel beats L-norel but does not beat L-cooc, the gain belongs to frequency, not to relations.

**Primary contrast for "relations add intelligence": L-rel against L-norel.** The measure is total evaluations to the first verified program, summed over the held-out families that the frozen DSL can express. It is reported over the 5 orders and at each checkpoint, with relation-maintenance cost charged to L-rel. L-rel against L-cooc is secondary.

**Forecast (before any run).** L-rel uses fewer evaluations than L-norel on the expressible held-out families in at least 4 of 5 orders: p = 0.35. My reason for doubting it: the frozen DSL is small, and plain size order already finds the training rules within ≤ 194 evaluations, so ordering has little room to help. L-rel also beats L-cooc in at least 4 of 5 orders: p = 0.2. Kill: if L-rel does not beat L-norel in at least 4 of 5 orders, the claim that "the relations themselves provide additional intelligence" is not supported in X8. That is reported as a negative.

## 2. H3 is a disguised copy

The held-out writer reported, and the held-out freeze records, that the training rule `greedy_add(p, ascending)` solves H3 (1‖ΣU_j, subset representation) on 2000/2000 instances. Under X8_DESIGN's disguised-copy criterion, H3 is a disguised copy. H3 results are reported in a separate row and excluded from every held-out total and every claim of generalisation. Its representation is not changed after the fact. The gate script will confirm the 2000/2000 figure independently, and if it does not, this paragraph is corrected on the record.

## 3. Prior art added

AutoKT ([arXiv 2612.21047](https://arxiv.org/abs/2612.21047), 13 Dec 2026) migrates knowledge from source solvers to target combinatorial problems with an LLM agent, across same-domain, cross-domain and new-domain tiers. X8's possible novelty therefore stays limited, as in X8_LIBRARY_LEARNING.md: a relational vs non-relational library comparison under blind design with full cost accounting. Solver transfer itself is not claimed as new.
