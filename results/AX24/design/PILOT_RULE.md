# AX24 pilot rule (committed before any training)

Development seed 9401 only, never a registered seed. Cells I (identity) and A (b&c) only. No other cell is trained or looked at before registration. Learning rate, batch and models stay as coded.

Run both models on A and I for 12000 steps. Let T be the larger of the two models' T95 on A. Registered budget = 8·T rounded up to the next 1000, limited to 4000…12000. If A is not learned by both models within 12000, or I is not at ≥99% mixed-bit accuracy, stop and redesign. The factor 8 is a guess at room for harder cells, not an estimate. Censoring at the budget is allowed and will be reported.
