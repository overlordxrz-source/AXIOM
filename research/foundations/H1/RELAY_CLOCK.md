# The same method need not mean the same clock

Exploratory deduction after [RELAY](RELAY.md). The search assigned the exponential method to both equations below. A human selected this pair from the output. Both examples occur in [Chasnov, Applications, equations 2 and 8](https://math.libretexts.org/Bookshelves/Differential_Equations/Differential_Equations_%28Chasnov%29/03%3A_First-Order_ODEs/3.04%3A_Applications), local document 30976 at character offsets 1457 and 7696. They are different applications in one source. They do not establish independent retrieval.

## Savings and falling motion

Use r > 0 for interest, d > 0 for continuous deposits, m > 0 for mass, b > 0 for linear drag and g > 0 for gravity. Distinguish the two different constants printed as k. Take a zero starting balance and release from rest. Upward velocity is positive.

    S' = r S + d,         A = 1 + r S/d,      A' = r A.
    v' = −g − bv/m,       B = 1 + bv/(mg),    B' = −(b/m) B.

Both normalized variables start at one. Compare at equal dimensionless times r t_s = (b/m) t_v. Then A B = 1. Whenever the balance equals one deposit rate divided by the interest rate, the falling object at the corresponding stage has reached half its terminal speed. More generally, a balance of n such units corresponds to fraction n/(1+n) of terminal speed. This follows by differentiating the product in the common dimensionless time, with no numerical fit.

At **equal physical durations** in consistent units this reciprocal prediction requires r=b/m. Otherwise the product has derivative (r−b/m)AB, which is already nonzero at zero. Thus the same two formulas can yield a valid or invalid prediction depending on what the question requires the map to preserve.

## Exact price of insisting on the same duration

Fix positive real rates. Require nonconstant rational observations U(A), V(B), both finite at 1, equal along these paths on a time interval from zero. This condition is stronger than both using the same solver. Such observations exist exactly when r/(b/m) = p/q is rational in lowest positive terms. Minimum respective rational degrees are q and p, attained together by U(A)=A^q, V(B)=B^(−p).

To see necessity, write h=b/m and B=A^(−h/r). For irrational h/r clear denominators of the proposed equality. The bivariate polynomial obtained is nonzero since it compares nonconstant functions in independent variables. Distinct monomials become exponentials with distinct exponents ir−jh for nonnegative integers i,j. They are linearly independent on an interval by differentiating at zero and using the Vandermonde determinant. Contradiction.

For r/h=p/q let z=exp(rt/p), so A=z^p and B=z^(−q). Two rational functions agreeing on this interval of z agree identically. Substitution of z^p multiplies rational degree by p, since coprime polynomials stay coprime by Bézout. Inversion preserves degree, so p deg U = q deg V. Coprimality yields the bounds. The displayed pair attains them.

This counts degree of a shared observation. It does not charge for evaluating it, require a globally invertible state map, or forbid irrational-power observations in other models. The registered fixed-clock search itself classified individual equations, not pairs.
