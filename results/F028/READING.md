# F028 reading: transferring a reasoning policy across domains, all costs counted (prereg stamped 03:30:12 GMT; NOT reviewed)

Raw `run.jsonl` (31 lines, stderr empty). Post hoc analysis `posthoc.txt` (not preregistered). Code
`experiments/f028_transfer.py`, `f028_posthoc.py`.

## Registered results
|pair|kind|certified maps of 240|uniform-random null (5,000 trees)|expected tries|cost ÷ exact solve|
|---|---|---|---|---|---|
|F010 → capped routes (T1)|cross-domain|0|0.02%|–|25 (gave up, then solved)|
|F010 → 3/4-capped routes (T2)|cross-domain|4 (1.7%)|0.04%|48|14|
|capped routes → F010 n=5 (T3)|cross-domain|0|0%|–|25|
|capped → 3/4-capped (T2)|same domain|8 (3.3%)|0.04%|27|6.7|
|F010 n=4 → F010 n=5 (T3)|within domain|2 (0.8%)|0%|80|10|
|fixed-total routes (wrong source) → T1, T2|wrong source|0, **4**|0.02%, 0.04%|–, 48|25, 14|
|any source → decoys D1–D3 (A > M)|decoy|0 (forced)|0|–|25|

Witness shortcut (one input certifies the policy): 10 of 18 certified policies (8/8 same-domain, 2/2 within-domain,
0/8 on T2 from F010 and from the wrong source).

|#|p|outcome|
|---|---|---|
|C1 within domain: Q1 holds|.60|yes (2/240 against 0/5,000)|
|C2 some cross-domain pair: Q1 holds|.25|yes **by the rule as registered** (F010 → T2), but see below|
|C3 same domain: Q1 holds|.50|yes|
|C4 wrong source no better than null|.55|**no** (the wrong source equals F010 on T2)|
|C5 Q3: transfer cheaper than exact somewhere|.30|**no** (6.7–25× dearer everywhere)|
|C6 witness hits ≥ 80% of certified|.50|**no** (10/18)|
|C7 null certifies ≥ 10% somewhere|.40|**no** (at most 0.04%)|
Brier .254; 3 of 7.

## Post hoc: the registered null was too weak (C4's miss exposed it)
- All three source policies have the **same shape**: read one coordinate, then choose the second read by a
  threshold on the value seen.
- Against a null of random **threshold** policies passed through the same map class, the certified rates are:
  - T2: null 2.0%; F010 1.7%; wrong source 1.7%; capped routes 3.3% (1.7×);
  - T1: null 0.8%; F010 0;
  - T3: null 0.19%; F010 n=4 0.83% (4.4×, but from 2 maps, Poisson p ≈ .08).
- So the cross-domain "hit" in C2 is **entirely the generic threshold shape**, not structure specific to F010. The
  only signal specific to a source is within one domain, and it is not statistically supported.

## Answers to the owner's three questions, for this problem class and this map class
- **Q1, does the shared structure exist?** Across domains: no source-specific structure was found. A
  domain-general regularity does exist: optimal reading policies here are threshold policies, 20–100 times more
  likely to be optimal than unstructured ones. That is standard (threshold/monotone policies are classical) and needs
  no source domain.
- **Q2, can it be discovered autonomously?** Yes, by try-and-verify over a stated map class (240 maps). It takes
  27–80 expected tries when it works, and on the decoys it can never certify.
- **Q3, is it cheaper than solving conventionally?** **No, at these sizes: 6.7–25 times dearer in every pair,**
  as the count predicted.
  - The reason: certifying through the lower bound needs the same table as the exact solver.
  - The cheaper one-input certificate worked for 10/18 certified policies, but the tries alone (27–80 × |X|)
    exceed the exact cost (10 × |X|).
  - Decoys add the full map search, then a fallback.
  - **A win needs fewer tries than C(n,K)** (for example, n = 8, K = 4 gives 70), plus a working one-input
    certificate. That is a scaling question, not shown here.
- **Misleading analogies.**
  - On the two decoys where every policy is equally good (A = N), unchecked transfer is harmlessly right but
    uncertifiable.
  - On fixed-total routes, unchecked transfer returns a suboptimal policy for 236/240 maps.

**What this closes and what it does not.** It closes coordinate-plus-orientation maps of K = 2 policies between
these domains. It does not close H1-F. Transfer can only beat conventional solving where certifying is cheaper than
solving (X1's regime), and a source then has to narrow the policy space more than generic regularities already do.

## Review corrections (2026-12-19; [REVIEW_F028](../../research/reviews/REVIEW_F028.md): established with caveats)
1. **Cost range.** "6.7–25× dearer" is withdrawn. The witness search was charged without a cap, and each tree was
   counted twice (240 maps are 120 distinct trees). The defensible range is about **2.4–13× dearer** than the exact
   solve. Two biases run the other way: certification used the oracle M, and checks of failed maps were not
   charged. **Q3 stays negative** even counting tries alone.
2. **Witness.** "10/18" checked only the first of several tied worst leaves; checking any worst leaf gives
   **18/18**. So C6 is a **hit** (p .50), and the Brier score becomes (1.775 − .25 + .25)/7 = **.254** (C6's
   contribution is .25 either way); **4 of 7** true.
3. **S_F→T3:** the 2 maps are 1 tree, so Poisson p ≈ .22 (not .08). No support for a source-specific signal.
4. **"20–100×"** becomes about 18× (T2), 170× (T1) and 1,400× (T3): threshold policies against uniform trees.
5. **Orbit identity.** F010's tree, flipped, *is* the wrong source's tree. C2's hit and C4's miss are the same set
   of policies.
6. **"Closes this map class" is scoped.** The registered rule passed one cross-domain pair; the closure rests on
   the post hoc threshold null. The reviewer confirms that null also holds when every optimal source tree is
   transferred.
7. **Q2's "Yes" overstates.** The map class was hand-chosen, and verification used the oracle M.
