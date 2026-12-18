# Review packet · F010 adaptive reader, K = 2 and 3, every n

**Claim** ([note](../foundations/H1/F010_ADAPTIVE_K23.md)). For K ∈ {2,3}, all n > K, x = 2^−(n−K): A(n,K) = B(n,K) = 2^−(K+1)(1 − x)/(4 − 3x). Lower bound proved in the note by a one-world witness; upper bound inherited from the reviewer's reader in F010_RELATIONAL (independently checked only for (3,2), (4,2), (4,3)).

|Step|Where|Claim|Replay|
|---|---|---|---|
|Closed form|note, "Closed form"|B = (1−v₀)U(n,K) = 2^−(K+1)(1−x)/(4−3x); (1−v₀)U ≥ U(n,K+1); λ_{K−1}v₀/2 = B|algebra; `python -c` with experiments.f010_adaptive.B for n ≤ 12|
|Lemmas 1–3|note|fibre = information set; one-gap bound λᵢ(U−L)/2; tail value (1−v)U(n,K)|argument; Lemma 3 cites F010_RELATIONAL "Storing the first k"|
|Case analysis|note|every R gives ≥ B for the witnesses|argument|
|Numbers|results/F010i/run.jsonl, witness_*.jsonl, game54_*.jsonl|one-world = B for K=2 (n≤8), K=3 (n≤8); (5,4) gaps|rerun experiments/f010i_oneworld.py etc. into SCRATCH|

**Attack points.**
1. Lemma 3: is the tail problem's value a *lower* bound for a fibre whose prefix is fixed at specific values (0, v₀[, v₀])? Could the decoder use the known prefix, or a slot j < K, to do better than (1−v₀)U?
2. Lemma 2 with other coordinates fixed at w's values: are those worlds really in the fibre (sorted order kept, read values unchanged) in every case listed?
3. Completeness of the case analysis (every R of size K).
4. The upper bound for general n: check the reviewer's reader argument in F010_RELATIONAL for general n and K ∈ {2,3} (not done before). This is the weakest link.
5. The K ≥ 4 section: is the bracket 3/512 ≤ A(5,4) ≤ 1/160 right, and is anything overclaimed?
