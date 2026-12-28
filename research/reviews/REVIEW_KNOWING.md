# Review of KNOWING.md (fresh reviewer, 28 December 2026)
**Verdict: established with caveats.** Theorems 4, 5, 6 are correct. Two sentences around them are too strong. For AXIOM: **point 2 is refuted**, point 3 overstated, point 1 mostly the triviality. Own programs, proof, logs: `scratch/review_knowing/` (only t5 calls the author's code).

|statement|verdict|reason|
|---|---|---|
|Theorem 4a|PASS|Proof complete.|
|Theorem 4b, min(s, m+1)|PASS, not sharp|m+1 is never reached; see below.|
|"So:" sentence|PASS|"At most m dimensions" says little: m+1 vectors never need more than m+1.|
|Four facts, "three links force a fourth"|PASS|Say "*a* smallest pattern": 40 patterns on four facts have no map, in four shapes. Which fourth link (13, 24 or 14) stays open.|
|Theorem 5|PASS|Constants, number of maps, ∞ right. Missing reason for nestedness: G_j costs ≤ (m+1)^(j+1), so it lies in G_(j+1).|
|2^(c·m³), 2^C(m, m/2), 2,300 against 184,756|PASS|Rests on Nelson's bound (recalled, not re-read).|
|"any such world however large ... a few times m³ bits"|**FAIL as worded**|With one fact, h can be any number H: about log log H bits even up to a constant factor. The *prices* do not fit.|
|Foretelling from examples|PARTIAL|The bound is right for independent examples, with probability 1 − δ (both unsaid). But a label "helped" is a price of q given K: somebody solved it. "Without solving it" is not achieved.|
|Three limits|PASS|"Needed" means "of that order" for fixed ε. The pattern missing one middle set has a map (tested, 6 facts).|
|Theorem 6|PASS|Complete.|
|Checks|PASS|"1,067 pairs" are pairs *times shared fact*, only at levels without a map.|

## Is m+1 ever reached? No
- **Factor m, elementary.** Without a map F is not "all nonempty sets", so G contains a *nonempty* L outside F. Modulo L at most m dimensions remain, so m plans suffice.
- **Factor 4, for every m** (own proof, `factor4_proof.txt`, **not reviewed**; uses theorems of Seymour, Tutte, Lehman from memory). If F is no matroid port, 3 is enough (Seymour's forbidden minors). If it is one without real vectors: were nothing outside F reachable with four plans, the plans' sums would satisfy Tutte's condition and give real vectors.
- **4 is reached:** facts a, b, c, a', b', c'; helpful abc, ab'c', a'bc', a'b'c; readings q + the three facts. Outside: 4 or ∞; with prices doubled, 8. Up to five facts the best constant is 3.

## Own numbers
- Patterns with a map, counted by forbidden minors: 4, 18, 126, 1,630, as the author. On 6 facts both tests agree 48,976 times of 48,976.
- About 68,000 weighted patterns (4 to 8 facts): something outside gets through with 2, 3 or 4 plans, or never. Control without the premise: 7.
- 37,632 worlds by lot (3 to 5 facts, some in no reading; private unknowns; smallest price above 1 in 9,693): 1,098 levels without a map, 4b never broken; Theorem 6: 28,441 pairs, none broken. (My first run showed breaks: my own bug, log kept.)
- **Sharper Theorem 5,** no violation there: build G_a from the plans of *all* sets of price ≤ a; h''(K) = (m+1)·(least a with K in G_a). Then h ≤ h'' ≤ (m+1)·h with **at most m+1 different maps, whatever H**. For even m no chain does better than m−1: readings q + x_i + x_(i+1); every map with all links and no set of price ∞ contains {1, m}, which costs m−1.
- Replays: three logs identical except for seconds (arguments `4 3000 1`, `5 1 1`; missing in the note).

## "What it says for AXIOM"
**Point 1: little more than the triviality.** That "helps at all" (h < ∞) has a map is trivial in a linear world. New is only the step to a finite threshold; in my worlds a gap above m+1 with *finite* prices outside occurred at 46 of 58,291 levels, with ∞ outside at 16,389. The space also belongs to **one** question. A common one for k questions exists if all have gaps above m+k (span of all their plans); add that step.

**Point 2: refuted.** Stay linear, but let facts 2 and 3 be two numbers each: readings q + x₁ + x₂, q + x₂' + x₃, q + x₃' + x₄. Then 12, 23, 34 cost 1, sets without them ∞: no map, infinite gap, nothing chained. With a fresh number per smallest set *every* pattern occurs (165 on four facts tested). The law rests on **a fact being one number**; natural "facts" rarely are.
*World between the two:* facts of b numbers. b = 1 is this world, large b behaves like F011. Measure the examples needed as b grows.

**Point 3: follows for prices only.** Theorem 5 fixes *how dear*, not *which way is best*. "Same maps, same prices" is circular: the maps are built from prices and plans. For VC the maps must be found without them.

## Wording proposed
1. "Each map fits into c·m³ bits, m+1 maps suffice; the prices at which they change come on top."
2. Foretelling: "independent examples, probability 1 − δ; each label costs somebody a solution".
3. Point 2: "The law needs facts that are single numbers. With larger facts any pattern can occur even in a linear world. Whether subtracting matters as well is open."
4. Point 3: "How dear q is, given what is known, ..."
5. Limits: "m is proved; 4 claimed, awaiting review; not below 4."
