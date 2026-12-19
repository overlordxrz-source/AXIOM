# F028 post hoc: near-optimality with a one-input certificate (NOT preregistered; NOT reviewed)

Code `experiments/f028_nearopt.py`. For each transferred policy: V, and lb = the best one-input lower bound among
the inputs of its worst leaf (lb ≤ A). A policy is certified within 1 + ε if V ≤ (1 + ε)·lb.

**The cost column in `run.jsonl` is NOT usable.** It charges the witness costs of every input in the worst leaf,
uncapped: the same flaw REVIEW_F028 found. Tries alone, against the exact solve (10|X|):
- ε = .5: 5.4–14 expected tries, so **0.5–1.4× the exact solve**;
- ε = .25: 14–48 tries, so 1.4–4.8×;
- exact: 27–80 tries, so 2.7–8×.

So only at a loose 50% tolerance does near-optimal transfer reach parity, and the generic threshold shape (F028
post hoc) likely accounts for it. **Near-optimality does not rescue Q3 in this class.**
