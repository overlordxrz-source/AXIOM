# When the set of required states reverses the winner

[Registration](../../preregistrations/CHART.md) · [Lean scope](../../../formal/VC/README.md) · [KEEP §§2,6](KEEP.md) · [source for equation (89)](https://arxiv.org/abs/2402.09842)

## Claim and scope

For equation (89), the cheapest single rational conserved quantity depends on where it must be readable. Cost is the maximum total degree of the reduced numerator and denominator. Require a real rational function H, nonconstant in the function field, with derivative along the field identically zero as a rational identity. Its reduced denominator must be nonzero everywhere on a specified set S. Even for a finite S we require the identity, not merely agreement on S. We permit choosing a different formula for each S, never switching formulas within S.

Write x′=f=1−x²−2xy+y² and y′=g=1+x²−2xy−y². Set A=x²+y²−1, B=x−y. Their common zeros E are (a,a) with a=±1/√2, exactly the equilibria by the complex equation below. Compare to the alternative field (f,−g) on identical S.

| Required set S | (f,g) minimum | (f,−g) minimum |
|---|---:|---:|
| Avoids E and misses a direction [A:B], including every finite set avoiding E | 2 | 3 |
| Avoids E and hits every direction, including the whole plane minus E | 4 | 3 |
| Contains even one point of E | impossible | 3 |

The first column of costs is the CHART result. The alternative column and the reversal are a follow-up using the previously reviewed [KEEP §6](KEEP.md). There the alternative has minimum rational degree three already as an identity, attained by a polynomial, so its price cannot change. Concretely, the imaginary part of (1+i)z+(−1+i)z³/3 has zero derivative along the alternative field because the product of its complex derivative and z′ is real.

## Why this list is exhaustive

Let D be the derivative along (f,g). Direct expansion gives DA=−2(x+y)A and DB=−2(x+y)B. To rule out unrelated cheaper answers, work over C with independent z=x+iy and w=x−iy. Put α=(1+i)/√2, β=(1−i)/√2. Then

    Dz = (−1+i)(z²−i),     Dw = (−1−i)(w²+i).
    U = (z−α)/(z+α),       V = (w−β)/(w+β).
    DU = −2√2 U,           DV = −2√2 V.

These are invertible fractional linear changes in separate variables. Hence C(x,y)=C(T,U), T=U/V. Holding T fixed, D acts as −2√2 U times differentiation with respect to U. Its constants are C(T). Indeed, for a nonzero reduced fraction with derivative zero the numerator divides its derivative and so does the denominator. Both must be constant in U in characteristic zero.

Expansion gives T=(A−i√2 B)/(A+i√2 B), so C(T)=C(A/B). Real invariants are exactly R(A/B) for one-variable real rational R. Conjugate the coefficients fixing x,y and use uniqueness of the reduced expression with monic denominator in the transcendental variable A/B.

For R of degree m≥1 homogenize its coprime numerator and denominator to degree m, obtaining P,Q. No common factor occurs at infinity because at least one had degree m. Substitution P(A,B), Q(A,B) preserves coprimality. Over C the forms split into linear factors. A common irreducible factor after substitution would divide two independent linear combinations of A and B, hence both A and B, impossible since A(x,x)=2x²−1 is not identically zero. At least one form contains a pure first-variable power of degree m. After substitution its top degree 2m cannot cancel against any term containing B. Thus the exact cost is 2m. Both forms vanish on E, ruling out any reduced denominator there.

Even a continuous repair from a full neighborhood is impossible. The Jacobian determinant of (A,B) is −2(x+y), nonzero at either equilibrium. By local invertibility approach along (A,B)=(rt,t) for two finite real r where R is finite with distinct values. The limits differ.

## Which denominators work

For S avoiding E, a linear denominator cA+dB, with (c,d) nonzero, vanishes precisely on direction [−d:c]. Missing any direction therefore gives cost two by taking that denominator and an independent linear numerator. Finite sets miss a direction since the real projective line is infinite. If S covers all directions, degree two is impossible. Degree three cannot occur by the exact degree formula. The invariant A²/(A²+B²) achieves four. Its values at (0,0) and (1,0) are 1 and 0. The earlier search result B²/(A²+2B²) is also optimal under this requirement.

Already the line (x,y)=(t,−t) avoids E and covers every direction. There A=2t²−1, B=2t. Take t=0 for [1:0]. For any finite slope r=A/B take t=(r+√(r²+2))/2, which is positive and satisfies 2t²−1=2rt. This gives a concrete test against a proposed fixed denominator. For example B fails at the origin and A fails at (1,0), while A+B survives both and fails at t=(−1+√3)/2.

No fixed finite list of nonsingular sample points can detect the obstruction for **all** candidates. This does not preclude finding a counterexample after seeing a particular candidate. The comparison concerns degree only. It does not count operations, measure search effort, identify the true dynamics by simplicity, or require H to distinguish every direction. In fact the degree-four witness merges slopes r and −r. Requiring a faithful encoding or allowing multiple formulas would change the problem.
