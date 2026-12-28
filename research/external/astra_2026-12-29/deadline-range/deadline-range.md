# What an early answer can cost, even for two yes or no questions

Private AXIOM follow-up for Dimitar Vagalinski · 28 December 2026

**The case left open in [DETOUR §30(c)](/Users/overlord/Projects/AXIOM/research/foundations/H1/DETOUR.md#L19) at 1a976ecb.** Suppose F costs 51 checks, G costs 52, and both together cost 52. Requiring **F** by check 51 can raise the total from 52 to **103**. In the same example, requiring *either* answer by check 52 is free. The earlier [equal-cost result](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/private/shared-detour/deadline.md) had different premises.

## The exact range

The inputs are a known finite family of bit strings. One inspection reveals any chosen bit. The solver knows both questions, may adapt to observations, and must always be right. We minimize worst-case inspections. Computation is free. Write A and B for the minimum costs of F and G alone, C for both, and E for both with F guaranteed by inspection A. Take positive A and B.

The following elementary restrictions are sufficient as well as necessary, even for single-bit answers.

- max(A,B) ≤ C ≤ A+B.
- If C = A, then E = C.
- If C > A, then **every integer E from C to A+B** can occur for the same numerical A,B,C, on different problems.

The inequalities follow by retaining one answer, dropping the deadline, or doing the jobs in sequence. If C = A the best joint strategy meets the deadline automatically. The work is to exhibit every allowed combination.

## The small example

Take three freely chosen bits x,y,s. Two more inspectable bits report d = x AND s and e = y AND s. F asks whether exactly one of d and e is on. G asks whether at least one of x,y,s is on.

Inspecting x,y,s gives both answers. On all zeros, each free bit must be checked to rule out the corresponding single one, so G and both cost three. F costs two. Here is why the order matters.

**Clarification after independent review.** My first explanation jumped straight to all zeros. Start instead with s = 1, x = y = 0. Changing x alone changes F, and only x and d change among the inspectable entries. Changing y alone does the same for y and e. Answering F by check two therefore requires one of x,d and one of y,e. There is no room to check s. All answers to these checks are zero, so the exact same choices occur on the all-zero input.

Could the strategy use x instead of d? Change x to 1 while retaining s = 1 and y = 0. Its observations before choosing x stay identical. On this altered input F changes if either y or s is flipped. Thus across the whole path up to the answer F, we need one of y,e and one of s,d in addition to the chosen x. This counts any checks already made before x. Three checks would violate the deadline. The same applies to y. Hence the deadline forces d and e on all zeros. Those checks reveal nothing about the three single-one alternatives. All three of x,y,s must still be inspected for G. The total is five.

## General construction and proof

If C = A, use A free bits. F asks whether exactly one is on. G asks whether at least one of the first B is on. Single changes at all zeros give the lower bounds, and reading the relevant bits attains them.

Otherwise put k = A+B−C, h = A−k and p = E−C. Then 0 ≤ p ≤ k < B and h ≥ 0. Give the solver B free bits X₁,…,X_B and h more free bits U. For i from 1 to p include an additional bit Dᵢ = Xᵢ AND X_B. The final switch X_B lies outside the first k positions.

- F asks whether exactly one of the following A bits is on. Take the p bits Dᵢ, then Xᵢ for p < i ≤ k, then all h bits U.
- G asks whether any X is on.

The stated costs are upper bounds. Read F's A entries for F, all B entries X for G, or all B+h = C free bits for both. After F's A checks, k−p of the X bits have been read directly. Reading the others gives a total A+B−(k−p) = C+p = E.

**Lower bounds.** Follow the input with every bit zero. Each single X change flips G without changing any D. Each single U change flips F. For G one therefore needs all B original X bits and for both all B+h original bits.

For F alone each U must be checked, each ordinary Xᵢ with p < i ≤ k must be checked, and for each i ≤ p one must inspect Xᵢ or Dᵢ or the switch. To conclude that A checks are necessary, consider instead the input with X_B = 1 and all other bits zero. On this input each of the k positions must be covered, as must every U, by single changes. Thus F costs A.

**Why a deadline forces the D bits.** On that switch-on input the A necessary checks leave no room to inspect the switch itself. Every check made there returns zero. The same path is therefore followed on all zeros until F is determined, with one check for each position and each U.

Suppose that path reads Xᵢ instead of Dᵢ for i ≤ p. Change just Xᵢ to 1 on the switch-on input. Up to the query Xᵢ, all earlier observations are unchanged. This input now has exactly one on in F. Changing any other position or U makes two, so all A−1 remaining positions must still be covered somewhere along the path. Switching X_B off also changes F. To distinguish that change, the solver needs X_B or Dᵢ, since the other D bits stay zero. Counting Xᵢ itself requires at least A+1 inspections for F, a contradiction. Thus all p dedicated checks Dᵢ are forced on all zeros, in addition to the C free bits needed for both. This proves E ≥ C+p.

In particular for **every** A < B we can take C = B and E = A+B. The deadline then consumes the entire possible saving, even if B = A+1. These examples use constraints among the available entries. They do not settle the analogous question when every inspectable bit is independent.

## Checks and boundaries

[check.py](check.py) enumerates legal input rows and all adaptive next choices, minimizing the worst case with and without the first deadline. [The log](check.log) covers all 33 allowed tuples with A,B in {1,2,3}. Replacing “exactly one” with “at least one” in the small example lowers E to four, as it should. For that modified case query x first. If x is on, read s. Otherwise read e, then y and s if needed. The earlier AND/OR and disjoint examples are controls. The 51,52 example follows from the proof, not a large run.

The rules charge for observations only. They assume the relation is known and do not price search for a suitable representation. This is an elementary model result and makes no claim to historical priority.
