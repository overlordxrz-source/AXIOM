# Independent review of KEEP_COMPLETE

**Verdict — established as stated for the supplied equations.** The minimum degrees and nonexistence claim are proved over the complex numbers, hence the lower bounds apply over the reals. All finite minima have real witnesses. These are retrospective results about rational functions of state, with degree measured after cancellation by the maximum total degree of the two polynomials.

Scope of review — [supplement](../foundations/H1/KEEP_COMPLETE.md), [KEEP §§3–6](../foundations/H1/KEEP.md), [ratio log](../../results/KEEP/ratio.log) and [reading](../../results/KEEP/READING.md). The earlier KEEP work supplies the quadratic and cubic premises. The supplement adds lower bounds for the game modes and resolves the remaining miss. I checked the algebra independently. NOT RUN — new corpus scan, dictionary replay and independent source transcription. Paper and equation identifications are taken from the packet. In particular the log alone supplies no differential equations for the miss.

## Table check

The log lines below are numbered from one. The seven trial counts sum to 70+70+5+2+22+22+1=192. The Fourier notation error (line 7) is excluded as in READING. Five genuine dictionary witnesses remain.

| Row | Verdict | Minimum | Dictionary check |
|---|---|---:|---|
| 2402.09842 (89) | PASS | 2 | Line 4 gives degree 4. With N=x²+y²−1 and L=x−y, its denominator is N²+2L² and its numerator L². |
| 2402.09842 (116) | PASS | 4 | Line 5 gives (X²+Y²)²/(XY) for X=x−2, Y=y. |
| 2402.09842 (119) | PASS | 4 | Line 6 gives the same formula for X=x, Y=y−1. |
| 2208.13306 (21) | PASS | 4 | Line 1 is H₃ after negating both polynomials. |
| 2208.13306 (22) | PASS | 4 | Line 2 is H₁ after negating both polynomials. |
| 2210.06119 (7) | PASS | none | Line 3 records five tries and null. The proof below excludes all degrees independently. |

For (89), the two multiplier identities in KEEP §6 give f−g=−2(x+y)(x−y) and xf+yg=−(x+y)N. Thus f=1−x²−2xy+y² and g=1+x²−2xy−y². Neither x+y nor x−y divides f, since f(0,0)=1. Any common divisor divides f−g, hence the components are coprime. The two affine-ratio derivative numerators have degree at most one, so their vanishing dot product with (f,g) forces both zero by divisibility. N/L is reduced and realizes two.

For the translated cubics put Z=X+iY, W=X−iY. Then Z⁻²−W⁻²=−4iXY/(X²+Y²)² and both inverse squares have derivative −2. The substitution W=Z(1−tZ²)^(−1/2) maps this difference to t and gives the derivation Z³ d/dZ. Its Laurent constants are exactly C(t), as in KEEP §3. The reduced degrees of the difference are 2 and 4, so the composition argument below gives minimum four. As a domain check, at (116) with X=0 and Y=1 the logged expression has a pole, while its reciprocal is regular and zero.

## Attacks on the supplement

**PASS — conservation and mode dependence.** For A=x^a(1−x)^(4−a), B=y(1−y), differentiation gives DA/A=DB/B=(a−4x)(2y−1) in mode a. As a negative control, in mode 1 the derivative of H₃ divided by H₃ is 2(2y−1), equal to 1 at (1/2,3/4). No shared switched invariant follows.

**PASS — injectivity, branches and constants.** The proposed series for y begins x^a/t, so B has a nonzero image. The generated field contains independent x and t, ruling out any polynomial relation between the two images. At fixed t, differentiating B=A/t gives (1−2y)y_x=A'/t. Multiplying y_x by x(1−x)(2y−1) gives (4x−a)B as required. The multiplier begins −x, which is invertible in the Laurent field. Only the degree-zero coefficient can survive differentiation. Since t is the image of H, all constants pull back to C(H).

Independent check without a series branch — write q=2y−1 and t=H. Then q²=G=1−4A(x)/t over C(t)(x). The polynomial G is squarefree, since a common root with its derivative would be a root c of A' in C and force t=4A(c). Thus G is nonsquare, and every element is uniquely r+s q with r,s rational in x over C(t). Divide D by Dx. Its action on these elements is differentiation at fixed t, with q'=G' q/(2G). Constancy gives r'=0 and s'+sG'/(2G)=0. A nonzero s would make s²G a nonzero element of C(t), impossible by odd order at any simple root of G. Hence the constant field is C(t).

**PASS — cancellation at arbitrary degree.** Coprime homogeneous forms of degree m split into linear factors over C. A shared irreducible factor after substitution would divide two independent linear combinations of A and B, hence both A and B, impossible. At least one form contains A^m, since otherwise B divides both forms before substitution. All other terms have degree at most 4m−2. For the cubic argument interchange the larger and smaller degree inputs. This proves the claimed exact degree 4m in each case.

**PASS — poles and zero leading order in the miss.** With u=z−y, Du=1 and Dy=−y(y+u). For the leading term h(u)y^m of a nonzero rational invariant, the coefficient of y^m in its derivative is h'−muh, including for negative m. A rational logarithmic derivative is O(1/u) at infinity, forcing m=0 and h constant. Subtracting that constant forces strictly positive order unless the remainder is zero. Specializing the two unit denominators over C(u) is legitimate even if they vanish at individual values of u.

Independent check by a different coordinate — put v=1/y, so Dv=1+uv. A reduced invariant P/Q in C(u)(v) forces P to divide DP and Q to divide DQ in C(u)[v]. Rescaling either polynomial to monic preserves this divisibility. A monic factor of degree n>0 of the form F=v^n+b(u)v^(n−1)+… satisfying F divides DF must obey DF=nuF by the leading coefficient. The next coefficient forces b'−ub=−n. A finite pole of b would give an uncancelled pole of higher order in b', so b is polynomial. For nonzero polynomial b the left side has positive degree, and b=0 fails too. Thus numerator and denominator have degree zero in v and the remaining rational function of u must be constant.

No inference is warranted about arbitrary dictionaries, explicit time dependence, nonrational solutions, or conservation restricted to individual paths. The original prediction scores are unchanged.
