# What a reader must distinguish

**AXIOM research note · 20 December 2026 · Exploratory, unregistered, and awaiting independent review**

The question for the Vagalinski Conjecture is whether we can preserve the best questions to ask across tasks even when their correct final answers differ. Below is one sufficient condition with a short proof. Its practical value depends on finding the correspondence cheaply. No claim of novelty, speedup, or validation of the general conjecture is made.

## A control that separates two ideas

A hidden three-bit word is one of five possibilities. Reading a bit reveals its value. We must determine the label with certainty.

| Task | Positive words | Negative words | Fewest reads in the worst case |
| --- | --- | --- | --- |
| A | 001, 110 | 000, 010, 100 | 2 |
| B | 000, 111 | 001, 010, 100 | 3 |

Every bit has the same label-conditioned counts in both tasks. Even the multiset of coordinate differences between positive and negative words is identical. In each task the six masks are 001, 010, 011, 100, 101, 110. A 1 means that reading this coordinate separates that pair. Every fixed choice of two coordinates fails since each omitted coordinate occurs as a singleton mask.

In A, read the first bit. On 0 read the third bit, and on 1 read the second bit. The second answer is the label. In B follow the all-zero word. Until all three bits have been read, a word with its single 1 at an unread position is also possible. This proves the two different optima.

What the masks discard is **which answer keeps a conflict alive**. For example, fixing the first bit at 0 in B leaves two different singleton conflicts. In A it leaves only one singleton conflict. This control refutes the sufficiency of the multiset of masks for adaptive search. Keeping the full incidence of labeled pairs is a stronger baseline. This does not show that learned memory beats it.

## 1. An exact pair formula for F010

Use the deterministic reader and best decoder of the 18 December draft of *What K Adaptive Reads of Sorted Data Are Worth*, definitions 2.1–2.2, page 3. Allow any fixed positive position weights and even an arbitrary nonempty subset of sorted inputs. The threshold is revealed **after** the queries. Write $c_a(j,t)$ for the loss of insertion at slot $j$ for list $a$ and threshold $t$.

For two worlds define their cost of having to give the same answer by

$$
d(a,b) = \sup_{t\in[0,1]}\min_{0\le j\le n}\max\{c_a(j,t),c_b(j,t)\}.
$$

No triangle inequality is assumed. For a deterministic reader $R$ write $a\sim_R b$ when their full query transcripts agree. Then

$$
\boxed{\operatorname{reg}(R)=\sup_{a\sim_R b} d(a,b).}
$$

**Proof.** Fix a nonempty transcript class $H$ and one threshold $t$. A slot is acceptable in world $a$ at tolerance $D$ if its loss is at most $D$. The consecutive difference is

$$
c_a(j,t)-c_a(j-1,t)=\lambda_j(a_j-t).
$$

The signs change at most once from negative to positive, because the list is sorted. The losses decrease and then increase, allowing ties. The acceptable slots therefore form an integer interval, nonempty for $D\ge0$ because the best loss is zero.

Take $D$ equal to the supremum of the best two-world losses at this $t$ over all pairs in $H$, including repeated worlds. All the intervals meet pairwise. The largest left endpoint is at most the smallest right endpoint, even for infinitely many worlds since the slot set is finite. The decoder can choose the largest left endpoint and attain loss at most $D$ everywhere in $H$. Conversely a decoder serving all of $H$ serves every pair. Take suprema over thresholds and transcript classes, interchanging only suprema. This proves the formula.

The worst pair may depend on the reader. This argument neither constructs a universal worst world nor derives F010's closed form. The run formula is likely much cheaper for ordinary sorted lists. The point of the pair formula is that it survives restricting the allowed lists in ways that can couple unread stretches.

**Boundary.** Three worlds with zero-loss action sets $\{A,B\},\{B,C\},\{A,C\}$ and unit loss otherwise have pair loss zero and joint loss one. In general retain minimal groups with no common acceptable decision. Even on the line, a guarantee for a deterministic worst-case reader does not automatically extend to randomized readers or average-case objectives.

## 2. A sufficient invariant for transferring an adaptive query policy

Consider a finite set of possible worlds with deterministic, noiseless queries, equal read costs and a fixed number of reads. The final decoder can use a revealed context such as $t$. Assume zero attainable loss for a known world and the pair formula above. Binary classification with zero-one loss also satisfies it. For every pair construct a row with one entry per query $q$.

- Write $*$ if the two answers differ.
- Otherwise write the actual shared answer.

Give the row weight $d(a,b)$. For identical rows keep only the greatest weight. Give absent rows weight zero. This defines a table $W$ with no world identities. In the Boolean example, positive-negative pairs have weight one and all other pairs have weight zero.

**How to evaluate a tree.** Start each row at the root. When the tree asks a query, discard the row on $*$ and otherwise follow its recorded answer. The tree's exact worst-case loss with a best decoder is the largest surviving weight, or zero if none survives.

**Proof.** A row survives exactly while its two worlds still produce identical transcripts. This holds initially and is preserved by each step. The pair formula gives the result. Merging identical rows is safe because every possible tree routes them identically.

**Transfer bound.** Fix a bijection of the query sets and a bijection of possible answers for each query, respecting the budget and allowed trees. Map $*$ to itself. Complete trees on branches that never arise so either task can run the same tree. Put losses in the same units. Suppose after this alignment

$$
\max_s |W_{\rm source}(s)-W_{\rm target}(s)|\le\delta.
$$

For any corresponding tree, the set of surviving row patterns is identical, so its two losses differ by at most $\delta$. Minimizing over trees shows that the two optima differ by at most $\delta$. A source tree within $\eta$ of optimal is therefore within $\eta+2\delta$ on the target with its own best decoder. If $\delta=0$, all optimal query trees correspond. The final actions or decoders can differ.

This is a sufficient condition. A large mismatch does not prove that transfer fails. The same construction works at a fixed tolerance using the minimal incompatible groups from the boundary example. Use $*$ if the members do not all agree on a query. The group survives a transcript exactly while all its members remain possible.

The table may require quadratically many pairs, more for groups. Computing weights or finding the alignment may already cost more than solving. Exact agreement on a hand-built copy is only a control. The scientific question is whether an inexpensive estimate of this structure predicts useful transfer on fresh tasks.

## 3. Small next steps across AXIOM

**F010 and decision trees.** Search in both directions. A reader that keeps loss at or below a proposed cap gives an upper bound. To prove a lower bound, show that for every first question there is a possible reply after which the remaining budget cannot eliminate all excessive conflicts. Recurse until a pair survives at a leaf. Different questions can require different replies and different witnessing pairs. A single pair need not defeat all readers. For a finite noiseless game this gives a checkable adversary tree, which can still be expensive. Stop when the two bounds meet.

**X16 and I-3.** Use the 48 orientations first as an idealized finite test. For a held-out rule, define the set of acceptable final actions for each orientation before testing. Ask which possible anchor pairs separate the orientations that cannot share a decision. Check whether ties require larger groups. Compare selective versus random querying and a classical decision-region method at identical label budgets. Separate this noiseless calculation from learning with noisy network outputs. Do not give a learned method the true table at test time.

**HRLR, I-2 and X17.** Freeze a cheap method for predicting which conflicts a second pathway will resolve. Include pathways with the same individual accuracy, a scrambled control, and a conventional solver that works directly on the target. Score the resulting action on unseen families. Charge alignment, acquiring observations, memory, decoding, and verification. Record how many prior uses it takes to recover setup cost. Separate the value of being given an alignment from the value of learning it.

**Before the Ding.** At each checkpoint estimate whether the internal state predicts which conflicts still need a question. Test whether that predicts later performance on fresh training runs beyond the visible scores, training loss and step count. Compute any rank diagnostic within each run before summarizing across runs. A representation can carry evidence that a decoder fails to exploit. Require a separate decoder or intervention to show use.

**Review.** Freeze a challenge written from the original game definitions. Ask an independent reviewer to prove or break the pair identity and transfer bound, especially for ties, missing branches and infinitely many lists. Compare to the hand-built trap before authorizing new training. Avoid changing existing preregistrations.

## 4. Checks and provenance

Run `python3 axiom_pair_check.py` with Python 3.9 or later. The checker uses only the standard library. It compares a direct optimum at each leaf against the table evaluated along the same tree. Counts refer to enumerations, not statistically independent trials.

| Check | Coverage | Outcome |
| --- | ---: | --- |
| Three-bit partial Boolean functions | 6,560 nonempty tasks × 12 readers | 78,720 agreements |
| Three sorted prices | 1,023 nonempty subsets × 3 weight choices × 9 thresholds | 27,621 agreements |
| Same price sets with depth-two adaptive readers | 1,023 × 3 × 24 readers | 73,656 agreements |
| Aligned transfer under ordered weight changes | 1,023 × 6 changes | 6,138 bounds satisfied |
| Noninterval negative control | Three action sets | Pair loss 0, joint loss 1 |

The ten sorted triples use prices from $\{0,1/2,1\}$ with repetition. The thresholds are multiples of $1/8$ in $[0,1]$. The weights are $(4,2,1),(1,1,1),(1,2,6)$ divided by 16. Integer arithmetic represents costs in units of $1/128$. The transfer checks use known identity alignments on a shared price grid. They do not test discovery, generalization across domains, or speed. The two Boolean puzzles were found by an exploratory search for collisions, then verified by exhaustive reader enumeration and the direct argument above.

### Intellectual context

- OpenAI, [*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L926-L1036), introduction, 19 December 2026. The manuscript varies joint conditions while controlling separate contributions, then uses joint measurements to detect independent directions. Its random signs example shows why an average matrix can have higher rank than any individual matrix. These are methodological inspirations. The AXIOM claims above are separate deductions.
- [Sutherland's independent verification record](https://math.mit.edu/~drew/openai-bsd/) illustrates checking the exact formal statement as well as the proof.
- [Golovin, Krause and Ray, 2010](https://proceedings.neurips.cc/paper_files/paper/2010/hash/1e6e0a04d20f50967c64dac2d639a577-Abstract.html) and [Javdani et al., 2014](https://proceedings.mlr.press/v33/javdani14.html) provide close prior art on equivalence classes, decision regions and cutting hyperedges. The interval argument is elementary. A literature review would be needed before making a novelty claim about the representation or transfer statement.

