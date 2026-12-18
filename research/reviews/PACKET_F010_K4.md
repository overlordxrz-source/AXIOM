# Review packet · F010 adaptive reader at K ≥ 4: A(5,4) = 1/168 and the read-a₂-first recursion

**Claims** ([note](../foundations/H1/F010_ADAPTIVE_K4.md)).
1. A(5,4) = 1/168, below the published reader's B(5,4) = 1/160.
2. A(n,K) ≤ max(y/(1+8y), x), with x = A(n−2,K−1)/4 and y = A(n−2,K−2)/4. This beats B at all 4 ≤ K < n ≤ 10.

|Step|File|Replay|Expected|
|---|---|---|---|
|Recursion table|experiments/f010j_recursion.py|`PYTHONPATH=. .venv/bin/python -m experiments.f010j_recursion SCRATCH/r.jsonl`|= results/F010j/recursion.jsonl|
|Control K=2,3|results/F010j/control_K23.txt|recompute|no pair beats B|
|Reader estimates|experiments/f010j_reader.py|`... f010j_reader SCRATCH/x.jsonl 10 420`|reviewer 1/160, new 1/168|
|Lower bound 1/168|experiments/f010i_oneworld.py `lb1`|w = (0,1,2,5,10)/21, K = 4|1/168|
|Policy readout|experiments/f010j_policy.py|n=5 K=4 G=5|first read a₂; value 3/640 = committed solver|

**Attack points.**
1. Separation by t: for t < a₂, is slot j ≤ 2 always available and optimal enough? For t ≥ a₂, is the tail exactly the rescaled (n−2,·) problem with weights /4? Check the edge t = a₂ and the case a₂ = 1.
2. One unknown a₁ ∈ [0,a₂] costs at most a₂/8: check the decoder's upper bound.
3. The recursion uses A(n−2,K−1) and A(n−2,K−2) as values of *optimal readers on the rescaled tail*. Is composing them legitimate (adaptive sub-readers, deterministic)? Do the base cases hold: A(m,m) = 0, A(m,1) = U(m,1), A(m,0) = U(m,0)?
4. The lower bound 1/168: recompute the one-world bound at (0,1,2,5,10)/21 with independent code and an exact sup over t.
5. Does anything contradict the reviewed K = 2, 3 theorem (e.g. the recursion beating B there)? Is anything overclaimed ("not optimal", "certify")?
