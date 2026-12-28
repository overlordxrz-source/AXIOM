# The cost of insisting on F first tells us almost nothing about insisting on G first

Private follow-up for Dimitar Vagalinski · 28 December 2026

**Example.** In one and the same puzzle, F and G each need 51 checks on their own. Solving both needs 52. Requiring F by check 51 drives the total to 102. Requiring G by check 51 instead leaves it at 52. Only the deadline changes. The input family, the available information and the two questions are identical.

## Statement

Use the [one-deadline model](deadline-range.md). Inputs come from a known finite family of bit strings with possible constraints. The questions have unique yes or no answers. Charge one per inspected bit. Strategies can adapt, planning is free, and the solver must be correct every time. Both questions are known from the start.

Let A and B be their positive individual worst-case optima. Let C be the best worst-case total for both. Let E_F and E_G be the corresponding totals under two alternative deadlines. The first requires F by check A and the second requires G by check B. Each run has just one deadline, and the solver can use a different strategy for each.

**All possible integer costs are exactly these.**

- max(A,B) ≤ C ≤ A+B.
- Each of E_F and E_G lies between C and A+B.
- If C = A then E_F = C. If C = B then E_G = C.

There are no further restrictions on these five numbers. Thus if C exceeds both individual costs, either deadline can separately lose any amount of the available saving, independently of the cost of the other deadline. This concerns the possible choices of parameters, without assuming any probability distribution.

## Construction

Necessity follows by dropping requirements, running the individual strategies in sequence, or observing that any deadline equal to C is already satisfied. When C = max(A,B), apply the one-deadline construction to whichever deadline is not automatic, exchanging names if needed. If both are automatic, that construction already gives both answers in time.

For C > max(A,B), put

    k = A+B−C,     h = A−k,     l = B−k,
    p = E_F−C,     q = E_G−C.

Then h,l ≥ 1 and 0 ≤ p,q ≤ k. Take three freely varying lists of bits X, U, V of lengths k, h, l. The inspectable positions are these C bits plus the following two lists of additional bits.

    Dᵢ = Xᵢ AND V₁     for 1 ≤ i ≤ p
    Rᵢ = Xᵢ AND U₁     for 1 ≤ i ≤ q

For computing the answers, let Y be X with its first p entries replaced by D. Let Z be X with its first q entries replaced by R. Write one(L) for the truth of “exactly one entry in L is on,” false for the empty list.

    F asks whether one(Y) and one(U) differ.
    G asks whether one(Z) and one(V) differ.

**Upper bounds.** Reading Y and U means inspecting A bits. To finish G, get V and the p still missing X entries. This costs C+p in total. Reading Z and V first gives the other bound C+q in the same way. All C free inputs give both answers.

## Why no adaptive solver can improve these totals

Fix a strategy. If a legal alternative input changes an answer, the inspected positions through the time that answer is given must include a position differing on the alternative. Otherwise every choice and answer through that time would be identical.

**The individual and joint costs.** Use the input with U₁ = V₁ = 1 and all other free entries zero. For F, flipping any single U bit changes F and no other inspectable position besides that bit, since X is zero. Flipping any Xᵢ changes F and can change only the positions Xᵢ, Dᵢ, Rᵢ that exist at index i. Thus A checks are necessary, one for each U and one for each of the k indices. For G the argument exchanges U and V. Together the requirements force at least C checks.

**What an F deadline forces.** On this input the first A checks must be exactly the positions just described, one per requirement. They include no V. We show that for every i ≤ p the required check at i must be Dᵢ.

1. If an Rᵢ is inspected, U₁ must have been inspected earlier. Otherwise set U₁ to 0 while leaving V₁ at 1 and X at zero. The same observations are obtained up to and including that Rᵢ. Here F still needs all U and one check per index, but Rᵢ cannot serve at i because flipping Xᵢ leaves Rᵢ zero. That extra check would violate the deadline.
2. Suppose the selected position at some i ≤ p is Xᵢ or Rᵢ. Turn on Xᵢ in the original input. The history is unchanged until that selected inspection, since no other position at i was previously inspected. Now F depends on every other X index and every U bit, as flipping any of them changes one of the two exactly-one tests. It also depends on V₁, whose change can be seen only at V₁ or Dᵢ.
3. Count all checks on this altered input through the first answer F, including earlier ones. There are k−1 other X indices, h private U requirements and one check at V₁ or Dᵢ. Those requirements are disjoint. The only possible double use of the already selected Xᵢ or Rᵢ is that Rᵢ might reveal a change in U₁. But if Rᵢ was selected, step 1 already forced a separate U₁ check earlier. If Xᵢ was selected, it reveals no change in U₁. So the selected inspection is extra, giving at least (k−1)+h+1+1 = A+1 checks. This contradiction proves the claim.

Finally set V₁ to 0 in the original input, keeping U₁ = 1 and X all zero. The first A inspections and their answers stay identical, including all p forced D inspections. To answer G on this input the solver must check every V and, for each index i, Xᵢ or the corresponding Rᵢ if available. Flipping Xᵢ changes G and cannot change Dᵢ when V₁ = 0. Together with the h inspected U bits and p forced D bits this requires l+k+h+p = C+p checks. Symmetry gives C+q for the alternative G deadline. The worst inputs can be different.

## Evidence and scope

For the opening example, k = 50, h = l = 1, p = 50, q = 0. The calculation is by proof. [both.py](both.py) evaluates each deadline on the same input rows using the exact solver in [check.py](check.py). [The log](both.log) covers all 51 possible five-number combinations with A,B in {1,2,3}, plus duplicate and reversal controls. These examples exploit constraints on the additional inspectable bits. They do not prove this range when all inspected entries can vary freely. The cost of discovering an unknown link remains unpriced. No claim of historical priority.
