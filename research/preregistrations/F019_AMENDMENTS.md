# F019 amendments after independent review (2026-12-18)

The preregistration [F019.md](F019.md) is kept byte-identical, because its SHA-256 is what the timestamps in
`research/stamps/F019*` certify. These notes come from [REVIEW_F019](../reviews/REVIEW_F019.md) and were written after the run.

1. **§1 Identity (review correction 4).** F017 broke ties per node, so the member it picks is not uniform over Opt.
   Its expected survival is π-weighted (.6534 on F017's data), not |Opt∩Opt′|/|Opt| (.6503). The sample identity
   gap, P(some old optimum survives and the chosen one does not), holds exactly (.2480). "Positive whenever a tie
   is broken" should read: ≥ 0, and positive unless the tied members always survive together, as happens with
   identical usage vectors (32 of 400 tied D1 instances in the reviewer's sample).
2. **V2 (review correction 1).** In D2 the sign of Δcp is nearly forced by the model, because equal path lengths
   make Jaccard overlap monotone in the noise covariance. The sign was negative in 219/219 three-optimum instances
   and in 668/668 non-flat instances. So V2 effectively tested the magnitude, not the direction, and its
   "holds by construction? no" entry was too generous.
3. **V1 (review correction 3).** "Yes, in expectation" was right, and the control turned out weaker still: it
   passes with a broken survival check and with either biased selector.
