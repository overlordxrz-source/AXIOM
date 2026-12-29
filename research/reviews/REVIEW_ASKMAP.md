# ASKMAP independent agent review

**Established as stated** at 80a194b61498859b8df24148a86c06dc3f92e55d. The result concerns a solver receiving advice from a reader who already knows the map. Every partition remains possible for correctness. The scoring prior, visible prefix, fixed timing and free local computation matter. I found no mathematical or numerical discrepancy in the reviewed draft.

## Packet rows

| Row | Verdict | Evidence |
| --- | --- | --- |
| Message and price proof | PASS | Re-derived both message lower bounds and the price optimum below. Checked the efficiency qualification in LINKBILL §2 against REVIEW_LINKBILL. |
| Enumeration | PASS | `python3 -B experiments/translate29/check.py` matched all 1,147 bytes of `results/ASKMAP/check.log` across 34 lines. Adding a newline broke equality. Independent decision trees gave 15/32 at r=4, q=3, λ=1/2. |

## Attacks

1. **PASS, timing.** An advance symbol can depend only on the map and coins. Fixing those cannot eliminate any partition. At the first negative, even conditional on the symbol, every feasible extension of that transcript remains possible by retaining a compatible map. The preliminary false draft implicitly knew which label would fail in advance. At r=3 it claimed three advance symbols achieved five checks. Six symbols are required and with three some scored job costs at least six checks. The real text allows this observation only in the later protocol.

2. **PASS, trees and lower bounds.** Simulate repeated or determined answers for free. From each nonfinal position on the positive path, branch negative and then positive until a unique untested label remains. Only that partner saves a check. These arrows point forward and have one sink, hence form a tree. Alternatively, in any two matchings covered by the same message pick the earliest queried label whose partner differs. Its partner must still be ahead in both matchings, but this branch has only one last label. Thus at most one matching per symbol. For the later protocol take the first query negative. Its r possible partners require r distinct last labels. Sending the map or the partner respectively realizes both bounds. Independent randomness cannot improve the deterministic optimum on average. For certainty, intersect the probability-one events over the finite input set.

3. **PASS, optimization and endpoints.** A first negative with d later opposite labels has d equally weighted pair possibilities. Each response can save on at most one, so the two scaled costs are d−1 and λd+(d−q)₊. A tie may be skipped. No scored mass occurs for d=0. On [1,q] and [q,r] the lower envelope of two affine costs is concave separately. If f(q)=q−1 both slopes are one. Otherwise a=λq/(q−1)≤1 and the difference λr+r−q−a(r−1) equals (r−q)(1−a)≥0. The other branch r−1 also exceeds or equals a(r−1), so b≥a. At the first side count k the pair-count identity is r²−kb−k(2r−k−b)=(r−k)², including k=r at the start. The proposed order contributes (r−q)(r−1)+(r−1)(q−1)=(r−1)² and (r−q)² to the two hinge sums. For q=1 no request helps. For q=r a single chord suffices and the order has r−1 counts of r and r counts of one. This includes r=2. At λ=0 the excess is (1−q/r)². With full replies the stated strict decision rule asks with probability 1−1/r below the cutoff and zero at equality or above. This describes the displayed optimum, without implying uniqueness. At λ=0, q=r=2, gratuitous requests could raise that fraction from 1/2 to 1 without changing cost. The build threshold follows by subtracting the full-reply price optimum from (1−1/r)² and multiplying by T. Equality only breaks even.

4. **PASS, off-support answers.** Any pattern with at least two negatives is realized by making the positive runs distinct classes. With two untested labels either value of either label can still be completed. With one left, zero or one negatives force positive or negative respectively. Two or more leave both possible. A wrong or already seen partner can change the order alone. The code rotates its choice when asked in the free setting. It covers every feasible pattern through r=4 across all q and maps, including trials where no request occurs. It does not enumerate every possible dishonest protocol. Arbitrary reply safety follows from the stopping rule. Rotating full free replies lost 72 savings in 96 scored jobs at r=4.

5. **PASS, computational meaning.** Side orders suffice since labels are exchangeable before a negative. The log counts job trials, including repeats across prices and q. Tree generation removes the least available leaf of a Prüfer sequence, with the final two leaves joined. The count and maximum are consistent with that bijection. The program minimizes over side orders using the proved local cost and separately simulates the constructed policy. Its two cost branches compare asking and declining locally. I also checked forced always and never policies separately below. The 16 and 3 bits at r=8 count fixed-length replies only. No accounting for finding the map, indexing, observing the prefix or returning the query is implied. No novelty or practical recovery claim was assessed.

## Independent calculation

Scratch is `scratch/translate29/audit/checker/`. From the repository root run `python3 -B scratch/translate29/audit/checker/optimal.py`. This calculation uses no project imports, side-order formula or tree assumption. Enumerate vertex partitions and form all sign reports. At every query minimize the total path length over the surviving reports, charging twice the number of surviving scored pairs in half-check units. Zero-weight alternatives remain until the report is forced. On first failure compare declining with grouping surviving scored pairs into at most q reply classes and paying the price. Each group retains every feasible off-support completion. Grouping by pair suffices because the reader can identify the partner, and splitting one pair across messages cannot beat assigning it to its cheapest continuation. At r=4 the 16 equal-weight pairs give 239 half-checks total, hence 239/32−7=15/32. The positive control reaches the floor. Reducing the alphabet to two loses the predicted value.

```
partitions 4140 reports 248 equiprobable pairs 16
q 4 price 0 always bill 7 excess 0
q 3 price 1/2 optional bill 239/32 excess 15/32
q 2 price 1/2 optional bill 121/16 excess 9/16
q 3 price 1/2 never bill 121/16 excess 9/16
q 3 price 1/2 always bill 121/16 excess 9/16
```

`python3 -B scratch/translate29/audit/checker/extremes.py` used a remaining-side-count recursion for every registered r, q and price. Forced never cost (1−1/r)² extra and forced always cost λ+(1−q/r)² extra. Optional was no worse than either.

```
252 forced or optional policy cases passed
```

All three target runs exited zero with zero stderr bytes, errors and warnings. The first limit wrapper failed once before launching the target because macOS rejected the address-space limit. The replacement monitored elapsed time and resident memory. Both scratch forecasts hit. Exact replay follows.

```
trees 4 16 max maps 1
r q price excess 2 1 0 1/4
r q price excess 2 1 1/2 1/4
r q price excess 2 2 0 0
r q price excess 2 2 1/2 1/4
r 2 jobs 48 wrong replies extra 2 of 4 all patterns incl off-support 48
trees 6 1296 max maps 1
r q price excess 3 1 0 4/9
r q price excess 3 1 1/2 4/9
r q price excess 3 2 0 1/9
r q price excess 3 2 1/2 4/9
r q price excess 3 3 0 0
r q price excess 3 3 1/2 1/3
r 3 jobs 324 wrong replies extra 12 of 18 all patterns incl off-support 1044
r q price excess 4 1 0 9/16
r q price excess 4 1 1/2 9/16
r q price excess 4 2 0 1/4
r q price excess 4 2 1/2 9/16
r q price excess 4 3 0 1/16
r q price excess 4 3 1/2 15/32
r q price excess 4 4 0 0
r q price excess 4 4 1/2 3/8
r 4 jobs 2304 wrong replies extra 72 of 96 all patterns incl off-support 23808
r q price excess 5 1 0 16/25
r q price excess 5 1 1/2 16/25
r q price excess 5 2 0 9/25
r q price excess 5 2 1/2 16/25
r q price excess 5 3 0 4/25
r q price excess 5 3 1/2 14/25
r q price excess 5 4 0 1/25
r q price excess 5 4 1/2 23/50
r q price excess 5 5 0 0
r q price excess 5 5 1/2 2/5
r 5 jobs 18000 wrong replies extra 480 of 600 all patterns incl off-support 0
```
