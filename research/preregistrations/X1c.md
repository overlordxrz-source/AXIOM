# X1c · Structural transfer when checking an answer costs as much as solving

Follows [X1](../experiment_reports/X1.md) and its [review](../reviews/REVIEW_X1.md). X1 used search, where a transferred answer is checked exactly in about k/2 queries. There, trying a mechanism and verifying its answer beat detecting the analogy first. X1c tests the opposite regime, where no cheap check exists. Runner [`experiments/x1c_predict.py`](../../experiments/x1c_predict.py) imports X1's black box unchanged; its docstring defines the routes.

**Task.** The black box, presentations (E0 identity, E1 affine, E2 random bijection) and ε-decoys (E1 only, m ∈ {2,4,6}) are X1's. Given the presented start s and a uniform random action word w of length L = 4096, output the presented state after w. DIRECT simulates (L queries, always exact); checking any other answer costs the same. k ∈ {8,12,16,20}, 10 instances per cell, seed 5151. Every action application counts as a query, including question states and detector tests.

**Routes.** DIRECT; TRY (read k action vectors at s, add the vectors of oddly used actions); REDUCE (apply once each oddly used action); DET-gen-t, which runs the TRANS test, then INVC, then falls back to DIRECT, on t question states (t ∈ {8,32}). Question generators: WALK (successive random-walk states, 1 query each, correlated with s) and FRESH (s plus a random subset of actions, about k/2 queries each, nearly independent). The generator comparison is the first small test of the parked [C001](../candidates/C001_question_discovery.md) idea that question selection matters. Pilot: k = 6, L = 512, 5 instances, seed 909, committed in `results/X1c/pilot`.

**Analysis before running.** On an ε-decoy the defect adds one fixed hidden bit flip. A transferred answer is therefore wrong exactly when the number of defect events along the true path and the transferred path differ in parity. With many defect events this tends to 1/2, not 1.

**Forecasts.**
* C-a (.95) On clean instances, TRY is exact on every E0/E1 instance, and REDUCE is exact on every E0/E1/E2 instance (at most k queries). TRY is wrong on ≥ 95% of E2 instances.
* C-b (.70) Unchecked transfer on decoys is wrong close to half the time: TRY's error rate is between .35 and .65 at each m, pooled over k.
* C-c (.75) Better questions: the fraction of decoy instances that DET accepts (answers via TRY or REDUCE rather than DIRECT) is lower for FRESH-32 than for WALK-32, pooled over m = 4, 6.
* C-d (.60) DET-FRESH-32's error rate on decoys, pooled over m and k, is ≤ .20.
* C-e (.85) On clean instances DET-WALK-8 uses fewer median queries than DIRECT at every k and presentation.
* C-f (decision boundary). The score is total queries + λ × wrong answers, pooled over all six cells per k (half the instances are decoys, an arbitrary prior, stated). At λ = 0 the cheapest route is REDUCE (.95). At λ = 100·L it is DIRECT (.70). At λ = L, some DET route beats both REDUCE and DIRECT (.55).

**Stop rule.** If DIRECT is ever wrong, or TRY/REDUCE are wrong on any clean E0/E1 instance, the harness is wrong: stop and report nothing else.

**Scope.** Mechanisms and detectors are supplied (as in X1). Presentations stand in for domains. The 50% decoy prior and the λ values are choices, not facts. No neural network is involved. No novelty is claimed: this is property testing plus decision theory under a query budget.
