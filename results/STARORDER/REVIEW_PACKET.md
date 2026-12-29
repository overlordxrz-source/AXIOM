# Independent review

Prove or refute the three query regimes and the error bound in [STARORDER](../../research/foundations/H1/STARORDER.md). The observation rule and deterministic guarantees are definitions. The task is all-pair maximum absolute error, unlimited weight range and exact arithmetic. No external lemma needed.

| Step | Replay | Expected |
|---|---|---|
| Math | Read the note | Check all inequalities and quantifiers |
| Algorithm | experiments/STARORDER/solve.py | Positive weights, proof matches code |
| Main check | python3 -B experiments/STARORDER/check.py | results/STARORDER/check.log |
| Follow-up | python3 -B experiments/STARORDER/boundary.py | results/STARORDER/boundary-fixed.log |

Attack the fixed versus adaptive quantifiers, all-half transcript and unknown global scale, adjacency after binary insertion, accumulation for arbitrarily long paths, floor with zero replies, and coherence of the output. Recompute at least one key count or bound by another method. Any suspicion should include exact step, example, claimed and actual values. Check the original failed precision log and scope of the registered claim.

Bounded follow-up. Check STARORDER_RANGE.md against experiments/STARORDER/bounded.py and results/STARORDER/bounded.log. Attack the missing-edge swap, interval diameter and the stronger distance-three perturbation. Confirm the worked R=100, m=100 example using independent arithmetic.
