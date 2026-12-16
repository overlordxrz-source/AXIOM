# F010 intermediate information · Request for independent review (not a verdict)

Claim: the Theorem in [F010_INTERMEDIATE](../foundations/H1/F010_INTERMEDIATE.md), in the model of [REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md).

Premises not proved there: the normal form and regret identity (B) ([DEEP_F010](../foundations/H1/DEEP_F010.md)), and the block lower bound ([REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md)). Both were reviewed earlier; check that they apply as used.

|Step|Replay from repo root (`PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1`), output to scratch only|Expected|
|---|---|---|
|Exact n=1…6, k=n−1; linear search|`.venv/bin/python -m experiments.f010c`|`results/F010c/run.json`|
|Exact head-tail; search (4,1)|`.venv/bin/python -m experiments.f010d`|`results/F010d/run.json`|
|36 pairs|`.venv/bin/python -m experiments.f010e`|0 violations, `results/F010e/run.json`|

Attack: (1) step 1, that the fibre is a segment in the closed chamber and that consecutive intervals cannot overlap, including degenerate segments and p=1; (2) step 2, whether ignored tail prices can matter for t<A; (3) step 5, the claim that left and right losses cannot coexist, and the coverage argument when t_j > 2 or t_j is not monotone; (4) every inequality in (G_p) and (G_j), especially the case split on the positive part, the slope in c, D versus D*, and q=2,3; (5) the region of agreement and the 7/6 factor; (6) whether the lower bound really applies with the same partition and all n ≥ k+1; (7) wording that claims more than is proved. Compute V's upper bound for at least two pairs with your own code, and try to find a message level that violates it.
