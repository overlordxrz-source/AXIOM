# When the simpler conserved quantity points the wrong way

[KEEP](../../preregistrations/KEEP.md) · [post hoc KEEP_RATIO](../../preregistrations/KEEP_RATIO.md) · [results](../../../results/KEEP/READING.md)

A conserved quantity H has zero derivative along a vector field. An easy way of scoring a candidate model is to ask how simple such a quantity can be. On a whole family this rule systematically selects the wrong sign.

## 1. What a cancellation can tell us

Write D H = Σ F_j ∂H/∂x_j for the derivative under x′=F. For polynomial H, F with unspecified extra inputs, we require the polynomial identity D H=0 for all states and all input values. All claims about rational H restrict to the open set where it is defined. Given H, changing the sign of a component with F_j and ∂H/∂x_j both nonzero as polynomials breaks that identity. The change is −2 F_j ∂H/∂x_j. Likewise, leaving the derivative for that state unrestricted makes universal conservation impossible for this H. For one observed nonzero derivative alone and the rest unrestricted, H would have to be independent of all missing states, then independent of the last one as well.

Knowing only that **some** H exists is much weaker. For x′=y, y′=−x the sum of squares is constant. Switching the second sign preserves the difference of squares. Even the same list of monomials can support both signs.

## 2. Systematic reversal

**Proposition.** Let p be any complex polynomial of degree d≥2, z=x+iy and p(z)=f(x,y)+i g(x,y) with real f,g. On the real plane:

- The true flow x′=f, y′=g admits no nonconstant real polynomial first integral of any degree.
- The alternative x′=f, y′=−g has minimum polynomial first-integral degree exactly d+1.

This predicts a strictly wrong sign whenever a rule selects the smaller polynomial degree with sufficient search depth and no other information. For a search over rational coefficients assume the real and imaginary coefficients of p are rational.

**Proof.** Complexify using independent coordinates z=x+iy and w=x−iy. This invertible linear change preserves total degree. Let p* denote the coefficient conjugate. For the true flow the operator becomes p(z)∂z+p*(w)∂w. If H has positive z-degree m, the coefficient of z^(m+d−1) in its derivative is m times the leading coefficient of p times the leading z-coefficient of H. The second summand has z-degree at most m. Thus any polynomial in the kernel is independent of z, then constant by the w equation.

For the alternative, let P be a polynomial primitive of p. Along the flow dP/dt=p(z) conjugate(p(z)), a real number. Hence Im P is conserved and has degree d+1. For the lower bound f and g are relatively prime, since a common factor after complexification would divide both p(z) and p*(w), which depend on different indeterminates. From f H_x=g H_y we see that g divides H_x and f divides H_y. Both f and g have degree d and a nonconstant solution needs a nonzero partial, so degree at least d+1 is necessary. ∎

The three wrong calls in the experiment are from [the same paper](https://arxiv.org/abs/2402.09842), local equations (89), (116) and (119). Its authors explicitly give the complex ODEs. In order, p(z) is 1+i+(−1+i)z², (z−2)³ and (z−i)³. The theorem explains the errors after the fact. These are three examples from one source family.

## 3. What changing representation costs

**Proposition.** For z′=z^d, d≥2, the minimum degree of a nonconstant real rational first integral is 2(d−1), using the maximum total degree of reduced numerator and denominator. For the sign flip the minimum rational degree is at most d+1 by §2. Thus for d≥4 even minimizing rational degree strictly prefers the wrong sign. At d=3 the displayed constructions tie in degree, with no assertion here about minimal rational degree of the foil.

**Proof.** Put k=d−1. In the complexified field write T=z^(−k)−w^(−k), so D T=0. Multiplication by 1/(2i) gives the real invariant Im(z^(−k)), whose rational degree is 2k.

We show that every rational invariant over the complex numbers lies in C(T). Use independent indeterminates t and z. Map w to z(1−t z^k)^(−1/k) in the field of formal Laurent series C(t)((z)), taking the binomial series with unit constant term in the factor. The substitution carries T to t. The two images of z,w are algebraically independent, since their generated field contains both independent z and t. Thus substitution is injective on the rational function field. Under this embedding D acts as z^d d/dz at fixed t. It has the right action on z, and differentiating w^(−k)=z^(−k)−t gives the required action w^d on w. The only Laurent series killed by this operator are constants in C(t), by characteristic zero. Pulling back gives the assertion.

Finally T=A/B with A=w^k−z^k and B=z^k w^k relatively prime. For any one-variable rational function of degree m≥1, use coprime homogeneous numerator and denominator forms of degree m evaluated at (A,B). They have no common polynomial factor: over C they split into linear forms, and any shared factor after substitution would divide two nonproportional linear combinations of A and B. At least one form has a nonzero pure B^m term. Its degree 2km cannot cancel against terms containing A, of lower total degree. This proves the claimed minimum, also for the real subfield. Translation of the state preserves the degree bound. ∎

## 4. A separate failure at a change of environment

For [Eco-Evolutionary Dynamics of Bimatrix Games](https://arxiv.org/abs/2208.13306), local equations (21) and (22), write x′=x(1−x)(2y−1), y′=y(1−y)(4x−a) with a=3 or 1. On the open unit square the recovered expression is

    H_a = x^a (1−x)^(4−a) / [y(1−y)].

The derivative of the logarithm of both numerator and denominator equals (a−4x)(2y−1). Each mode therefore has a conserved ratio. The paper switches modes. No nonconstant C¹ function on the open square is conserved under both fields from every initial point. Subtract the two conservation equations to obtain 2y(1−y)H_y=0 up to sign. Then H_x vanishes wherever y≠1/2, hence everywhere by continuity. The two invariants cannot be presented as one law for the full switched model.

## 5. Search scope

KEEP searches rational nullspaces of the polynomial derivative operator through degree four. KEEP_RATIO tests finitely many denominators Q. A factor p is retained if p divides Dp. For their products DQ=RQ, and D(P/Q)=0 is equivalent to DP=RP. This is a linear system in numerator coefficients. It is related to classical Darboux polynomial methods, see [Bostan, Chèze, Cluzeau and Weil](https://www.math.univ-toulouse.fr/~cheze/BoChClWe_final_nov2014.pdf). The dictionary is heuristic. The degree of a returned candidate is an upper bound on the minimum unless a separate lower bound applies. No failure of this dictionary establishes absence of rational invariants. No claim of historical priority.

## 6. Sharp comparison after the search

This extension was derived after the dictionary run. The bounds in §3 suffice for the strict reversal. We can sharpen them and diagnose why the search returned a more complicated answer than necessary in the quadratic example.

**Flipped field, arbitrary p.** In fact every complex rational invariant of the flipped system is a rational function of S=P(z)−P*(w). Write n=d+1 and let a be the leading coefficient of P. The flipped operator has Dz=p*(w), Dw=p(z), so DS=0. Near infinity put z=1/u and choose w=V/u so that S=t, a fresh indeterminate. The polynomial equation

    u^n [P(1/u)−P*(V/u)−t] = 0

at u=0 reduces to a−conjugate(a)V^n=0. Choose any one of its simple complex roots. There is a formal solution V in C(t)[[u]] with that constant term. At every successive order the new coefficient occurs linearly with the same nonzero derivative of this last polynomial, so is uniquely determined. This embeds C(z,w) in C(t)((u)), as the generated field contains independent u and t. The derivation is −u²p*(w) d/du at fixed t, by its action on z and differentiation of S=t. This multiplier is a nonzero Laurent series. Its constant field is C(t), so every rational invariant is a rational function of S. Composition with a polynomial of degree n multiplies degree by n: coprime numerator and denominator remain coprime by Bézout and their highest powers give the degrees. The real invariant S/(2i) attains n. This proves sharpness over the reals too.

**The three errors.** On the two translated cubic flows, both signs consequently have minimum rational degree four. In (89), the true quadratic flow has H=(x²+y²−1)/(x−y). The two polynomials have the same derivative multiplier −2(x+y), giving a conserved ratio wherever defined. No degree-one ratio of affine functions A/B can work. The two polynomials B A_x−A B_x and B A_y−A B_y have degree at most one. For a first integral their dot product with (f,g) vanishes. Coprimality from §2 forces both to vanish, since f and g each have degree two, which makes the ratio constant. Thus the exact degree comparison for (89) is two versus three, favoring the true sign.

The degree-four invariant found on (89) is 1/(H²+2) as a rational identity. The search missed the simpler x−y denominator. This is a concrete gap between finding a valid representation and finding the cheapest in the declared degree measure. It is not a prospective sign prediction. Degree alone does not count arithmetic operations, branch information, singularities or search effort.
