# Review of DETOUR.md (28 December 2026)
Fresh reviewer; own programs and logs in `scratch/review_detour/`.

**Overall: established with caveats.** Section 0 and Theorems 29 to 31 stand, with two edge cases. 32(b) is correct mathematics, but 32(c) and "What it says" 3 and 4 claim more than it shows.

## Statements
- **Section 0: PASS.** I proved Astra's steps 1 to 4 and the corollary myself. My kernel program matches all 7 rows (r = 2, 3) and r = 4, J = 5. Her check.py replays byte-identical. Her sums are INTERACTING point 4 (k = 2) only at J = r + 1. "Maximum penalty" needs equal prices: with A < B the penalty reaches A.
- **29: PASS.** The consistent set is x₀ + {δ : Lδ = 0, δ_S = 0}. So F is settled iff F ∈ rowspace L + span e_S, over any field. Hence D = N, also for groups and for E_F (on every branch the first A reads must settle F). Already said for readings in INTERACTING.
- **30(a): PASS for non-constant G.** "P_F ≤ B − 1" fails at B = 0. Compact form: P_F ≤ min(A, B − 1).
- **30(b): PASS for non-constant F.** It fails at A = 0; the rank count is right.
- **30(c): PASS.** Mine: the minimal supports settling F are p, z and q ∪ (z minus one), and after p, G needs min(b, J − 1). Computed (3,4,4), (4,3,5), (3,5,5): 2. AND-OR: my own adversary argument and minimax give E_F = 3, 6, 9 for a = 1, 2, 3.
- **30(d): PASS.** The A = 1 proof is right. 3 bits: P = 0 for all 64,516 pairs. **4 bits, exhaustive up to symmetry** (221 NPN representatives × 65,534 g): P ≤ 1, positive only when the insisted question costs 2, never above min(A,B) − 1.
- **31: PASS.** a_k ≤ C − dim(span R ∩ span S*) ≤ C − rank, and point 4's questions are independent. My greedy, all orders and choices: (k,r) = (3,2): 4 against 6 in all 42 runs; (3,3): 5 against 9; (4,2): 5 against 8; random bundle worlds: 630 runs above C, none above the bound.
- **32(a): PASS** in the worlds named. Wording: the loss stays below *both* prices, so it needs two dear questions.
- **32(b): PASS as mathematics.** My induction proves the lemma when a is a free bit independent of the rest. **It is refuted under a promise tying them** (a = x: D(a ∧ x) = 1, not 2). Computed for all φ with m = 2, 3, 4: 0 mismatches. The 2^m bound (evasiveness of OR), the SAT reduction and 3ⁿ·n are classical.
- **32(c): FAIL as read.**
  1. The saving is collected without being discovered. Reading a and then answering g costs C for every φ (P_F = 0 for all 65,536).
  2. The 2^m reads decide whether g is constant, which is g's *own* price, not a relation.
  3. "T·s > λ·W" is bookkeeping.

  **A gadget that does show it:** a description w ∈ {0,1}^N; entries b, c, d; promise d = b ∧ c iff w ≠ 0; F = d, G = b ∨ c. A = 1 and B = 2 for any w; C = 2 if w ≠ 0, otherwise 3; greedy pays 3. Collecting the saving needs proof that w ≠ 0, which takes N reads in the worst case.

## "What it says"
1. "Systematically": by force in built families only; by lot it is rare (INTERACTING 5: 1 in 1,800; free 4 bits: 816 in 14.5M representative pairs).
2. Fine, but "waste lies entirely in the earlier answers" is bookkeeping (in AND-OR the last answer costs C).
3. The price-1 rule needs "linear or free"; it fails under a promise (AND-OR). "Invisible" should read "invisible, yet collected anyway".
4. "Exponentially" is measured against the instance; against the description the cost is linear. Use the w-gadget. The VC sentence is already on file (ONLINE 3, INTERACTING 5).

## SHARED_WORK, 22:00 correction: PASS, one wording change
The three conditions follow from the identity, and the switch and AND-OR numbers recompute. But the struck clause said "**every** route for f has an untouched end", and that premise **never holds** for non-constant f and g: follow a best tree for g first, and g is cheaper at every leaf. Computed: 0 of 64,516 3-bit pairs, 0 of 3.9M sampled 4-bit pairs. So the clause was empty, not wrong. The sums refute only "every *best* route". Reword "wrong both ways". The first struck clause is exact if the detour is counted per leaf.

## Replay
detour.py replays byte-identical (19.7 s, empty stderr). Its random linear worlds give only zero penalties, so they do not test 30(b).
