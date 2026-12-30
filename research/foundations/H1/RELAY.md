# Which rational coordinate makes an old law usable?

[Registration](../../preregistrations/RELAY.md) · [Code](../../../experiments/RELAY/maps.py) · [Evidence](../../../results/RELAY/READING.md)

A quantity may move unevenly while some function of it moves at constant speed or at a constant percentage rate. Which function? Can we rule out both, and what is the least work needed to enter such a representation?

## Scope and prior work

Consider x' = F(x) ≠ 0 as a rational function over K, the rationals with any finite list of independent constant parameters adjoined. Keep time fixed. Seek a nonconstant rational H over K with

    F H_x = 1                  (line)
    F H_x = c H,  0 ≠ c ∈ K    (exponential).

Any nonzero constant velocity can be rescaled to one for free. A map need only be invertible locally at the evaluation point. It may merge states globally. Exclude singularities, equilibria and points where the inverse branch fails. Formal identities hold for generic parameters. Specializing parameters can change the answer.

This distinction is classical. See [Noordman, van der Put and Top, §2, exact and exponential types](https://www.math.rug.nl/~top/AutonomDiffEqs.pdf#page=2) for the broader differential-form formulation. We restrict coefficients to K and give the elementary decision and cost arguments used here. No historical priority claim.

## Exact decision and minimum degree

Write 1/F = P/Q in lowest terms over K. The degree of H is the maximum degree of its reduced numerator and denominator.

**Line.** Write D = gcd(Q,Q'). A rational primitive H of P/Q exists exactly when H=N/D solves

    (N'D − ND') Q = P D²,
    deg N ≤ deg D + max(0, deg P − deg Q + 1).

At a finite pole of H of order k the derivative has order k+1, in characteristic zero. It has no other finite poles. Hence the reduced denominator is D up to scale if the primitive exists. Comparing polynomial parts at infinity gives the numerator bound. Solve the resulting coefficient equations over K. A solution is sufficient by substitution. Any two solutions differ by a constant and all have the same rational degree, since adding a constant never changes the degree of a nonconstant rational function.

**Exponential.** Factor Q over K into distinct monic irreducibles g_i with multiplicities. Existence is equivalent to all of the following.

1. P/Q is strictly proper and Q is square-free.
2. On each g_i there is a scalar r_i in K with P ≡ r_i Q' modulo g_i.
3. All ratios r_i/r_1 are rational numbers, independent of parameters.

Indeed H = b ∏ g_i^e_i up to factors outside this list. Its logarithmic derivative is a sum of integer multiples of g'/g. No extraneous irreducible factor can occur with nonzero exponent, since it would introduce a pole. Thus cP/Q = H_x/H requires simple poles, no polynomial part, and e_i = c r_i nonzero integers. This proves necessity, including commensurability. Conversely the congruences give P/Q = Σ r_i g_i'/g_i by reduction at every factor and strict properness. Use the smallest positive integer L clearing the denominators of the ratios, set e_i=L r_i/r_1 and c=L/r_1. This gives a map, unique up to nonzero scale, inversion and taking powers in the following sense. The vector e is primitive since any common divisor would reduce L. Every integer vector on this rational line is an integer multiple of e. Hence the smallest possible rational degree is

    max( Σ_{e_i>0} e_i deg g_i,   Σ_{e_i<0} (−e_i) deg g_i ).

Only powers ±1 achieve it, up to scale. The two donor classes are disjoint, since a rational derivative has no simple poles and a nonzero logarithmic derivative of a nonconstant rational function has at least one. None of these exclusions preclude separation of variables, irrational maps or a change of time.

## A sign can change the answer

Use the identical prompt “Solve the autonomous quadratic law” in both cases. For x' = x² − 1 the coordinate (x−1)/(x+1) grows at rate 2. For x' = x² + 1 the time form has simple poles, excluding a rational primitive. Modulo x²+1, the constant 1 is not a scalar multiple of 2x. So neither donor works over K = Q. The second equation is still separable. The plus-sign foil is constructed and cannot count as a rejection on the library sample.

## A price for entering the representation (post-scan deduction)

Take a straight-line arithmetic program with x, constants and arbitrary linear combinations free. Charge one for each multiplication or division of computed quantities. Require the exact rational identity, allowing removable exceptions. Count only evaluation of a valid forward coordinate, excluding search, inverse, branch selection and time evolution.

For m ≥ 0 let N = 2^m and

    F(x) = x(x−1) / ((N+1)x−N).

**The cheapest entry into either donor costs exactly m+1.** The time form is N/x + 1/(x−1), so a line is excluded. The primitive exponent vector (N,1) forces minimum degree N+1. Repeated squaring and a final multiplication evaluate x^N(x−1) in m+1 gates. To prove necessity, after k gates maintain a common denominator and numerators of degrees at most 2^k for all stored values. Initially use denominator 1. Linear combinations preserve it. For multiplication of A/D and B/D take denominator D² and numerator AB. For their quotient take denominator BD and numerator AD, where B is not identically zero. Rescale old numerators accordingly. Degrees at most double, even with unlimited reuse. Cancellation cannot increase degree, proving the bound.

The vector field itself takes at most two charged operations at every m. A short equation can hide an arbitrarily expensive exact rational coordinate even with the best of these two donor choices. This is a cost for a restricted representation class, not a lower bound for solving the initial value problem by any means.
