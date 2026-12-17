# F010 all-pairs theorem · request for independent review (not a verdict)

Claim: [F010_COMPLETE](../foundations/H1/F010_COMPLETE.md): V(n,k)=1/S for all 0≤k<n. Inputs already reviewed: model, normal form (B), lower bound ([REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md)); settled pairs ([F010_INTERMEDIATE](../foundations/H1/F010_INTERMEDIATE.md)).

Attack: (1) every inequality in steps 1–6 for all M≥32, q≥3, all c∈[0,1], all A; write each as an exact statement and verify it yourself; (2) fibre geometry: is the fibre's (a₁…a_k,g) projection really a segment, are intervals ordered, is (3) the right sup; (3) coverage: does every t∈[0,1] get a slot, including t_j>1, h<ℓ+DM/2, c=0, A=0, B=1; does one slot work for ALL worlds of the fibre at that t; (4) whether worlds where a_{p+2}.. lie anywhere above a_{p+1} are handled; (5) the closed form and limit; (6) F010f/F010g outputs and forecast scoring; (7) wording ("halves", "relations are worth more").

Suggested exact check: own rational code at several (n,k), including large n and k (say (12,3), (12,8), (20,10)), computing the cost of the slot NAMED by the proof at fibre vertices, not just the best slot.
