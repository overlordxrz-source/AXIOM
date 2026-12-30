# Minimum rational degree for the other three planar cases

Post hoc supplement to [KEEP, §§3–6](KEEP.md). The seven two-state systems without extra letters in [the follow-up](../../../results/KEEP/ratio.log) include a spurious Fourier parse. For the other six, degree means the larger total degree of a reduced numerator and denominator. Ask for nonconstant rational functions of the states alone that are conserved identically by the printed field wherever defined. Special trajectories and changes of domain are separate questions.

| arXiv source and equation | Minimum | Dictionary result |
|---|---:|---:|
| 2402.09842 (89) | 2 | 4 |
| 2402.09842 (116) | 4 | 4 |
| 2402.09842 (119) | 4 | 4 |
| 2208.13306 (21) | 4 | 4 |
| 2208.13306 (22) | 4 | 4 |
| 2210.06119 (7) | No such rational function | No hit |

The first three rows follow from KEEP §§3 and 6. The table counts a rational function with poles on a particular trajectory as a field identity. It may be useless on that trajectory. See the [source caveats](../../../results/KEEP/READING.md).

## Each game mode separately

For [the two systems](https://arxiv.org/abs/2208.13306) in KEEP §4 set A=x^a(1−x)^(4−a), B=y(1−y), a=1 or 3. The conserved H=A/B has degree four. To show minimality over the complex numbers, embed the rational function field in C(t)((x)) by mapping y to the formal series with zero constant term satisfying y(1−y)=A/t. This exists by coefficient recursion, since at each positive order the new coefficient occurs with multiplier one. H maps to t, so the two images generate a field containing the independent x and t. The map is injective.

Under this substitution the vector field acts as x(1−x)(2y−1) times formal differentiation in x at fixed t. The action agrees on x, and differentiating H=t gives the correct action on y because the partial derivative of H with respect to y is nonzero as a rational function. The multiplier is nonzero. Its constants in the Laurent field are exactly C(t) by characteristic zero. Pulling back, every rational invariant is a rational function of H. A composition of univariate degree m with H has degree 4m. Indeed the coprime homogeneous numerator and denominator of degree m, evaluated at A and B, have no common factor by splitting into linear forms as in KEEP §3. At least one contains a pure A^m term of degree 4m, too large for any of the other terms to cancel. The real H attains this bound at m=1.

## The remaining miss

The independent KEEP reviewer proposed the lowest-order argument in [their review](../../reviews/REVIEW_KEEP.md). Here is a polynomial version. For [arXiv:2210.06119, equation (7)](https://arxiv.org/abs/2210.06119), y′=−yz and z′=1−yz in the paper's rescaled subsystem. Put u=z−y. Then Du=1, Dy=−y(y+u). For a nonzero invariant write R=y^m A(u,y)/B(u,y), with integer m and both A(u,0) and B(u,0) nonzero polynomials. Its zero logarithmic derivative is

    0 = −m(y+u) + DA/A − DB/B.

Evaluate this rational identity at y=0 over C(u), where the last two denominators are nonzero. Then h=A(u,0)/B(u,0) satisfies h′/h=mu (m times u). A rational logarithmic derivative tends to zero at infinity. Therefore m=0 and h is a constant c. If R−c were nonzero it would be another invariant, now having strictly positive order in y, contradicting the same argument. There is no nonconstant rational first integral of this subsystem. This does not preclude the nonrational solution supplied by the authors.

This exhausts the six field identities by individual proofs. It does not certify completeness of the denominator search for future cases.
