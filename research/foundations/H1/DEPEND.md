# How much missing context can change the answer?

[Registration](../../preregistrations/DEPEND.md) · [Pair extension](../../preregistrations/DEPEND_PAIR.md) · [Measurements](../../../results/DEPEND/READING.md)

A parameter name is sometimes shorthand for another changing quantity. Does one have to know its whole history before predicting anything? In a specific model there is an exact answer.

## 1. Scalar price

Let y′=F(t,y,u₁,…,uᵣ) with real polynomial F. Fix y(0) and each input value uᵢ(0). For each input every ordinary Taylor coefficient aᵢₖ at k ≥ 1 is an independently variable real number. One read returns one named coefficient. Ask for the entire vector of coefficients of y through order n ≥ 1, exactly and deterministically on every input. Charge reads only. All arguments concern formal series at zero. No convergence assumption is needed.

Compute with **indeterminates** for the unknown coefficients. Evaluate each partial derivative F_{uᵢ} on the resulting generic solution and inputs. Call its order vᵢ, the index of the first coefficient that is a nonzero polynomial in the indeterminates. The zero series has infinite order. It suffices to check degrees 0 to n−2. If none are nonzero use infinity for this question.

**Theorem.** The exact worst-case number of reads, even with adaptation, is

    Σᵢ max(0, n−1−vᵢ).

For each i read precisely that many coefficients in increasing order from k=1. One may certify the entire frozen-input prediction without further reads exactly when the price is zero.

**Proof.** Coefficient matching constructs a unique solution recursively, because the coefficient of t^j in F uses y only through order j and determines (j+1)y_{j+1}. Hence all outputs are polynomials in the finitely many unknowns of indices 1 through n−1. Differentiate the formal solution with respect to aᵢₖ. This variation w satisfies

    w′ = F_y w + t^k F_{uᵢ},     w(0) = 0.

If F_{uᵢ} begins with B t^v, the first nonzero term of w is B t^(k+v+1)/(k+v+1). Indeed F_y has no negative powers, so the feedback term cannot lower the first order of the integrated forcing. If the forcing vanishes through order n−1, w vanishes through n. Over the reals a polynomial depends on an indeterminate exactly when its partial derivative is nonzero. Thus these are precisely the relevant coordinates. Unneeded coordinates may be set to zero. This proves sufficiency, and when any coordinate is relevant at least one completion differs from the all-frozen prediction.

For necessity take one nonzero output partial for each relevant coordinate. Their product is a nonzero polynomial, so there is a real assignment where all are nonzero simultaneously. On that input, leaving any relevant coordinate unread permits changing it alone by a sufficiently small amount to change an output with the same transcript. No correct strategy can stop there. This is a worst-case bound. Some individual transcripts can indeed be cheaper.

**Pitfall.** The generic trajectory matters. For y′=u² and u(0)=0, looking at only the frozen trajectory gives F_u=0. Yet u=t changes y by t³/3 compared with u=0. Generically the partial begins with 2a₁t. For n=5 one needs exactly a₁,a₂,a₃. In the opposite direction y′=1+(y−t)u with y(0)=0 has the solution y=t for every input, so mentioning u costs nothing. [Eight exact examples](../../../results/DEPEND/price.log) include both cases.

**Sharing.** For several separate such scalar tasks using the same input streams and possibly different requested orders, take the maximum required prefix for each input, then sum across inputs. Sufficiency follows by reusing the prefixes. The same product proof over all tasks proves necessity. This statement concerns shared inputs, without coupling between task states.

## 2. A changing symbol can be an asset

A different situation arises if the source itself ties the unknowns together. The independent-coefficient lower bound can no longer be applied. In [Omta, Geophysical Flows, chapter 3](https://batch.libretexts.org/print/Letter/Finished/geo-1269/Full.pdf#page=9), the local library has neighboring equations for the two components of Coriolis acceleration (section 27802, offsets 3813 and 3839). Take the idealized system with only those terms acting,

    u′=f v,     v′=−f u.

Seek a homogeneous quadratic H=A u²+B uv+C v² conserved identically for all initial states and arbitrary common f(t). Its derivative is

    f [2(A−C)uv + B(v²−u²)].

Therefore A=C and B=0. The squared speed u²+v² is the unique such expression up to scale, even if the common factor varies. Knowing both starting components determines the entire squared speed history without any reading of f. This concerns the speed, not the two component histories. Extra forces can change it.

The assumption about what is shared is decisive. With one derivative missing and unrestricted, independence from it forces zero partial derivative of H in the corresponding coordinate. The other equation then rules out any nonconstant quadratic of this form. With unrelated multipliers on the two arrows, taking each in turn zero gives the same impossibility. Reversing the second sign instead gives A=−C, B=0, an indefinite invariant that cannot be squared speed. These are exact negative controls. The pair was seen before specifying the search. No general cross-domain discovery conclusion follows.
