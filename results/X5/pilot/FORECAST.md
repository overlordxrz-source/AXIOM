# X5 pilot forecasts (written before any run)

Bodies 9105, 9106; target seed 9401; three starts; score is the start with the best validation, mean of two bodies, unmirrored entries.
* a (.90) By construction, body + `back` answers x−y and −(x+y) ≥ .95; `half` ≤ .10.
* b (.60) Learned symbols: best `back` version ≥ .40 on x−y AND ≥ .20 above both `none` and `half`.
* c (.60) The same on −(x+y).
* d (.55) linear beats mlp on average (mlp is undefined off the circle).
* Stop the composition line as drafted if b and c both miss because `back` does not beat `none`.
Note: `half` on the answer is x+y+24, a renaming of x+y, so `half` should fail on −(x+y) and x−y by algebra.
