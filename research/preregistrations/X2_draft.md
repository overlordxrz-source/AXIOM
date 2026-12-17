# X2 draft (NOT registered; SUPERSEDED by X2.md after advisor review and gates) · Learned mechanism, hidden correspondence, false analog

**Question.** Can a network reuse a mechanism it learned in domain A on a domain B that is isomorphic under a correspondence nobody supplies, with fewer B examples than learning B from scratch? Can it decline to transfer when B is a near-miss false analog? Does the correspondence it settles on equal a true isomorphism (checked independently)?

**Domains.**
* A: addition mod 96 on tokens a0..a95. The mechanism is learned to ≥99% held accuracy (known grokking setting).
* B (true analog): multiplication mod 97 on 1..96 with fresh tokens. Z_97^* is cyclic of order 96, so B ≅ A through a discrete logarithm: φ(g^x) = x for a generator g. There are 32 isomorphisms, one per generator. This is a genuinely different-looking operation, the correspondence is not supplied, and finding it means solving discrete logs.
* B' (near-miss false analog): Z_2 × Z_48 (or Z_4 × Z_24), abelian of the same order but not cyclic. Commutative, with an identity and inverses, the same table statistics, and no isomorphism to A.
* B'' (plain false analog): a random Latin square of order 96 (a quasigroup, not associative).

**Arms** (B data budget f ∈ {2, 5, 10, 20, 40}% of the 9,216 table entries; held accuracy on the rest):
1. SCRATCH: transformer trained on B alone.
2. FT: the A-trained transformer with new B embeddings and unembeddings, all weights trained (the conventional transfer baseline).
3. ALIGN: the A-trained body frozen; only the B embeddings and unembeddings are learned. This is the minimal "learn the correspondence, reuse the mechanism" arm. Rejection rule: if the B training loss stays above a threshold set on a pilot, reject and fall back to SCRATCH (charged).
4. SYM: a symbolic matcher. From the partial B table, search for a bijection to A consistent with every observed entry (generator search plus constraint propagation), verify it on the training entries, and predict the rest. Strong, and expected to dominate on samples.
5. (Optional) HRLR body in place of the transformer, for the ALIGN and FT arms only.

**Measures.** Held accuracy against f, for B, B' and B''. Cost: B examples used, plus training steps (charged, including A pretraining once, amortized and stated). Correspondence recovery for ALIGN: nearest-A-token map of the learned B embeddings, checked against the 32 true isomorphisms (exact match, or the fraction of tokens consistent with the best isomorphism). False-transfer rate: ALIGN accepts B' or B'' (training loss under the threshold) while held accuracy < 50%.

**Link to AX24/25 (measure, don't claim).** On B, as a function of raw token identity, the product has a high "leap"-like complexity; after φ it is addition, which the A mechanism handles. Report the per-output-bit leap and influence of the target before and after φ in a bit encoding, as a descriptive side table only.

**Prior art to audit.** Cross-lingual transfer by relearning only embeddings with a frozen body (Artetxe et al. 2020); model stitching; relative representations (Moschella et al. 2022); grokking modular arithmetic and its Fourier circuits (Nanda et al. 2023); universality in group operations (Chughtai et al. 2023); structure-mapping (Gentner); symbolic isomorphism search (VF2; Cayley-table isomorphism).

**Cheapest decisive first.** (1) SYM sample count on B (exact, minutes). (2) A one-seed pilot: does ALIGN fit B at all at f = 40%, and does it fail on B'? If ALIGN cannot fit B even with ample data, stop: the frozen mechanism is not reusable through embeddings alone in this setting.
